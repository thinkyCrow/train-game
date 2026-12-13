"""Audit check (2026-12-09): Engine Data 'Engine derived values', heating surface / grate and / cylinder volume,
recalculated from firebox + tubes. Parts are read (not run) from foldin_engine_data.py's engine list, which holds them
before rounding; engines missing there are reported. Prints differences only. Writes nothing."""
import re, ast, math, sys
note, foldin = sys.argv[1], sys.argv[2]
E=[]
for l in open(foldin,encoding='utf-8'):
    l=l.strip()
    if l.startswith('("') and l.rstrip(',').endswith(')'):
        try:
            t=ast.literal_eval(l.rstrip(','))
            if len(t)==19: E.append(t)
        except Exception: pass
txt=open(note,encoding='utf-8').read().splitlines()
i=next(k for k,l in enumerate(txt) if l.startswith('| Engine | Axles (total / driving)')); der=[]
for l in txt[i+2:]:
    if not l.startswith('|'): break
    der.append([c.strip() for c in l.strip().strip('|').split(' | ')])
hu=lambda x: math.floor(round(x,6)+0.5)
by={t[0]:t for t in E}; n=0; missing=[]
for d in der:
    t=by.get(d[0])
    if not t: missing.append(d[0]); continue
    (name,lv,sz,cyl,nc,b,st,D,psi,r,te,W,Wd,gr,fb,tu,ax,dax,_)=t
    if 'K-27' in name: continue
    n+=1; hs=fb+tu; cv=nc*math.pi/4*b*b*st/1728
    exp=(hu(hs/gr),hu(hs/cv)); cur=(int(d[6]),int(d[7]))
    if exp!=cur: print(f"DIFF {name}: table {cur}; parts {fb}+{tu}={hs:g}: {hs/gr:.2f} / {hs/cv:.2f} -> {exp}")
print('checked',n,'of',len(der),'| engine list',len(E)); print('not in the script list:',missing)
