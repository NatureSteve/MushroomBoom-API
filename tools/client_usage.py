#!/usr/bin/env python3
"""Read the "Usage:" lines built into a WoW client and keep those for functions Blizzard does not document.

The client holds one usage line per C function, shown in game when a function is called with bad arguments, e.g.
`Usage: local info = C_CharacterServices.GetCharacterServiceDisplayData(boostType)`. For functions missing from
Blizzard's API export these are the only first-party signatures. The client file is only read, never run.

Usage: python3 -I tools/client_usage.py <path to Wow.exe> <build, e.g. "1.60.1 (71346)"> <sources-dir> <repo-root>

Writes data/client-usage.json, which generate.py reads.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate as g  # noqa: E402

LINE = re.compile(r"^(?:local (?P<rets>.+?) = )?(?P<name>[A-Za-z_][\w.:]*)\s*\((?P<args>.*)\)[;.]?$")


def usage_lines(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    return sorted({m.group(1).decode("latin1").strip() for m in re.finditer(rb"Usage: ([^\0\r\n]{3,600})\0", raw)})


def main(exe, build, src, root):
    documented = {(d["Namespace"] + "." if d.get("Namespace") else "") + fn["Name"]
                  for d in g.load_blizzard_docs(src, "forever") if d.get("Type") != "ScriptObject"
                  for fn in d.get("Functions") or []}
    present = set(g.load_ketho(src, "forever")["globals"])
    wanted = present - documented
    # Older lines leave out the namespace ("GetPetInfoByIndex(index)"). Use one only if the name can mean one thing.
    leaves = Counter(n.rsplit(".", 1)[-1] for n in present | documented)
    by_leaf = {n.rsplit(".", 1)[-1]: n for n in wanted if "." in n}
    found = defaultdict(lambda: {"usage": []})
    lines = usage_lines(exe)
    for line in lines:
        m = LINE.match(line)
        if not m:
            continue
        name = m["name"]
        if name in wanted:
            found[name]["usage"].append(re.sub(r"^local ", "", line))
        elif "." not in name and leaves[name] == 1 and name in by_leaf:
            found[by_leaf[name]]["usage"].append(line)
            found[by_leaf[name]]["bare"] = True
    out = {"flavor": "forever", "build": build, "functions": {n: found[n] for n in sorted(found)}}
    with open(f"{root}/data/client-usage.json", "w") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")
    print(f"{len(lines)} usage lines; {len(wanted)} undocumented functions; {len(found)} matched "
          f"({sum(1 for v in found.values() if v.get('bare'))} by name without namespace)")


if __name__ == "__main__":
    main(*sys.argv[1:5])
