#!/usr/bin/env python3
"""Generate the Markdown reference in docs/ and the lookup data in data/.

Inputs (cloned by tools/fetch_sources.sh into a sources dir):
  ui_<branch>/   Gethe/wow-ui-source, Blizzard's own API documentation export
  bir_<branch>/  Ketho/BlizzardInterfaceResources: every global, event and widget
                 method that exists in that client, documented or not
  vscode-wow-api/ Ketho's annotations: wiki-derived signatures for globals and
                 event payloads that Blizzard does not document

Usage: python3 -I tools/generate.py <sources-dir> <repo-root>
"""
import json
import os
import re
import sys
from collections import defaultdict
from glob import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lualit  # noqa: E402

# Order matters: it is the column order everywhere.
FLAVORS = [
    # key, git branch, short label, long label
    ("forever", "forever", "Forever", "WoW Forever (modern Mainline client, Classic-level content; project WOW_PROJECT_CAMELOT)"),
    ("retail", "live", "Retail", "Retail (The War Within / Midnight line)"),
    ("era", "classic_era", "Era", "Classic Era (Vanilla 1.15.x, incl. Hardcore/SoD realms)"),
    ("tbc", "classic_anniversary", "TBC", "Anniversary realms (TBC Classic 2.5.x client)"),
    ("mop", "classic", "MoP", "Progression Classic (MoP Classic 5.5.x client)"),
]
FKEYS = [f[0] for f in FLAVORS]
SHORT = {f[0]: f[2] for f in FLAVORS}
WIKI = "https://warcraft.wiki.gg/wiki/"


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def slug(s):
    return re.sub(r"[^a-z0-9_-]", "", s.lower().replace(" ", "-").replace(".", ""))


PROBE = {}  # data/client-probe.json (from tools/client_probe): what an addon was refused in a Forever client
RUNTIME = {}  # flavor -> set of global/namespaced function names seen in the live client dump


def _state(k, vers, rt):
    if k not in vers:
        return 0
    if rt is None or not RUNTIME or rt in RUNTIME.get(k, ()):
        return 2
    return 1  # in Blizzard's export for this flavor, but not in the client dump


def vmark(vers, rt=None):
    """Availability cells, one per flavor: ✓ usable, ◦ documented but absent from the client, · absent."""
    return " | ".join("·◦✓"[_state(k, vers, rt)] for k in FKEYS)


def vtext(vers, rt=None):
    have = [SHORT[k] for k in FKEYS if _state(k, vers, rt) == 2]
    docs_only = [SHORT[k] for k in FKEYS if _state(k, vers, rt) == 1]
    txt = "all flavors" if len(have) == len(FKEYS) else (", ".join(have) if have else "none")
    if docs_only:
        txt += (f" (also listed in Blizzard's export for {', '.join(docs_only)}, but not found in that "
                f"client's function dump, so treat it as unavailable there)")
    return txt


def vcode(vers, rt=None):
    """Compact code per flavor in order R,E,T,M: letter = usable, lowercase = docs-only, '-' = absent."""
    out = ""
    for k in FKEYS:
        st = _state(k, vers, rt)
        out += SHORT[k][0] if st == 2 else (SHORT[k][0].lower() if st == 1 else "-")
    return out


# --------------------------------------------------------------------------- load

def load_blizzard_docs(src, branch):
    systems = []
    for f in sorted(glob(f"{src}/ui_{branch}/Interface/AddOns/Blizzard_APIDocumentationGenerated/*.lua")):
        for var, tbl in lualit.parse_assignments(read(f)).items():
            if isinstance(tbl, dict):
                if "Name" not in tbl:  # type-only files (constants, shared structures)
                    tbl["Name"] = var
                    tbl["Type"] = "Shared"
                tbl["_file"] = os.path.basename(f)
                systems.append(tbl)
    return systems


def load_ketho(src, branch):
    base = f"{src}/bir_{branch}/Resources"
    g = lualit.parse_assignments(read(f"{base}/GlobalAPI.lua"))
    ev = lualit.parse_assignments(read(f"{base}/Events.lua"))["Events"]
    wd = lualit.parse_assignments(read(f"{base}/WidgetAPI.lua"))["WidgetAPI"]
    so = {}
    if os.path.exists(f"{base}/ScriptObjectAPI.lua"):
        so = lualit.parse_assignments(read(f"{base}/ScriptObjectAPI.lua")).get("ScriptObjectAPI", {})
    fx = lualit.parse_assignments(read(f"{base}/FrameXML.lua")).get("FrameXML", []) \
        if os.path.exists(f"{base}/FrameXML.lua") else []
    return {"framexml": fx, "globals": g.get("GlobalAPI", []), "lua": g.get("LuaAPI", []), "events": ev,
            "widgets": wd, "scriptobjects": so}


def load_wiki_annotations(src):
    """Parse Ketho's wiki-derived LuaLS annotations for undocumented globals/events."""
    funcs = {}
    path = f"{src}/vscode-wow-api/Annotations/Core/Data/Wiki.lua"
    block = []
    for line in read(path).splitlines():
        if line.startswith("---"):
            block.append(line)
            continue
        m = re.match(r"function ([\w.:]+)\((.*?)\) end", line)
        if m:
            params, rets, overloads, nopage = [], [], [], False
            for b in block:
                if b.startswith("---#nopage"):
                    nopage = True
                pm = re.match(r"---@param (\S+) (.+)", b)
                if pm:
                    params.append((pm.group(1), pm.group(2).strip()))
                rm = re.match(r"---@return (\S+)\s*(\S*)", b)
                if rm:
                    rets.append((rm.group(2) or "", rm.group(1)))
                om = re.match(r"---@overload (.+)", b)
                if om:
                    overloads.append(om.group(1).strip())
            argnames = [a.strip() for a in m.group(2).split(",") if a.strip()]
            if not params and argnames:
                params = [(a, "?") for a in argnames]
            funcs[m.group(1)] = {"params": params, "returns": rets, "overloads": overloads,
                                 "nopage": nopage}
        block = []
    events = {}
    for line in read(f"{src}/vscode-wow-api/Annotations/Core/Data/Event.lua").splitlines():
        m = re.match(r'---\|"(\w+)"(?:\s*#\s*`(.*)`)?', line)
        if m:
            events[m.group(1)] = m.group(2) or ""
    return funcs, events


def load_deprecated_aliases(src, branch):
    """Lua-defined globals in Blizzard_Deprecated* addons: name -> target or 'wrapper'."""
    out = {}
    for f in glob(f"{src}/ui_{branch}/Interface/AddOns/Blizzard_Deprecated*/**/*.lua", recursive=True):
        rel = f.split("/Interface/AddOns/")[1]
        for line in read(f).splitlines():
            m = re.match(r"\s*([A-Z]\w*)\s*=\s*(C_\w+\.\w+|[A-Z]\w*)\s*;?\s*(--.*)?$", line)
            if m and m.group(2) not in ("nil", "true", "false") and not m.group(1).isupper():
                out.setdefault(m.group(1), (m.group(2), rel))
                continue
            m = (re.match(r"\s*function\s+([A-Z]\w*)\s*\(", line)
                 or re.match(r"\s*([A-Z]\w*)\s*=\s*function\s*\(", line))
            if m:
                out.setdefault(m.group(1), ("(wrapper function)", rel))
    return out


_DEF = re.compile(r"^\s*function\s+([A-Za-z_][\w.:]*)\s*\(|^([A-Za-z_][\w.]*)\s*=\s*function\s*\(", re.M)


def index_lua_definitions(src, branch):
    """name -> 'AddOn/path.lua:line' for every function defined in Blizzard's UI Lua source."""
    out = {}
    root = f"{src}/ui_{branch}/Interface/AddOns/"
    for f in sorted(glob(root + "**/*.lua", recursive=True)):
        if "Blizzard_APIDocumentationGenerated" in f:
            continue
        txt = read(f)
        for m in _DEF.finditer(txt):
            name = m.group(1) or m.group(2)
            if name not in out:
                out[name] = f"{f[len(root):]}:{txt.count(chr(10), 0, m.start()) + 1}"
    return out


def find_usages(src, names):
    """For undocumented functions: the most informative call in Blizzard's own UI code.

    Prefers a line that assigns the results (it names the returns), then a bare call.
    Returns name -> (code, 'flavor', 'path:line')."""
    if not names:
        return {}
    pat = re.compile(r"(?:^|[^\w.:])(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")\(")
    best = {}
    order = [f for f in FLAVORS if f[0] != "retail"] + [f for f in FLAVORS if f[0] == "retail"]
    for key, branch, _, _ in order:  # Forever and Classic code first, Retail last
        root = f"{src}/ui_{branch}/Interface/AddOns/"
        for f in sorted(glob(root + "**/*.lua", recursive=True)):
            if "APIDocumentation" in f:
                continue
            for i, line in enumerate(read(f).splitlines(), 1):
                for m in pat.finditer(line):
                    n = m.group(1)
                    code = line.strip()
                    if len(code) > 320 or code.startswith("--") or re.match(r"(local\s+)?function\b", code):
                        continue
                    before = line[:m.start(1)]
                    score = 0
                    if "=" in before and "==" not in before and "~=" not in before:
                        score = 10 + before.count(",")
                    if "(" in line[m.end():] and line[m.end():].split(")")[0].strip():
                        score += 1  # has arguments
                    cur = best.get(n)
                    if cur is None or score > cur[0]:
                        best[n] = (score, code, SHORT[key], f"{f[len(root):]}:{i}")
    return {n: v[1:] for n, v in best.items()}


def render_framexml(ketho, defs, out_dir, lookup):
    names = defaultdict(set)
    for fl in FKEYS:
        for n in ketho[fl]["framexml"]:
            names[n].add(fl)
    os.makedirs(out_dir, exist_ok=True)
    by_letter = defaultdict(list)
    for n in sorted(names, key=str.lower):
        by_letter[n[0].upper() if n[0].isalpha() else "_"].append(n)
    idx = ["# FrameXML functions (defined in Lua by Blizzard's UI code)", "",
           "Global functions and `Util.Function` style helpers that Blizzard's own UI defines in Lua, so they are "
           "callable by addons but are not C API (no Blizzard docs). Examples: `SetCVar`, `GetCoinTextureString`, "
           "`CreateFrame` helpers, mixin utilities. They change more freely than the C API.", "",
           "The *Defined in* column points into [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source) "
           "under `Interface/AddOns/` for the first flavor that has it (Retail first). Read the source there for "
           "the signature.", "", "| Letter | Count |", "|---|---|"]
    for letter, ns in sorted(by_letter.items()):
        idx.append(f"| [{letter}]({letter}.md) | {len(ns)} |")
        L = [f"# FrameXML functions: {letter}", "", "[All letters](INDEX.md)", "",
             "| Function | " + " | ".join(SHORT[k] for k in FKEYS) + " | Defined in |",
             "|---|" + "---|" * len(FKEYS) + "---|"]
        for n in ns:
            where = ""
            for fl in FKEYS:
                if fl in names[n] and n in defs[fl]:
                    where = f"`{defs[fl][n]}` ({SHORT[fl]})"
                    break
            L.append(f"| `{n}` | {vmark(names[n])} | {where} |")
            lookup.append(("framexml", n, vcode(names[n]), f"docs/framexml/{letter}.md"))
        with open(f"{out_dir}/{letter}.md", "w") as fh:
            fh.write("\n".join(L) + "\n")
    with open(f"{out_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(idx) + "\n")
    return len(names)


# --------------------------------------------------------------------------- model

def field_sig(f):
    t = f.get("Type", "?")
    if t == "table" and f.get("InnerType"):
        t = f"{f['InnerType']}[]"
    if f.get("Mixin"):
        t += f" ({f['Mixin']})"
    if f.get("Nilable"):
        t += "?"
    return t


def fn_signature(fn, prefix):
    args = ", ".join(a["Name"] + ("?" if a.get("Nilable") else "") for a in fn.get("Arguments", []) or [])
    returns = fn.get("Returns", []) or []
    rets = ", ".join(r["Name"] for r in returns)
    if any(r.get("StrideIndex") for r in returns):
        rets += ", ..."  # returns a list of values, not one: e.g. GetChildren()
    call = f"{prefix}{fn['Name']}({args})"
    return f"{rets} = {call}" if rets else call


def fn_key(fn):
    """Comparable shape of a function across flavors."""
    a = tuple((x.get("Name"), field_sig(x), x.get("Default")) for x in fn.get("Arguments", []) or [])
    r = tuple((x.get("Name"), field_sig(x)) for x in fn.get("Returns", []) or [])
    return (a, r)


def ev_key(ev):
    return tuple((x.get("Name"), field_sig(x)) for x in ev.get("Payload", []) or [])


def tbl_key(t):
    return json.dumps(t.get("Fields") or t.get("Values") or t.get("Arguments") or [], sort_keys=True, default=str)


class Merged:
    def __init__(self):
        self.systems = {}      # key -> dict
        self.type_home = {}    # type name -> system key (for links)

    def add(self, flavor, sysdef):
        is_obj = sysdef.get("Type") == "ScriptObject"
        ns = sysdef.get("Namespace")
        key = ("Widget_" + sysdef["Name"]) if is_obj else (ns or sysdef["Name"])
        s = self.systems.setdefault(key, {
            "key": key, "namespace": ns, "names": set(), "kind": "scriptobject" if is_obj else "system",
            "versions": set(), "files": set(), "environment": {},
            "functions": {}, "events": {}, "tables": {}, "predicates": {},
        })
        s["names"].add(sysdef["Name"])
        s["versions"].add(flavor)
        s["files"].add(sysdef["_file"])
        if sysdef.get("Environment"):
            s["environment"][flavor] = sysdef["Environment"]
        for fn in sysdef.get("Functions", []) or []:
            e = s["functions"].setdefault(fn["Name"], {"by": {}})
            e["by"][flavor] = fn
        for ev in sysdef.get("Events", []) or []:
            lit = ev.get("LiteralName") or ev["Name"]
            e = s["events"].setdefault(lit, {"by": {}})
            e["by"][flavor] = ev
        for pr in sysdef.get("Predicates", []) or []:
            e = s["predicates"].setdefault(pr["Name"], {"by": {}})
            e["by"][flavor] = pr
        for t in sysdef.get("Tables", []) or []:
            e = s["tables"].setdefault(t["Name"], {"by": {}})
            e["by"][flavor] = t
            self.type_home.setdefault(t["Name"], key)


# --------------------------------------------------------------------------- render helpers

def sys_file(key):
    return f"{key}.md"


def link_type(t, merged, here_key, depth="../api/"):
    base = t.rstrip("?")
    base_core = base.split(" ")[0].replace("[]", "")
    home = merged.type_home.get(base_core)
    if not home:
        return f"`{t}`"
    anchor = "#" + slug(base_core)
    target = anchor if home == here_key else f"{depth}{sys_file(home)}{anchor}"
    return f"[`{t}`]({target})"


def flags_of(obj):
    skip = {"Name", "Type", "Arguments", "Returns", "Documentation", "LiteralName", "Payload",
            "Fields", "Values", "NumValues", "MinValue", "MaxValue", "_file"}
    out = []
    for k, v in obj.items():
        if k in skip:
            continue
        out.append(k if v is True else f"{k}={v}")
    return out


def render_fields(rows, merged, here, title, depth):
    if not rows:
        return []
    out = [f"| {title} | Type | Notes |", "|---|---|---|"]
    for r in rows:
        notes = []
        if r.get("Default") is not None:
            notes.append(f"default `{r['Default']}`")
        if r.get("StrideIndex"):
            notes.append(f"stride {r['StrideIndex']}")
        doc = r.get("Documentation")
        if doc:
            notes.append(" ".join(doc) if isinstance(doc, list) else str(doc))
        for fl in ("NeverSecret", "ConditionalSecret", "SecretValue"):
            if r.get(fl):
                notes.append(fl)
        out.append(f"| `{r['Name']}` | {link_type(field_sig(r), merged, here, depth)} | "
                   f"{'; '.join(notes).replace('|', '/')} |")
    return out


def doc_lines(obj):
    d = obj.get("Documentation")
    if not d:
        return []
    return ["> " + (x if isinstance(x, str) else str(x)) for x in (d if isinstance(d, list) else [d])]


def pick_primary(by):
    for k in ("forever", "era", "tbc", "mop", "retail"):  # Forever is the primary target, then Classic
        if k in by:
            return k


def group_variants(by, keyfn):
    groups = {}
    for fl in FKEYS:
        if fl in by:
            groups.setdefault(keyfn(by[fl]), []).append(fl)
    return list(groups.values())


# --------------------------------------------------------------------------- render system

def render_system(s, merged, lookup):
    key = s["key"]
    ns = s["namespace"]
    prefix = f"{ns}." if ns else ""
    is_obj = s["kind"] == "scriptobject"
    if is_obj:
        prefix = "obj:"
    title = ns or (key.replace("Widget_", "") if is_obj else key)
    L = [f"# {title}", ""]
    meta = [f"- **Present in:** {vtext(s['versions'])}"]
    if ns:
        meta.append(f"- **Namespace:** `{ns}` (functions are called as `{ns}.Name(...)`)")
    elif is_obj:
        meta.append("- **Kind:** script object / widget API (methods called as `object:Name(...)`)")
    else:
        meta.append("- **Namespace:** none, these functions are globals")
    meta.append(f"- **Blizzard system name(s):** {', '.join(sorted(s['names']))}")
    meta.append(f"- **Source file(s):** {', '.join(f'`{x}`' for x in sorted(s['files']))}")
    L += meta + [""]
    L.append("Columns: " + " · ".join(f"{SHORT[k]}" for k in FKEYS) + ". ✓ = available; ◦ = in Blizzard's "
             "export for that flavor but not in the client's function dump (treat as unavailable); · = absent. "
             "Events and types are checked against the export only.")
    L.append("")

    funcs = sorted(s["functions"].items())
    events = sorted(s["events"].items())
    tables = sorted(s["tables"].items())

    if funcs:
        L += ["## Functions", "", "| Function | " + " | ".join(SHORT[k] for k in FKEYS) + " |",
              "|---|" + "---|" * len(FKEYS)]
        rtn = (lambda n: None) if is_obj else (lambda n: (ns + "." if ns else "") + n)
        for name, e in funcs:
            L.append(f"| [{name}](#{slug(prefix.replace(':', '') + name)}) | {vmark(e['by'], rtn(name))} |")
        L.append("")
        for name, e in funcs:
            L += render_function(name, e, prefix, merged, key, rtn(name))
            lookup.append(("function", (ns + "." if ns else "") + name if not is_obj else f"{title}:{name}",
                           vcode(e["by"], rtn(name)), f"docs/api/{sys_file(key)}#{slug(prefix.replace(':', '') + name)}"))
    if events:
        L += ["## Events", "", "| Event | " + " | ".join(SHORT[k] for k in FKEYS) + " |",
              "|---|" + "---|" * len(FKEYS)]
        for name, e in events:
            L.append(f"| [{name}](#{slug(name)}) | {vmark(e['by'])} |")
        L.append("")
        for name, e in events:
            L += render_event(name, e, merged, key)
    if tables:
        L += ["## Types (enums, structures, constants)", ""]
        for name, e in tables:
            L += render_table(name, e, merged, key, lookup)
    if s["predicates"]:
        L += ["## Predicates", "", "Conditions the client checks before running functions flagged with them "
              "(the flag appears in each function's *Flags* line).", "",
              "| Predicate | Kind | Failure mode | " + " | ".join(SHORT[k] for k in FKEYS) + " |",
              "|---|---|---|" + "---|" * len(FKEYS)]
        for name, e in sorted(s["predicates"].items()):
            d = e["by"][pick_primary(e["by"])]
            L.append(f"| `{name}` | {d.get('Type', '')} | {d.get('FailureMode', '')} | {vmark(e['by'])} |")
        L.append("")
    return "\n".join(L).rstrip() + "\n"


def render_function(name, e, prefix, merged, here, rt=None):
    by = e["by"]
    anchor_title = prefix.replace("obj:", "") + name
    L = [f"### {anchor_title}", "", f"**Versions:** {vtext(by, rt)} `[{vcode(by, rt)}]`", ""]
    variants = group_variants(by, fn_key)
    for i, grp in enumerate(variants):
        fn = by[grp[0]]
        if len(variants) > 1:
            L += [f"**Signature in {', '.join(SHORT[g] for g in grp)}:**", ""]
        L += ["```lua", fn_signature(fn, prefix.replace("obj:", "obj:")), "```", ""]
        L += doc_lines(fn)
        if fn.get("Documentation"):
            L.append("")
        L += render_fields(fn.get("Arguments") or [], merged, here, "Argument", "")
        if fn.get("Arguments"):
            L.append("")
        L += render_fields(fn.get("Returns") or [], merged, here, "Return", "")
        if fn.get("Returns"):
            L.append("")
        fl = flags_of(fn)
        if fl:
            L += ["Flags: " + ", ".join(f"`{x}`" for x in fl), ""]
    if rt and probe_note(rt):
        L += [f"**{probe_note(rt)}.**", ""]
    return L


def render_event(name, e, merged, here):
    by = e["by"]
    L = [f"### {name}", "", f"**Versions:** {vtext(by)} `[{vcode(by)}]`", ""]
    variants = group_variants(by, ev_key)
    for grp in variants:
        ev = by[grp[0]]
        if len(variants) > 1:
            L += [f"**Payload in {', '.join(SHORT[g] for g in grp)}:**", ""]
        payload = ev.get("Payload") or []
        if payload:
            L += render_fields(payload, merged, here, "Payload", "") + [""]
        else:
            L += ["No payload.", ""]
        L += doc_lines(ev)
        fl = [x for x in flags_of(ev) if x not in ("SynchronousEvent",)]
        if ev.get("SynchronousEvent"):
            fl.insert(0, "SynchronousEvent")
        if fl:
            L += ["Flags: " + ", ".join(f"`{x}`" for x in fl), ""]
    if probe_event_note(name):
        L += [f"**{probe_event_note(name)}.**", ""]
    return L


def render_table(name, e, merged, here, lookup):
    by = e["by"]
    first = by[pick_primary(by)]
    kind = first.get("Type")
    L = [f"### {name}", "", f"*{kind}* · **Versions:** {vtext(by)} `[{vcode(by)}]`", ""]
    if kind == "Enumeration":
        L.insert(2, f"Lua: `Enum.{name}`")
        L.insert(3, "")
    lookup.append((kind.lower() if kind else "type", ("Enum." + name) if kind == "Enumeration" else name,
                   vcode(by), f"docs/api/{sys_file(here)}#{slug(name)}"))
    variants = group_variants(by, tbl_key)
    for grp in variants:
        t = by[grp[0]]
        if len(variants) > 1:
            L += [f"**In {', '.join(SHORT[g] for g in grp)}:**", ""]
        if kind == "Enumeration":
            L += ["| Name | Value |", "|---|---|"]
            for f in t.get("Fields") or []:
                L.append(f"| `{f['Name']}` | {f.get('EnumValue')} |")
            L.append("")
        elif kind == "Constants":
            L += ["| Name | Type | Value |", "|---|---|---|"]
            for f in t.get("Values") or []:
                L.append(f"| `{f['Name']}` | `{f.get('Type')}` | `{f.get('Value')}` |")
            L.append("")
        elif kind == "CallbackType":
            args = ", ".join(f"{a['Name']}: {field_sig(a)}" for a in t.get("Arguments") or [])
            L += ["```lua", f"function({args})", "```", ""]
        else:
            rows = t.get("Fields") or []
            if rows:
                L += render_fields(rows, merged, here, "Field", "") + [""]
        L += doc_lines(t)
    return L


# --------------------------------------------------------------------------- globals / events / widgets

def wiki_sig(name, w):
    args = ", ".join(p[0] for p in w["params"])
    rets = ", ".join(r[0] or r[1] for r in w["returns"])
    call = f"{name}({args})"
    return f"{rets} = {call}" if rets else call


def load_client_probe(root):
    path = f"{root}/data/client-probe.json"
    return json.load(open(path)) if os.path.exists(path) else {}


def probe_note(name):
    """What the in-game addon test found for a function, or ''. No note does not mean that addons may call it."""
    if not PROBE:
        return ""
    notes = []
    if name in PROBE["forbidden"]:
        notes.append("refused as *forbidden* when called by an addon")
    if name in PROBE["blocked"]:
        notes.append("refused as *blocked* when called by an addon without a click or key press")
    idle, combat = PROBE["secret_idle"].get(name), PROBE["secret_combat"].get(name)
    if idle:
        notes.append("returned a secret value even before combat (" + ", ".join(f'"{u}"' for u in idle) + ")")
    if combat and combat != idle:
        notes.append("returned a secret value in combat (" + ", ".join(f'"{u}"' for u in combat) + ")")
    return f"Addon test, Forever {PROBE['build']}: " + "; ".join(notes) if notes else ""


def probe_event_note(name):
    found = PROBE.get("events", {}).get(name)
    if not found:
        return ""
    text = {"ok": "works", "refused": "is refused", "unknown": 'fails with "unknown event"'}
    calls = found if isinstance(found, dict) else {"RegisterEvent": found}
    return f"Addon test, Forever {PROBE['build']}: " + ", ".join(f"`{c}` {text[v]}" for c, v in calls.items())


def load_client_usage(root):
    """data/client-usage.json (from tools/client_usage.py): usage lines read from a WoW Forever client."""
    path = f"{root}/data/client-usage.json"
    if not os.path.exists(path):
        return {"build": "", "functions": {}}
    return json.load(open(path))


def client_cell(entry, build):
    lines = " or ".join(f"`{u}`" for u in entry["usage"]).replace("|", "/")
    note = " (listed there without its namespace)" if entry.get("bare") else ""
    return f"Forever client {build}: {lines}{note}"


def load_wowpedia(root):
    """data/wowpedia-api.json (from tools/wowpedia_extract.py) keyed by the names used in this repo."""
    path = f"{root}/data/wowpedia-api.json"
    if not os.path.exists(path):
        return {}
    raw = json.load(open(path))

    def resolve(k, depth=0):
        p = raw.get(k)
        while p and "redirect" in p and depth < 5:
            k, p, depth = p["redirect"], raw.get(p["redirect"]), depth + 1
        return p

    out = {}
    for k in raw:
        p = resolve(k)
        if not p or "redirect" in p:
            continue
        if k.startswith("C ") and "." in k:
            names = ["C_" + k[2:].replace(" ", "_")]
        elif " " in k:
            names = [k.replace(" ", "_"), k.split(" ", 1)[0] + ":" + k.split(" ", 1)[1].replace(" ", "_")]
        else:
            names = [k]
        for n in names:
            out.setdefault(n, p)
    return out


def render_wowpedia(names, pages, usages, out_dir):
    """Detail pages for functions Blizzard does not document. names: {name: versions}."""
    os.makedirs(out_dir, exist_ok=True)
    by_letter = defaultdict(list)
    for n in sorted(names, key=str.lower):
        if n in pages and (pages[n].get("signature") or pages[n].get("sections") or pages[n].get("desc")):
            by_letter[n[0].upper() if n[0].isalpha() else "_"].append(n)
    done = {}
    idx = ["# Wowpedia notes for functions Blizzard does not document", "",
           "Signatures, arguments, returns, details and patch history for globals that have no Blizzard "
           "documentation, taken from a Wowpedia XML dump (pages last edited mostly 2022–2023; Wowpedia's "
           "community moved to warcraft.wiki.gg in 2023, so newer changes may be missing). Text is from Wowpedia "
           "(https://wowpedia.fandom.com), CC BY-SA 3.0. Converted from wikitext automatically, so some formatting "
           "is rough.", "",
           "Each entry also shows the client availability from this repo and, when there is one, a real call from "
           "Blizzard's own UI code, which is the best check that the wiki signature is still right.", "",
           "| Letter | Functions |", "|---|---|"]
    for letter, ns in sorted(by_letter.items()):
        idx.append(f"| [{letter}]({letter}.md) | {len(ns)} |")
        L = [f"# Wowpedia notes: {letter}", "", "[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0", ""]
        for n in ns:
            p = pages[n]
            L += [f"## {n}", "", f"**Versions:** {vtext(names[n])} `[{vcode(names[n])}]` · "
                  f"Wowpedia page edited {p.get('edited', '?')}", ""]
            if p.get("desc"):
                L += [p["desc"], ""]
            if p.get("signature"):
                L += ["```lua"] + p["signature"] + ["```", ""]
            if n in usages:
                code, fl, where = usages[n]
                L += [f"Blizzard UI call ({fl}, `{where}`):", "", "```lua", code, "```", ""]
            for sec in ("Arguments", "Returns", "Values", "Details", "Triggers events", "Patch changes"):
                if sec in p.get("sections", {}):
                    L += [f"**{sec}**", "", p["sections"][sec], ""]
            done[n] = f"docs/wowpedia/{letter}.md#{slug(n)}"
        with open(f"{out_dir}/{letter}.md", "w") as fh:
            fh.write("\n".join(L) + "\n")
    with open(f"{out_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(idx) + "\n")
    return done


def render_globals(ketho, merged, wiki, out_dir, lookup, wowpedia=None, extra_names=None, client=None):
    client = client or {"build": "", "functions": {}}
    # name -> documented system key
    documented = {}
    for key, s in merged.systems.items():
        if s["kind"] == "system":
            for fn in s["functions"]:
                documented[(s["namespace"] + "." + fn) if s["namespace"] else fn] = (key, fn)
    allnames = defaultdict(set)
    for fl in FKEYS:
        for n in ketho[fl]["globals"]:
            allnames[n].add(fl)
    luanames = defaultdict(set)
    for fl in FKEYS:
        for n in ketho[fl]["lua"]:
            luanames[n].add(fl)
    stats = defaultdict(int)
    by_letter = defaultdict(list)
    for n in sorted(allnames, key=str.lower):
        if "." in n and n in documented:
            # namespaced and documented: its page in docs/api already has runtime-checked availability
            lookup.append(("global", n, vcode(allnames[n]), f"docs/api/{sys_file(documented[n][0])}#{slug(n)}"))
            stats["blizzard"] += 1
            continue
        by_letter[n[0].upper() if n[0].isalpha() else "_"].append(n)
    os.makedirs(out_dir, exist_ok=True)
    usages = find_usages(SRC, [n for n in set(allnames) | set(extra_names or {}) if n not in documented and "." not in n])
    wp_names = {n: v for n, v in allnames.items() if n not in documented}
    for n, v in (extra_names or {}).items():
        wp_names.setdefault(n, v)
    wp_done = render_wowpedia(wp_names, wowpedia or {}, usages, os.path.join(os.path.dirname(out_dir), "wowpedia"))
    stats["wowpedia_pages"] = len(wp_done)
    index = ["# Global functions", "",
             "Every global function that exists in each client, documented by Blizzard or not "
             "(from Ketho's BlizzardInterfaceResources dumps). Documented `C_` namespace functions are not repeated "
             "here: see [../api/INDEX.md](../api/INDEX.md). The `C` page lists only the `C_` functions that exist "
             "in a client but are missing from Blizzard's docs.", "",
             "Each row says where the signature comes from:",
             "- **Blizzard docs**: the full signature from Blizzard's own export, linked.",
             "- **wiki**: signature from warcraft.wiki.gg via Ketho's annotations. It describes Retail; "
             "Classic clients usually match, but check the wiki page for Classic differences.",
             "- **Wowpedia**: undocumented by Blizzard; signature from the Wowpedia dump, with a *Wowpedia notes* "
             "link to arguments, returns, details and patch history ([../wowpedia/INDEX.md](../wowpedia/INDEX.md)).",
             "- **Forever client**: the usage line built into the WoW Forever client, for functions Blizzard's export "
             "leaves out. It comes from Blizzard, so **trust its arguments over the Signature column** when they "
             "differ; `[x]` means optional. It rarely names the return values, and a few lines have typos.",
             "- **inferred from Blizzard UI**: undocumented, so the *Signature* column shows the most informative "
             "line where Blizzard's own UI code calls it (Classic code first). It shows real argument and return "
             "names, but it is a usage example, not a full signature.",
             "- **none**: undocumented and never called by Blizzard's UI. Read the wiki page linked, or the FrameXML source in Gethe/wow-ui-source.",
             "", "Lua-defined compatibility globals (such as `CombatLogGetCurrentEventInfo`) are not in these "
             "tables; see [deprecated-aliases.md](deprecated-aliases.md).",
             "", "| Letter | Count |", "|---|---|"]
    for letter, names in sorted(by_letter.items()):
        index.append(f"| [{letter}]({letter}.md) | {len(names)} |")
        L = [f"# Global functions: {letter}", "", "[All letters](INDEX.md)", "",
             "| Function | " + " | ".join(SHORT[k] for k in FKEYS) + " | Signature | Source |",
             "|---|" + "---|" * len(FKEYS) + "---|---|"]
        for n in names:
            vers = allnames[n]
            if n in documented:
                key, short = documented[n]
                fn = merged.systems[key]["functions"][short]["by"]
                ns = merged.systems[key]["namespace"]
                sig = fn_signature(fn[pick_primary(fn)], ns + "." if ns else "")
                src = f"[Blizzard docs](../api/{sys_file(key)}#{slug(n)})"
                stats["blizzard"] += 1
            elif n in wiki:
                sig = wiki_sig(n, wiki[n])
                src = f"[wiki]({WIKI}API_{n})"
                stats["wiki"] += 1
            elif n in wp_done and wowpedia[n].get("signature"):
                sig = wowpedia[n]["signature"][0]
                src = f"Wowpedia"
                stats["wowpedia"] += 1
            elif n in usages:
                code, fl, where = usages[n]
                sig = code
                src = f"inferred from Blizzard UI ({fl} `{where}`) · [wiki]({WIKI}API_{n})"
                stats["usage"] += 1
            else:
                sig = ""
                src = f"none · [wiki]({WIKI}API_{n})"
                stats["none"] += 1
            if n in client["functions"] and n not in documented:
                src = client_cell(client["functions"][n], client["build"]) + " · " + src
                stats["client"] += 1
            if probe_note(n):
                src = f"**{probe_note(n)}** · " + src
            sig_cell = f"`{sig}`".replace("|", "/") if sig else ""
            if n in wp_done:
                src += f" · [Wowpedia notes](../../{wp_done[n]})"
            L.append(f"| `{n}` | {vmark(vers)} | {sig_cell} | {src} |")
            lookup.append(("global", n, vcode(vers), wp_done.get(n, f"docs/globals/{letter}.md")))
        with open(f"{out_dir}/{letter}.md", "w") as fh:
            fh.write("\n".join(L) + "\n")
    index += ["", "## Lua standard library available to addons", "",
              "| Function | " + " | ".join(SHORT[k] for k in FKEYS) + " |", "|---|" + "---|" * len(FKEYS)]
    for n in sorted(luanames, key=str.lower):
        index.append(f"| `{n}` | {vmark(luanames[n])} |")
        lookup.append(("lua", n, vcode(luanames[n]), "docs/globals/INDEX.md"))
    index += ["", f"Signature coverage: {stats['blizzard']} from Blizzard docs, {stats['wiki']} from the wiki, "
              f"{stats['usage']} inferred from Blizzard's UI code, {stats['none']} with nothing. "
              f"{stats['client']} undocumented functions also have a usage line from the Forever client."]
    with open(f"{out_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(index) + "\n")
    return stats


def render_aliases(aliases, out_dir, lookup):
    names = defaultdict(dict)
    for fl in FKEYS:
        for n, (target, rel) in aliases[fl].items():
            names[n][fl] = (target, rel)
    L = ["# Deprecated aliases and Lua-defined compatibility globals", "",
         "These globals are not C functions: Blizzard defines them in Lua inside the `Blizzard_Deprecated*` "
         "addons so that old addon code keeps working (for example `CombatLogGetCurrentEventInfo` is an alias of "
         "`C_CombatLog.GetCurrentEventInfo` in the Classic clients). They can disappear in any patch, so new code "
         "should call the target directly. Many of these files start with "
         "`if not GetCVarBool(\"loadDeprecationFallbacks\") then return end`, so the alias only exists while that "
         "CVar is on. ◦ means the file defines the alias but its target function is missing from that client "
         "(for example `CombatLogGetCurrentEventInfo` in Forever and Retail, where the combat log reader moved to "
         "the secure environment), so the alias is `nil` there.", "",
         "| Global | " + " | ".join(SHORT[k] for k in FKEYS) + " | Points to | Defined in |",
         "|---|" + "---|" * len(FKEYS) + "---|---|"]
    for n in sorted(names, key=str.lower):
        d = names[n]
        first = d[next(k for k in FKEYS if k in d)]
        tgt = first[0]
        tgt_cell = f"`{tgt}`" if not tgt.startswith("(") else tgt
        rt = tgt if "." in tgt else None  # an alias of a C_ function is only usable where that function exists
        L.append(f"| `{n}` | {vmark(d, rt)} | {tgt_cell} | `{first[1]}` |")
        lookup.append(("alias", n, vcode(d, rt), "docs/globals/deprecated-aliases.md"))
    with open(f"{out_dir}/deprecated-aliases.md", "w") as fh:
        fh.write("\n".join(L) + "\n")
    return len(names)


def render_events(ketho, merged, wiki_events, out_dir, lookup):
    docmap = {}  # event -> (system key, {flavor: def})
    for key, s in merged.systems.items():
        for name, e in s["events"].items():
            docmap[name] = (key, e["by"])
    vers = defaultdict(set)
    group = {}
    for fl in FKEYS:
        for sysname, evs in ketho[fl]["events"].items():
            for ev in evs:
                vers[ev].add(fl)
                group.setdefault(ev, sysname)
    for ev, (key, by) in docmap.items():
        vers[ev] |= set(by)
    os.makedirs(out_dir, exist_ok=True)
    by_letter = defaultdict(list)
    for ev in sorted(vers):
        by_letter[ev[0]].append(ev)
    index = ["# Events", "",
             "Every event each client can fire (Ketho's dumps plus Blizzard's docs). Payloads come from "
             "Blizzard's docs where documented (linked), else from the wiki-derived annotations "
             "(Retail-centric, marked *wiki*).", "",
             "Note: `COMBAT_LOG_EVENT_UNFILTERED` has no payload; call `CombatLogGetCurrentEventInfo()` "
             "in the handler. See [../guides/addon-cookbook.md](../guides/addon-cookbook.md).", "",
             "**Callback event** marks events that Blizzard's export flags `CallbackEvent`. Blizzard's own UI listens "
             "to them with `RegisterEventCallback` rather than `RegisterEvent`; "
             "`C_EventUtils.IsCallbackEvent(name)` tells them apart in game.", "",
             "| Letter | Count |", "|---|---|"]
    for letter, evs in sorted(by_letter.items()):
        index.append(f"| [{letter}]({letter}.md) | {len(evs)} |")
        L = [f"# Events: {letter}", "", "[All letters](INDEX.md)", "",
             "| Event | " + " | ".join(SHORT[k] for k in FKEYS) + " | Payload | Docs |",
             "|---|" + "---|" * len(FKEYS) + "---|---|"]
        for ev in evs:
            if ev in docmap:
                key, by = docmap[ev]
                d = by[pick_primary(by)]
                payload = ", ".join(f"{p['Name']}: {field_sig(p)}" for p in d.get("Payload") or [])
                src = f"[{key}](../api/{sys_file(key)}#{slug(ev)})"
                if d.get("CallbackEvent"):
                    src += " · **Callback event**"
            else:
                payload = wiki_events.get(ev, "")
                payload = (payload + " *wiki*") if payload else ""
                src = f"[wiki]({WIKI}{ev})"
            L.append(f"| `{ev}` | {vmark(vers[ev])} | {payload.replace('|', '/')} | {src} |")
            lookup.append(("event", ev, vcode(vers[ev]),
                           f"docs/api/{sys_file(docmap[ev][0])}#{slug(ev)}" if ev in docmap else f"docs/events/{letter}.md"))
        with open(f"{out_dir}/{letter}.md", "w") as fh:
            fh.write("\n".join(L) + "\n")
    with open(f"{out_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(index) + "\n")
    return len(vers)


def render_widgets(ketho, merged, out_dir, lookup):
    os.makedirs(out_dir, exist_ok=True)
    types = defaultdict(lambda: {"versions": set(), "inherits": {}, "methods": defaultdict(set)})
    for fl in FKEYS:
        for t, d in ketho[fl]["widgets"].items():
            w = types[t]
            w["versions"].add(fl)
            w["inherits"][fl] = d.get("inherits", [])
            for m in d.get("methods", []):
                w["methods"][m].add(fl)
    # Documented FrameAPI* systems give signatures for many methods
    docsig = {}
    for key, s in merged.systems.items():
        if s["kind"] == "scriptobject":
            for name, e in s["functions"].items():
                docsig.setdefault(name, (key, e["by"]))
    idx = ["# Widget API (frames, textures, font strings, animations...)", "",
           "Methods per widget type, from Ketho's dumps of each client. Methods are inherited: "
           "a `Button` also has every `Frame`, `Region`, `ScriptRegion`, `Object` and `FrameScriptObject` method.",
           "Where Blizzard documents a method (the `FrameAPI*`/`SimpleFrameAPI` exports), the signature is linked.", "",
           "| Widget type | Inherits | " + " | ".join(SHORT[k] for k in FKEYS) + " | Methods |",
           "|---|---|" + "---|" * len(FKEYS) + "---|"]
    for t in sorted(types):
        w = types[t]
        inh = next((w["inherits"][k] for k in FKEYS if k in w["inherits"]), [])
        idx.append(f"| [{t}]({t}.md) | {', '.join(inh)} | {vmark(w['versions'])} | {len(w['methods'])} |")
        L = [f"# {t}", "", f"- **Present in:** {vtext(w['versions'])}",
             f"- **Inherits:** {', '.join(f'[{x}]({x}.md)' for x in inh) or 'nothing'}", "",
             "| Method | " + " | ".join(SHORT[k] for k in FKEYS) + " | Signature |",
             "|---|" + "---|" * len(FKEYS) + "---|"]
        for m in sorted(w["methods"]):
            sig = ""
            if m in docsig:
                key, by = docsig[m]
                sig = f"[`{fn_signature(by[pick_primary(by)], t + ':')}`](../api/{sys_file(key)}#{slug(m)})"
            L.append(f"| `{m}` | {vmark(w['methods'][m])} | {sig.replace('|', '/')} |")
            lookup.append(("widget", f"{t}:{m}", vcode(w["methods"][m]), f"docs/widgets/{t}.md"))
        with open(f"{out_dir}/{t}.md", "w") as fh:
            fh.write("\n".join(L) + "\n")
    with open(f"{out_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(idx) + "\n")


# --------------------------------------------------------------------------- main

def build_version(src, branch):
    p = f"{src}/ui_{branch}/.build"
    return read(p).strip() if os.path.exists(p) else "?"


SRC = None


def main(src, root):
    global SRC
    PROBE.update(load_client_probe(root))
    SRC = src
    merged = Merged()
    ketho = {}
    aliases = {}
    defs = {}
    builds = {}
    for key, branch, _, _ in FLAVORS:
        for sysdef in load_blizzard_docs(src, branch):
            merged.add(key, sysdef)
        ketho[key] = load_ketho(src, branch)
        aliases[key] = load_deprecated_aliases(src, branch)
        defs[key] = index_lua_definitions(src, branch)
        builds[key] = build_version(src, branch)
    wiki_funcs, wiki_events = load_wiki_annotations(src)
    for k in FKEYS:
        RUNTIME[k] = set(ketho[k]["globals"]) | set(ketho[k]["lua"])

    api_dir = f"{root}/docs/api"
    os.makedirs(api_dir, exist_ok=True)
    for f in glob(f"{root}/docs/*/*.md"):
        if not any(d in f for d in ("/guides/", "/battlenet/", "/changes/")):
            os.remove(f)
    lookup = []
    for key, s in sorted(merged.systems.items()):
        with open(f"{api_dir}/{sys_file(key)}", "w") as fh:
            fh.write(render_system(s, merged, lookup))

    # API index
    idx = ["# API systems index", "",
           "One file per Blizzard-documented system. `C_` namespaces are listed by namespace; systems "
           "without a namespace document global functions; `Widget_*` files are script-object methods.", "",
           "Counts are functions / events / types in each flavor (blank = system absent).", "",
           "| System | " + " | ".join(SHORT[k] for k in FKEYS) + " |", "|---|" + "---|" * len(FKEYS)]
    for key, s in sorted(merged.systems.items(), key=lambda kv: kv[0].lower()):
        cells = []
        for fl in FKEYS:
            if fl not in s["versions"]:
                cells.append("")
                continue
            nf = sum(1 for e in s["functions"].values() if fl in e["by"])
            ne = sum(1 for e in s["events"].values() if fl in e["by"])
            nt = sum(1 for e in s["tables"].values() if fl in e["by"])
            cells.append(f"{nf}/{ne}/{nt}")
        idx.append(f"| [{key}]({sys_file(key)}) | " + " | ".join(cells) + " |")
    with open(f"{api_dir}/INDEX.md", "w") as fh:
        fh.write("\n".join(idx) + "\n")

    alias_names = defaultdict(set)
    for fl in FKEYS:
        for n in aliases[fl]:
            alias_names[n].add(fl)
    gstats = render_globals(ketho, merged, wiki_funcs, f"{root}/docs/globals", lookup,
                            load_wowpedia(root), alias_names, load_client_usage(root))
    nfx = render_framexml(ketho, defs, f"{root}/docs/framexml", lookup)
    nalias = render_aliases(aliases, f"{root}/docs/globals", lookup)
    nevents = render_events(ketho, merged, wiki_events, f"{root}/docs/events", lookup)
    render_widgets(ketho, merged, f"{root}/docs/widgets", lookup)

    # Machine-friendly lookup table
    os.makedirs(f"{root}/data", exist_ok=True)
    seen = set()
    with open(f"{root}/data/lookup.tsv", "w") as fh:
        fh.write("# kind\tname\tversions(" + "".join(SHORT[k][0] for k in FKEYS) + ")\tfile\n")
        for row in sorted(lookup, key=lambda r: (r[1].lower(), r[0])):
            if row in seen:
                continue
            seen.add(row)
            fh.write("\t".join(row) + "\n")

    # Merged JSON of the Blizzard-documented API (compact)
    def strip(o):
        if isinstance(o, dict):
            return {k: strip(v) for k, v in o.items() if k != "_file"}
        if isinstance(o, list):
            return [strip(x) for x in o]
        return o
    out = {"flavors": {k: {"branch": b, "label": lab, "build": builds[k]} for k, b, _, lab in FLAVORS},
           "systems": {}}
    for key, s in merged.systems.items():
        out["systems"][key] = {
            "namespace": s["namespace"], "kind": s["kind"], "versions": [k for k in FKEYS if k in s["versions"]],
            "functions": {n: strip(e["by"]) for n, e in s["functions"].items()},
            "events": {n: strip(e["by"]) for n, e in s["events"].items()},
            "tables": {n: strip(e["by"]) for n, e in s["tables"].items()},
        }
    with open(f"{root}/data/blizzard-api.json", "w") as fh:
        json.dump(out, fh, separators=(",", ":"), sort_keys=True)

    with open(f"{root}/data/builds.json", "w") as fh:
        json.dump(out["flavors"], fh, indent=2)

    stats = {
        "systems": len(merged.systems),
        "documented_functions": sum(len(s["functions"]) for s in merged.systems.values()),
        "documented_events": sum(len(s["events"]) for s in merged.systems.values()),
        "documented_types": sum(len(s["tables"]) for s in merged.systems.values()),
        "all_events": nevents, "deprecated_aliases": nalias, "framexml_functions": nfx, "globals": gstats, "builds": builds,
    }
    with open(f"{root}/data/stats.json", "w") as fh:
        json.dump(stats, fh, indent=2)
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
