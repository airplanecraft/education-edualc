"""Exercise offline branches and inspect requests with a fake transport only."""
import os, sys, tempfile, json
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'code/ch02/end'))
from edualc import gateway
with tempfile.TemporaryDirectory() as tmp, patch.object(gateway, '_post') as post:
    os.chdir(tmp)
    def settings(cap):
        Path('.env').write_text('DEEPSEEK_API_KEY=private-test-value\nEDUALC_MODEL=deepseek-flash\nEDUALC_MAX_COST_USD='+cap+'\n')
    p={'model':'deepseek-flash','messages':[{'role':'user','content':'Login?'}]}
    output=StringIO()
    with redirect_stdout(output),patch('builtins.input',return_value='yes'):
        assert not gateway.check()
        for cap in ('nan','inf','0','0.000001'):
            settings(cap)
            assert 'error' in gateway.send(p)
        settings('0.10')
        assert gateway.check()
        with patch.dict(os.environ,OFFLINE='1'):
            assert 'error' in gateway.send(p)
        with patch('builtins.input',return_value='n'):
            assert 'error' in gateway.send(p)
        post.assert_not_called()
        post.return_value={'usage':{'prompt_tokens':13,'completion_tokens':6},'choices':[]}
        assert 'usage' in gateway.send(p)
        post.return_value={}
        gateway.send(p)
        assert 'error' in gateway.send(p)
        assert post.call_count==2
    assert 'private-test-value' not in output.getvalue()+Path('.edualc/usage.jsonl').read_text()
print('gateway: missing, invalid, budget, offline, refusal, success, unknown, redaction passed')
