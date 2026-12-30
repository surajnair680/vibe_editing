#!/usr/bin/env python3
"""Print the next free reel number: the highest reel-NN on any branch, plus one. Read only (fetches first)."""
import pathlib, re, subprocess
root = pathlib.Path(__file__).resolve().parent.parent
def git(*a):
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, check=True).stdout
git("fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")
top = max((int(m) for m in re.findall(r"^projects/reel-(\d+)$", git("ls-tree", "-d", "--name-only", "HEAD", "projects/"), re.M)), default=0)
for ref in git("for-each-ref", "--format=%(refname)", "refs/remotes/origin").split():
    out = git("ls-tree", "-d", "--name-only", ref, "projects/")
    top = max([top] + [int(m) for m in re.findall(r"^projects/reel-(\d+)$", out, re.M)])
print(f"reel-{top + 1:02d}")
