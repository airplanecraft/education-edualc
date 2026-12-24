"""Probe Git data boundaries in a disposable repository without a remote."""
import os, tempfile, subprocess
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp).resolve()
    repo=root/'example'
    child=root/'review A'
    repo.mkdir()
    def git(*args,cwd=repo):
        env=dict(PATH=os.environ['PATH'],HOME=tmp,GIT_CONFIG_NOSYSTEM='1',GIT_OPTIONAL_LOCKS='0')
        return subprocess.check_output(['git',*args],cwd=cwd,env=env)
    print(git('--version').decode().strip())
    git('init','-q','-b','main')
    git('-c','user.name=Probe','-c','user.email=probe@example.invalid','commit','-q','--allow-empty','-m','sample')
    def trees():
        data=git('worktree','list','--porcelain','-z')
        return {os.fsdecode(l[9:]) for l in data.split(b'\0') if l.startswith(b'worktree ')}
    before=trees()
    git('worktree','add','-q','-b','review',str(child))
    seen=trees()
    assert seen-before=={str(child)}
    args=('status','--porcelain=v1','-z')
    assert not git(*args,cwd=child)
    f=child/'sample file'
    f.write_text('example')
    git('config','status.showUntrackedFiles','no')
    assert not git(*args,cwd=child)
    args=('--no-optional-locks',*args,'--untracked-files=normal')
    assert git(*args,cwd=child)==b'?? sample file\0' and not git(*args)
    print('1 -> 2 entries, path with space, untracked file only in linked tree')
    f.unlink()
    git('worktree','remove',str(child))
    assert trees()==before and seen-trees()=={str(child)}
    assert git('branch','--list','review').strip()==b'review'
    print('2 -> 1 entries, branch remains, only prior observation contains old path')
