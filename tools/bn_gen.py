# Usage: run in the dir holding fz.json; writes bn_body.md (append to docs/battlenet/game-data-apis.md after the header).
import json,re,collections
d=json.load(open('fz.json'))
NS={'Static':'static-{region}','Dynamic':'dynamic-{region}','Profile':'profile-{region}',
'StaticClassic':'static-classic-{region}','DynamicClassic':'dynamic-classic-{region}','ProfileClassic':'profile-classic-{region}',
'StaticClassic1x':'static-classic1x-{region}','DynamicClassic1x':'dynamic-classic1x-{region}','ProfileClassic1x':'profile-classic1x-{region}',
'StaticClassicAnn':'static-classicann-{region}','DynamicClassicAnn':'dynamic-classicann-{region}','ProfileClassicAnn':'profile-classicann-{region}'}
def cat(path):
    p=path.split('?')[0].split('/')
    if p[1]=='profile': return 'Profile: '+(p[4] if len(p)>5 and p[3]=='character' and len(p)>6 else ('character' if p[3]=='character' else p[2]+'/'+p[3]))
    seg=p[3]
    if seg in ('media','search'): seg=p[4]
    return seg
L=[]
def section(title,f,note):
    L.append(f"## {title}\n\n{note}\n")
    groups=collections.OrderedDict()
    for name,path,ns in d[f]:
        groups.setdefault(cat(path),[]).append((name,path,ns))
    L.append("| Area | Method | Path | Namespace |\n|---|---|---|---|")
    for g,rows in sorted(groups.items()):
        for name,path,ns in rows:
            L.append(f"| {g} | GET | `{path}` | `{NS.get(ns,ns)}` |")
    L.append("")
section("Retail Game Data","wowgd.go","Namespace `static-*` is for data that changes with patches, `dynamic-*` for live data (realms, auctions, leaderboards).")
section("Classic Era Game Data (Vanilla 1.15 realms, incl. Hardcore)","wowc1xgd.go","Same paths as the progression Classic set, but with the `classic1x` namespaces.")
section("Anniversary realms Game Data","wowcanngd.go","Same paths with the `classicann` namespaces. **Unverified guess:** the namespace name is taken from the client library listed below, not from Blizzard's page.")
section("Progression Classic Game Data (MoP Classic and earlier progression realms)","wowcgd.go","`static-classic-*` / `dynamic-classic-*` namespaces.")
section("Profile APIs (Retail; Classic uses the same paths with profile-classic*/profile-classic1x* namespaces)","wowp.go","`/profile/user/wow` needs a user OAuth token (authorization code flow, scope `wow.profile`); the character endpoints work with client credentials.")
open('bn_body.md','w').write("\n".join(L))
print(len(L))
