#!/usr/bin/env python3
"""Test in a running WoW Forever client which functions addons may call.

  python3 -I tools/client_probe/probe.py addon <out-dir>            write the APIProbe addon
  python3 -I tools/client_probe/probe.py import <APIProbe.lua> .    turn its SavedVariables into data/client-probe.json

The addon refuses to run unless the client's portal setting names a local test server ("trinity"). It calls a function
only with no arguments, and only if it needs one (so it stops with a usage error) or if its name says it reads something.
Everything else is only looked up. It tests 600 functions per UI load: type /reload when it says PART DONE, and once
more after DONE, because the game saves results only on a reload or a normal exit. Then start a fight for the combat pass.
If the game crashes, the crash report names the function: set its mode to S in Names.lua and start again.
"""
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
import lualit  # noqa: E402

GETTER = re.compile(r"^(Get|Is|Has|Can|Are|Does|Should|Unit|Num|Was|In)[A-Z]")
# Never called: these could close the game, change something, or interfere with the test itself.
RISKY = re.compile(r"Quit|Logout|Reload|Delete|Destroy|Reset|Crash|Restart|Purchase|Buy|Screenshot|Disconnect|Shutdown|"
                   r"forceinsecure|Exit|Leave|Import$|Console|Exception|Debug|Trace|^Run|hooksecure|"
                   r"^(set|get|x?pcall|secure|scrub|print|message|error|assert)")
RISKY_BY_HAND = re.compile(r"Confirm|Accept|Token|^Set|Toggle|Enable|Redeem")
# C_Housing.GetMaxHouseLevel() crashes build 1.60.1 (71346), so argument-less calls into unused systems are skipped.
UNUSED = re.compile(r"^C_(Hous|Neighborhood|WoWLabs|WowLabs|Commentator|Spectating|Garrison|PerksProgram|Plunderstorm|"
                    r"DelvesUI|Challenge|Covenant|Soulbinds|Anima|Azerite|ArtifactUI|Store|SecureTransfer|"
                    r"CharacterServices|Island|WarbandScene|PetBattles|WarCampaign)")
NIL_OK = ("bool", "LuaValueVariant", "LuaValueReference", "table")  # a missing argument may be accepted


def mode_of(name, fn, usage):
    """A = needs an argument, G = argument-less getter, S = only look it up; and how many unit arguments it takes."""
    leaf = name.rsplit(".", 1)[-1]
    getter = bool(GETTER.match(leaf))
    if RISKY.search(leaf):
        return "S", 0
    mode, units = "S", 0
    if fn is not None:
        need = [a for a in fn.get("Arguments") or [] if not a.get("Nilable") and a.get("Default") is None]
        if need:
            if getter or any(str(a.get("Type")) not in NIL_OK for a in need):
                mode = "A"
            if getter and all(str(a.get("Type", "")).startswith("UnitToken") for a in need):
                units = len(need)
        elif getter:
            mode = "G"
    elif usage:
        first = re.search(r"\((.*)", usage["usage"][0]).group(1).strip()
        if first and first[0] not in ")[":
            mode = "S" if RISKY_BY_HAND.search(leaf) else "A"
        elif getter:
            mode = "G"
    elif getter:
        mode = "G"
    if mode == "G" and UNUSED.match(name):
        mode = "S"
    return mode, units


def make_addon(out):
    systems = json.load(open(f"{ROOT}/data/blizzard-api.json"))["systems"]
    usage = json.load(open(f"{ROOT}/data/client-usage.json"))["functions"]
    rows = [r.rstrip("\n").split("\t") for r in open(f"{ROOT}/data/lookup.tsv")]
    documented = {(s["namespace"] + "." if s["namespace"] else "") + n: by["forever"]
                  for s in systems.values() if s["kind"] == "system"
                  for n, by in s["functions"].items() if "forever" in by}
    names = sorted({r[1] for r in rows if r[0] == "global" and r[2][0] in "Ff"} | set(documented))
    events = sorted({r[1] for r in rows if r[0] == "event" and r[2][0] in "Ff"})
    lines = ["|".join(map(str, (n, *mode_of(n, documented.get(n), usage.get(n))))) for n in names]
    os.makedirs(f"{out}/APIProbe", exist_ok=True)
    shutil.copy(f"{HERE}/Probe.lua", f"{out}/APIProbe/Probe.lua")
    with open(f"{out}/APIProbe/Names.lua", "w") as fh:
        fh.write("local _, NS = ...\nNS.functions = [[\n" + "\n".join(lines) + "\n]]\nNS.events = [[\n"
                 + "\n".join(events) + "\n]]\n")
    with open(f"{out}/APIProbe/APIProbe.toc", "w") as fh:
        fh.write("## Interface: 16001\n## Title: API Probe\n## Notes: Checks which functions addons may call, for the "
                 "API docs. Local test server only.\n## Version: 1.2.0\n## SavedVariables: APIProbeDB\n\nNames.lua\nProbe.lua\n")
    print(f"{len(names)} functions, {len(events)} events")


def secret_returns(results):
    """{"UnitHealth(player)": "s:1:1"} -> {"UnitHealth": ["player"]}"""
    out = {}
    for call, result in sorted(results.items()):
        if result.startswith("s:"):
            name, unit = call[:-1].split("(")
            out.setdefault(name, []).append(unit)
    return out


def import_result(path, root):
    db = lualit.parse_assignments(open(path, encoding="utf-8", errors="replace").read())["APIProbeDB"]
    kinds = {"ADDON_ACTION_FORBIDDEN": set(), "ADDON_ACTION_BLOCKED": set()}
    for row in db["blocked"]:
        kind, _, _, call = row.split("|")
        if not call.startswith("event:") and "(" not in call:
            kinds[kind].add(call)
    events = {}
    for name, row in sorted(db["events"].items()):
        _, _, _, registered = row.rsplit("|", 3)
        if registered != "true":
            events[name] = "unknown" if "unknown event" in row else "refused"
        if name in db["callbacks"]:
            events[name] = {"RegisterEvent": events.get(name, "ok"),
                            "RegisterEventCallback": "ok" if db["callbacks"][name] == "ok:true" else "refused"}
    results = db["functions"]
    version, build = db["identity"]["build"].split()[:2]
    out = {
        "flavor": "forever", "build": f"{version} ({build})",
        "counts": {"functions": len(results), "called": sum(v[0] in "AG" for v in results.values()),
                   "not_visible": sum(v.startswith("absent") for v in results.values())},
        "forbidden": sorted(kinds["ADDON_ACTION_FORBIDDEN"]), "blocked": sorted(kinds["ADDON_ACTION_BLOCKED"]),
        "secret_idle": secret_returns(db["idle"]), "secret_combat": secret_returns(db.get("combat", {})),
        "events": events,
    }
    with open(f"{root}/data/client-probe.json", "w") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")
    print(out["counts"], len(out["forbidden"]), "forbidden,", len(out["blocked"]), "blocked")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "addon":
        make_addon(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == "import":
        import_result(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
