"""Audit check (2026-12-09): Car Prototypes 'Derived values', axle loads and Davis rolling resistance for freight cars
whose loaded weight is empty + rating. Flags table differences and values that sit on a rounding half. Writes nothing."""
import re, math, sys
p=sys.argv[1]; txt=open(p,encoding='utf-8').read().splitlines()
def rows(pred):
    i=next(k for k,l in enumerate(txt) if pred(l)); out=[]
    for l in txt[i+2:]:
        if not l.startswith('|'): break
        out.append([c.strip() for c in l.strip().strip('|').split(' | ')])
    return out
main=[]
for k,l in enumerate(txt[:140]):
    if l.startswith('| ') and '|' in l[2:]:
        c=[x.strip() for x in l.strip().strip('|').split(' | ')]
        if len(c)>=8: main.append(c)
der=rows(lambda l: l.startswith('| Car | Axles | Truck centers'))
hu=lambda x,d=1: math.floor(round(x*10**d,9)+0.5)/10**d
def near_half(x,d=1): 
    f=x*10**d; return abs(f-math.floor(f)-0.5)<0.004
n=0; diffs=[]; halves=[]; skipped=0
for d in der:
    m=[r for r in main if r[0]==d[0]]
    if len(m)!=1 or d[1] in ('–',''): skipped+=1; continue
    r=m[0]
    wcell=r[6] if re.search(r'[\d,]+ lb',r[6]) else None
    ccell=next((c for c in r if re.match(r'~?[\d.]+ tons',c)),None)
    if not wcell or not ccell or 'gal' in ' '.join(r[:8]) : skipped+=1; continue
    W=float(re.search(r'([\d,]+) lb',wcell).group(1).replace(',','')); tons=float(re.match(r'~?([\d.]+) tons',ccell).group(1)); ax=int(d[1])
    Wl=W+tons*2000; n+=1
    for lab,w,cell in (('empty',W,d[3]),('loaded',Wl,d[4])):
        if cell in ('–',''): continue
        raw=w*0.45359237/1000/ax; t=float(re.search(r'[\d.]+',cell).group())
        if hu(raw)!=t: diffs.append(f'{d[0]} axle {lab}: table {t}, calc {raw:.4f}')
        if near_half(raw): halves.append(f'{d[0]} axle {lab}: {raw:.4f} (table {t})')
    for lab,w,cell in (('empty',W,d[5]),('loaded',Wl,d[6])):
        mm=re.match(r'([\d.]+) lb/ton \((\d+) lb\)',cell)
        if not mm: continue
        st=w/2000; dv=1.3+29/(st/ax); tot=dv*st
        if hu(dv)!=float(mm.group(1)) or hu(tot,0)!=float(mm.group(2)): diffs.append(f'{d[0]} Davis {lab}: table {mm.group(1)} ({mm.group(2)}), calc {dv:.3f} ({tot:.2f})')
        if near_half(dv): halves.append(f'{d[0]} Davis {lab}: {dv:.4f} (table {mm.group(1)})')
        if near_half(tot,0): halves.append(f'{d[0]} Davis total {lab}: {tot:.3f} (table {mm.group(2)})')
print('rows checked',n,'skipped',skipped,'of',len(der))
print('DIFFERENCES:'); [print('  ',x) for x in diffs]
print('ON A HALF (within 0.004 of a step):'); [print('  ',x) for x in halves]
