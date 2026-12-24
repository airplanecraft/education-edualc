"""Verify editorial Git exercise in a temporary repository, no model involved."""
from pathlib import Path
import subprocess,tempfile
with tempfile.TemporaryDirectory() as t:
    base=Path(t)
    main=base/'main'
    def git(at,*args):
        return subprocess.check_output(['git','-C',str(at),*args],text=True,stderr=subprocess.STDOUT).strip()
    print(git(base,'--version'))
    git(base,'init','-b','main','main')
    git(main,'config','user.name','Reader')
    git(main,'config','user.email','reader@example.invalid')
    git(main,'config','commit.gpgsign','false')
    git(main,'commit','--allow-empty','-m','Start')
    heads=[]
    for branch in ['cli','board']:
        w=base/branch
        git(main,'worktree','add','-b',branch,'../'+branch)
        (w/branch).write_text(branch)
        git(main,'merge','--no-edit',branch)
        assert not (main/branch).exists()
        git(w,'add',branch)
        git(w,'commit','-m','Add '+branch)
        assert not git(w,'status','--porcelain')
        heads.append(git(w,'rev-parse','HEAD'))
    for branch in ['cli','board']:
        git(main,'merge','--no-edit',branch)
        assert (main/branch).read_text()==branch
    for head in heads: git(main,'merge-base','--is-ancestor',head,'HEAD')
    print('Uncommitted changes absent from main. Both commits present after merge.')
