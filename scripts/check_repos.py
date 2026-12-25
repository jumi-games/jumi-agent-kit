#!/usr/bin/env python3
"""Verify local checkouts against repos.json. Stdlib only, no credentials.

Checks:
 1. Every registered repo with a local path exists and its remotes include
    the registered remote URL.
 2. Every top-level ~/workspace directory that is a git repo is registered.
 3. Paths listed under not_in_git_yet are reported until migrated.

Exit 0 = registry and disk agree (known gaps listed in repos.json are
reported as WARN, not FAIL). Exit 1 = drift that is not in the registry.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTRY = os.path.join(HERE, "..", "repos.json")
WORKSPACE = os.path.expanduser("~/workspace")


def git_remotes(path):
    try:
        out = subprocess.run(
            ["git", "-C", path, "remote", "-v"],
            capture_output=True, text=True, timeout=10,
        ).stdout
    except Exception:
        return {}
    remotes = {}
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 2:
            remotes.setdefault(parts[0], set()).add(parts[1])
    return remotes


def main():
    data = json.load(open(REGISTRY))
    fails, warns = [], []

    registered_locals = set()
    for repo in data["repos"]:
        local = repo.get("local")
        if not local:
            if repo["status"] == "planned":
                warns.append(f"PLANNED not created yet: {repo['name']}")
            continue
        path = os.path.expanduser(local)
        registered_locals.add(os.path.realpath(path))
        if not os.path.isdir(path):
            fails.append(f"MISSING local checkout: {repo['name']} at {local}")
            continue
        remotes = git_remotes(path)
        urls = {u for s in remotes.values() for u in s}
        if repo.get("remote") and repo["remote"] not in urls:
            fails.append(
                f"REMOTE DRIFT {repo['name']}: registered {repo['remote']}, "
                f"disk has {sorted(urls) or 'none'}"
            )
        push = repo.get("push_remote")
        if push and push not in remotes:
            fails.append(f"PUSH REMOTE MISSING {repo['name']}: expected '{push}'")

    # Unregistered git dirs at workspace top level
    if os.path.isdir(WORKSPACE):
        for name in sorted(os.listdir(WORKSPACE)):
            path = os.path.join(WORKSPACE, name)
            if os.path.isdir(os.path.join(path, ".git")):
                if os.path.realpath(path) not in registered_locals:
                    fails.append(f"UNREGISTERED git dir: ~/workspace/{name}")

    for item in data.get("not_in_git_yet", []):
        path = os.path.expanduser(item["path"])
        if os.path.isdir(os.path.join(path, ".git")):
            warns.append(f"MIGRATED? {item['path']} is now in git — update repos.json")
        elif os.path.exists(path):
            warns.append(f"NOT IN GIT {item['path']} -> {item['target']}")

    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    print(f"repos={len(data['repos'])} warns={len(warns)} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
