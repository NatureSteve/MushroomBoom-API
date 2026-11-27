#!/usr/bin/env python3
"""Extract the "API ..." function pages from a Wowpedia MediaWiki XML dump into data/wowpedia-api.json.

Usage: python3 -I tools/wowpedia_extract.py <wowpedia_pages_current.xml> data/wowpedia-api.json

Only the parts useful for a reference are kept, converted from wikitext to rough Markdown: the short
description, the signature line(s), and the Arguments, Returns, Details and Patch changes sections.
Wowpedia text is CC BY-SA 3.0 (https://wowpedia.fandom.com); keep that attribution with anything built from it.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET

NS = "{http://www.mediawiki.org/xml/export-0.11/}"
KEEP = {"arguments": "Arguments", "parameters": "Arguments", "returns": "Returns", "return values": "Returns",
        "values": "Values", "details": "Details", "notes": "Details", "note": "Details",
        "patch changes": "Patch changes", "patch history": "Patch changes", "history": "Patch changes",
        "triggers events": "Triggers events"}


def wikitable(t):
    rows, cur = [], None
    for line in t.splitlines()[1:]:
        line = line.strip()
        if line.startswith("|}"):
            break
        if line.startswith("|-"):
            cur = None
            continue
        if line.startswith("!"):
            rows.append(("h", [c.strip() for c in line[1:].split("!!")]))
        elif line.startswith("|"):
            cells = [c.strip() for c in line[1:].split("||")]
            if cur is None:
                cur = []
                rows.append(("d", cur))
            cur.extend(cells)
    if not rows:
        return ""
    width = max(len(r[1]) for r in rows)
    out = []
    head = rows[0][1] if rows[0][0] == "h" else [""] * width
    out.append("| " + " | ".join(head + [""] * (width - len(head))) + " |")
    out.append("|" + "---|" * width)
    for kind, cells in rows[1:] if rows[0][0] == "h" else rows:
        out.append("| " + " | ".join(c.replace("|", "/") for c in cells + [""] * (width - len(cells))) + " |")
    return "\n" + "\n".join(out) + "\n"


def wiki_to_md(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<ref[^>/]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<syntaxhighlight[^>]*>(.*?)</syntaxhighlight>", lambda m: "\n```lua\n" + m.group(1).strip() + "\n```\n", t, flags=re.S)
    t = re.sub(r"</?(code|tt)>", "`", t)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = re.sub(r"</?(sup|sub|small|span|div|onlyinclude|includeonly|noinclude)[^>]*>", "", t)
    # templates
    t = re.sub(r"\{\{api\|(?:t=\w+\|)?([^}|]+)(?:\|[^}]*)?\}\}(\(\))?", r"`\1\2`", t)
    t = re.sub(r"\{\{apitype\|([^}]+)\}\}", lambda m: "`" + m.group(1).replace("|", " ") + "`", t)
    t = re.sub(r"\{\|.*?\n\|\}", lambda m: wikitable(m.group(0)), t, flags=re.S)
    t = re.sub(r"\{\{Patch ([\d.]+)\|note=([^}]*)\}\}", r"Patch \1: \2", t)
    t = re.sub(r"\{\{(?:wowapi|apinavbox|tocright|icon-[\w-]+|Deprecated|Classic only|nocat|stub)[^}]*\}\}", "", t, flags=re.I)
    t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    # links
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[(https?://\S+) ([^\]]+)\]", r"[\2](\1)", t)
    t = re.sub(r"'''(.*?)'''", r"**\1**", t)
    t = re.sub(r"''(.*?)''", r"*\1*", t)
    out = []
    for line in t.splitlines():
        m = re.match(r"^:*;\s*([^:]+?)\s*:\s*(.*)$", line)
        if m:
            depth = len(line) - len(line.lstrip(":"))
            out.append("  " * max(depth - 1, 0) + f"- **{m.group(1).strip()}**: {m.group(2).strip()}")
            continue
        m = re.match(r"^:*;\s*(.+)$", line)
        if m:
            out.append(f"- **{m.group(1).strip()}**")
            continue
        m = re.match(r"^(\*+)\s*(.*)$", line)
        if m:
            out.append("  " * (len(m.group(1)) - 1) + "- " + m.group(2))
            continue
        out.append(line.lstrip(":"))
    md = "\n".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


def parse_page(text):
    text = text.replace("\r", "")
    first = re.search(r"^==", text, re.M)
    head = text[: first.start()] if first else text
    sigs = [l.strip() for l in head.splitlines() if l.startswith(" ") and "(" in l]
    desc_lines = [l for l in head.splitlines() if l.strip() and not l.startswith(" ")]
    desc = wiki_to_md("\n".join(desc_lines))
    sections = {}
    for m in re.finditer(r"^(={2,3})\s*'*([^=']+?)'*\s*\1\s*$(.*?)(?=^={2,3}[^=]|\Z)", text, re.M | re.S):
        key = KEEP.get(m.group(2).strip().lower())
        if key:
            body = wiki_to_md(m.group(3))
            if body:
                sections[key] = (sections.get(key, "") + "\n\n" + body).strip()
    return {"desc": desc, "signature": [wiki_to_md(s) for s in sigs], "sections": sections}


def main(xml_path, out_path):
    pages, redirects = {}, {}
    for _, el in ET.iterparse(xml_path):
        if el.tag != NS + "page":
            continue
        title = el.findtext(NS + "title") or ""
        if title.startswith("API "):
            rev = el.find(NS + "revision")
            text = rev.findtext(NS + "text") or ""
            name = title[4:].strip()  # spaces kept: "C Container.X", "Frame SetPoint", "CombatLog Object IsA"
            m = re.match(r"#redirect\s*\[\[API[ _]([^\]|#]+)", text, re.I)
            if m:
                redirects[name] = m.group(1).strip().replace("_", " ")
            else:
                p = parse_page(text)
                p["edited"] = (rev.findtext(NS + "timestamp") or "")[:10]
                p["title"] = title
                pages[name] = p
        el.clear()
    for src, dst in redirects.items():
        if src not in pages and dst in pages:
            pages[src] = {"redirect": dst}
    with open(out_path, "w") as fh:
        json.dump(pages, fh, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    print(f"{len(pages)} pages ({len(redirects)} redirects) -> {out_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
