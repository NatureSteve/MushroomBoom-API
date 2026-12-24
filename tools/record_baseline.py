#!/usr/bin/env python3
"""Record which upstream builds the docs cover, for tools/update_checker.

Usage: python3 -I tools/record_baseline.py <repo-root> <sources-dir> [<test-builds-dir> ...]

The dirs are clones made by tools/fetch_sources.sh. Run this after regenerating the docs from those same clones, and
name every dir the docs were made from: branches without a clone are recorded as not covered.
Writes data/update-baseline.json.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

UI, DUMP = "Gethe/wow-ui-source", "Ketho/BlizzardInterfaceResources"
# In the order the checker lists them. Branches not named here are listed last, under their branch name.
NAMES = {
    "forever": "WoW Forever", "forever_ptr": "WoW Forever (test)",
    "live": "Retail", "ptr2": "Retail (test, ptr2)", "ptr": "Retail (test, ptr)", "beta": "Retail (beta)",
    "classic_era": "Classic Era", "classic_era_ptr": "Classic Era/Anniversary (test)",
    "classic_anniversary": "Anniversary (TBC)",
    "classic": "MoP Classic", "classic_ptr": "MoP Classic (test)", "classic_beta": "Classic (beta)",
    "classic_titan": "Titan Classic (China)",
}
IGNORED = {"automation"}


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def clone_info(path):
    return {"commit": git("-C", path, "rev-parse", "HEAD"), "build": git("-C", path, "log", "-1", "--format=%s")}


def remote_info(branch, commit):
    with urllib.request.urlopen(f"https://raw.githubusercontent.com/{UI}/{commit}/version.txt", timeout=30) as r:
        version, build = r.read().decode().strip().rsplit(".", 1)
    return {"commit": commit, "build": f"{version} ({build})"}


def main(root, *dirs):
    listing = git("ls-remote", "--heads", f"https://github.com/{UI}")
    heads = {b: c for c, b in re.findall(r"^([0-9a-f]{40})\s+refs/heads/(\S+)$", listing, re.M) if b not in IGNORED}
    order = [b for b in NAMES if b in heads] + sorted(b for b in heads if b not in NAMES)
    out = []
    for branch in order:
        entry = {"branch": branch, "name": NAMES.get(branch, branch), "covered": False}
        src = next((d for d in dirs if os.path.isdir(f"{d}/ui_{branch}")), None)
        if src:
            entry.update(clone_info(f"{src}/ui_{branch}"), covered=True)
            dump = clone_info(f"{src}/bir_{branch}")
            entry.update(dump_commit=dump["commit"], dump_build=dump["build"])
        else:
            entry.update(remote_info(branch, heads[branch]))
        out.append(entry)
    with open(f"{root}/data/update-baseline.json", "w") as fh:
        json.dump({"ui_repo": UI, "dump_repo": DUMP, "ignored": sorted(IGNORED), "branches": out}, fh, indent=1)
        fh.write("\n")
    print(f"{sum(e['covered'] for e in out)} covered, {sum(not e['covered'] for e in out)} not covered")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
