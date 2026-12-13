"""Audit check (2026-12-09): Engine Data 'Engine derived values', heating surface / grate and / cylinder volume,
recalculated from the note's own tables. Prints differences only. Reads the note; writes nothing."""
import re, math, sys
p=sys.argv[1]
txt=open(p,encoding='utf-8').read().splitlines()
def rows(hdr):
    i=next(k for k,l in enumerate(txt) if l.startswith(hdr)); out=[]
    for l in txt[i+2:]:
        if not l.startswith('|'): break
        out.append([c.strip() for c in l.strip().strip('|').split(' | ')])
    return out
main=rows('| Engine | Level (year) | Size |'); der=rows('| Engine | Axles (total / driving)'); dim=rows('| Engine | Length (engine) |')
num=lambda s: float(re.sub(r'[^\d.]','',s.split('(')[0].replace(',','')) or 'nan')
hu=lambda x: math.floor(round(x,6)+0.5)
def cylvol(c):
    c=c.replace(' ','')
    m=re.fullmatch(r'(?:(\d)×)?([\d.½¼¾]+)×([\d.]+)',c)
    if not m: return None
    n=int(m.group(1) or 2); fr={'½':.5,'¼':.25,'¾':.75}
    b=m.group(2); bore=float(re.sub('[½¼¾]','',b) or 0)+sum(fr[x] for x in b if x in fr)
    return n*math.pi/4*bore**2*float(m.group(3))/1728
ALIAS=[('Bully Boy','Bully Boy'),('San Juan','San Juan'),('Glenbrook','Glenbrook'),('DSP&P No. 51','DSP&P 51'),('Watauga','Watauga'),
('Brooks 2-6-0','Brooks U&N'),('Unaka','Unaka'),('BRB&L No. 5','BRB&L No. 5'),('Baldwin 10-26-E','10-26-E'),('Forney','Forney'),
('Brooks B-4F','B-4F'),('K-27','K-27'),('Porter 0-4-2T','Porter 0-4-2T'),('EBT','EBT'),('Bridgton','B&SR'),('Sumpter Valley No. 18','SV No. 18'),
('Sumpter Valley No. 19','SV No. 19'),('Porter 0-4-0ST','Porter 0-4-0ST'),('Climax C','Climax C'),('Lima Shay 70-3','Lima Shay 70-3')]
cl=lambda x: re.sub(r'[*]','',x)
def match(tab,name):
    key=cl(name)
    c=[r for r in tab if cl(r[0])==key]
    if len(c)==1: return c[0]
    for a,b in ALIAS:
        if a in key:
            c=[r for r in tab if b in cl(r[0])]
            return c[0] if len(c)==1 else None
    c=[r for r in tab if key.startswith(cl(r[0])) or cl(r[0]).startswith(key)]
    return c[0] if len(c)==1 else None
n=0; skipped=[]
for d in der:
    m=match(main,d[0]); dm=match(dim,d[0])
    if not m or not dm: skipped.append(d[0]+' (no match)'); continue
    hs=num(dm[6]); gr=num(m[11]); cv=cylvol(m[3])
    if cv is None or hs!=hs: skipped.append(d[0]+' (cylinders or surface not parsed: '+m[3]+')'); continue
    n+=1
    eg,ec=hu(hs/gr),hu(hs/cv)
    if (eg,ec)!=(int(num(d[6])),int(num(d[7]))):
        print(f"DIFF {d[0]}: table {d[6]} / {d[7]}; from {dm[6]} sq ft, grate {m[11]}, cylinders {m[3]}: {hs/gr:.2f} -> {eg} / {hs/cv:.2f} -> {ec}")
print('checked',n,'of',len(der)); print('skipped:',skipped)
