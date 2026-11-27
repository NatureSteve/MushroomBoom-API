# Usage (from the cloned FuzzyStatic/blizzard dir): python3 fz_extract.py wowgd.go wowcgd.go wowc1xgd.go wowcanngd.go wowp.go -> fz.json
import re,sys,json
out={}
for f in sys.argv[1:]:
    s=open(f).read()
    for m in re.finditer(r'func \(c \*Client\) (\w+)\((.*?)\) \(.*?\{(.*?)\n\}', s, re.S):
        name,args,body=m.groups()
        p=re.search(r'fmt\.Sprintf\(\s*"([^"]+)"',body) or re.search(r'\n\s*"(/[^"]+)"',body)
        ns=re.search(r'c\.Get(\w+)Namespace\(\)',body)
        if not p: continue
        path=p.group(1)
        params=[a.strip().split()[0] for a in args.split(',') if a.strip() and not a.strip().startswith('ctx') and 'opts' not in a]
        for prm in params: path=re.sub(r'%[ds]', '{'+prm+'}', path, count=1)
        path=path.replace('%s','')
        if 'opts' in args: path+='?<search params>'
        out.setdefault(f,[]).append((name,path,ns.group(1) if ns else 'none'))
json.dump(out,open('fz.json','w'),indent=1)
for f,v in out.items(): print(f,len(v)); [print('  ',*x) for x in v[:4]]
