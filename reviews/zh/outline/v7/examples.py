"""Independent design examples only. This is not an Edualc or TaskFlow run."""
from itertools import permutations

def search(tasks, query, bug=False):
    return [i for i, title, status in tasks
            if query.lower() in title.lower() and (bug or status == 'open')]

def today(items):
    rows = [item.split(':') for item in items]
    return [i for weight in ('1','2') for i, status, priority in rows
            if priority == weight and status == 'open']

tasks = [('T1','Login timeout','done'), ('T2','Login button','open'),
         ('T3','Export report','open')]
for rows in permutations(tasks):
    assert search(rows,'LOGIN') == ['T2']
    assert len(search(rows,'login',True)) == 2
    assert search(rows,'export',True) == search(rows,'export') == ['T3']
    assert search(rows,'missing') == []
assert today([]) == today(['T1:done:1']) == []
assert today('T8:open:2 T5:open:1 T3:open:2 T1:done:1'.split()) == ['T5','T8','T3']
assert today('T3:open:2 T5:open:1 T8:open:2 T1:done:1'.split()) == ['T5','T3','T8']
projects = {'Web':[('T8','Login button','open',2),('T5','Export report','open',1),
                   ('T1','Login timeout','done',1)],'API':[('T8','Login token','open',1)],'Docs':[]}
def inspect(name):
    data = projects[name]
    return search([row[:3] for row in data],'login'),today([f'{i}:{s}:{p}' for i,t,s,p in data])
assert inspect('Web') == (['T8'],['T5','T8'])
assert inspect('Web')[0] == inspect('API')[0]
projects['API'][0] = ('T8','Login token','done',1)
assert inspect('API') == inspect('Docs') == ([],[])
assert inspect('Web') == (['T8'],['T5','T8'])
print('Design only: search permutations, stable ties, empty results, repeated IDs and one-sided changes passed')
