"""Record approved textbook exercises via the reader gateway; never store credentials."""
import json,os,sys,tempfile
from pathlib import Path
from unittest.mock import patch
from copy import deepcopy
ROOT=Path(__file__).resolve().parents[1]
n=int(sys.argv[1])
assert n in [2,3,4]
chapter=ROOT/'code'/f'ch{n:02}'
sys.path.insert(0,str(chapter/'end'))
from edualc import gateway,chat
log=ROOT/'lab/usage.jsonl'
def spent():
    total=0
    if log.exists():
        for line in log.read_text().splitlines():
            item=json.loads(line)
            total+=float(item['peak_usd'] or '0.0105')
    return total
key=next(x.partition('=')[2].strip().strip('"').strip("'") for x in (ROOT.parents[2]/'.env').read_text().splitlines() if x.startswith('DEEPSEEK_API_KEY='))
assert key and '\n' not in key
turns=[]
def request(payload):
    assert spent()+0.0105<=1
    with patch('builtins.input',return_value='yes'):
        result=gateway.send(payload,feature={2:'chat',3:'probe',4:'ask'}[n])
    if 'error' in result:raise SystemExit(result['error']['message'])
    for field in ('id','system_fingerprint'):result.pop(field,None)
    for choice in result['choices']:
        choice['message'].pop('reasoning_content',None)
    turns.append(deepcopy(dict(request=payload,response=result)))
    (ROOT/f"lab/records/ch{n}-partial.json").write_text(json.dumps(turns,ensure_ascii=False,indent=2))
    print(result['choices'][0]['message'])
    return result['choices'][0]['message']
with tempfile.TemporaryDirectory() as directory:
    os.chdir(directory)
    Path('.env').write_text('DEEPSEEK_API_KEY='+key+'\nEDUALC_MODEL=deepseek-flash\nEDUALC_MAX_COST_USD=0.10\n')
    Path('.edualc').mkdir()
    Path('.edualc/usage.jsonl').symlink_to(log)
    if n==2:
        messages=chat.build_messages('T1 Login timeout is done. T2 Login button is open. Both match login. Why?')
        answer=request(chat.make_payload('deepseek-flash',messages))
        messages.extend([{'role':'assistant','content':answer['content']},{'role':'user','content':'Which of those belongs in my open list?'}])
        request(chat.make_payload('deepseek-flash',messages))
        name,data='recording.json',{'turns':turns}
    elif n==3:
        from edualc.tools import TOOLS
        request(chat.make_payload('deepseek-flash',chat.build_messages('Read line to explain the search bug'),TOOLS))
        name,data='probe.json',turns[0]
    else:
        from edualc.loop import run
        Path('taskflow').mkdir()
        text=(chapter/'end/taskflow/search.py').read_text()
        variant=len(sys.argv)>2
        if variant:text=text.replace('amber-kite-47','copper-pine-83')
        Path('taskflow/search.py').write_text(text)
        def call(messages,tools):
            return request(chat.make_payload('deepseek-flash',messages,tools))
        outcome=run('Read the marker in line',call,confirm=lambda results:all(r['content']==text for r in results))
        print(outcome)
        name='ask-alternate.json' if variant else 'ask.json'
        data={'turns':turns,'outcome':outcome}
    body=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    assert key not in body
    for i in range(n,5):
        for step in ['start','end']:
            (ROOT/'code'/f'ch{i:02}'/step/'edualc'/name).write_text(body)
