from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path

def git(*args, **kwargs):
    return run("git", "-c", "user.name=Lab", "-c", "user.email=lab@example.invalid", *args, **kwargs)


def commit(text):
    Path("plan").write_text(text + "\n")
    git("add", "plan")
    git("commit", "-qm", text)


git("init", "-q", "-b", "work")
commit("start")
git("switch", "-q", "--detach")
commit("release")
git("switch", "-q", "work")
lost = git("rev-parse", "HEAD@{1}")
print(git("reflog"))
git("branch", "rescue", lost)
commit("test")
merge = git("merge", "rescue", ok=False)
check(merge.returncode == 1 and git("ls-files", "-u"), "Expected overlapping edits.")
print(Path("plan").read_text())
commit(["release", "test and release", "test"][choice - 1])
check(git("show", "HEAD:plan") == "test and release", "Keep both contributors' changes.")
git("merge-base", "--is-ancestor", lost, "HEAD")
