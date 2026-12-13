"""Car curve limits (Mechanics D1), decided 2026-12-05: the wheelbase rule for every car.
Rule (a), the two-axle rule: practicable = 3.8 x rigid wheelbase (a four-wheel car's wheelbase, or the truck
wheelbase of a car on trucks); advised = 1.25 x practicable (the rod-engine ratio). Rigid wheelbases are read
from Car Prototypes (main table). Rounded to the nearest foot. Coupler swing between cars is a separate check (open)."""
import re, os, math
hu=lambda x:int(math.floor(round(x,6)+0.5))   # exact halves round up (decided 2026-12-09)
FREIGHT=2.8; PASSENGER=1.85
PASS=('Coach','Combination','Mail','Parlor','Secure express','Open observation')
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../03-Content/Car Prototypes.md")
def ft(s):
    m=re.match(r"\s*(\d+)'\s*(\d+)?(½)?",s)
    if not m: return None
    return int(m.group(1))+(int(m.group(2) or 0)+(0.5 if m.group(3) else 0))/12
def lengths():
    L=open(F,encoding="utf-8").read().split("\n"); s=L.index("## Length over couplers (user-sourced)"); out={}
    for l in L[s+1:]:
        if l.startswith("## "): break
        if l.startswith("| ") and "---" not in l:
            c=[x.strip() for x in l.split("|")]
            v=ft(c[2].lstrip("~")) if len(c)>2 else None
            if v: out[c[1]]=v
    return out
def coupler(nm,lc):
    k=PASSENGER if nm.startswith(PASS) else FREIGHT
    return 1.25*k*lc,k*lc,('passenger' if k==PASSENGER else 'freight')
def rows():
    L=open(F,encoding="utf-8").read().split("\n"); out=[]
    start=L.index(next(l for l in L if l.startswith("| Car | Level |")))
    for l in L[start+2:]:
        if not l.startswith("| "): break
        c=[x.strip() for x in l.split("|")]
        tot,rig=ft(c[9]),ft(c[10])
        if rig is None: continue
        out.append((c[1],tot,rig,abs(tot-rig)<1e-6))
    return out
if __name__=='__main__':
    LC=lengths()
    print("| Car | Over couplers | Coupler type | Wheelbase limit (adv. / pract.) | Coupler limit (adv. / pract.) |\n|---|---|---|---|---|")
    for nm,tot,rig,four in rows():
        p=3.8*rig; a=1.25*p; lc=LC.get(nm) or next((v for k,v in LC.items() if k.startswith(nm+' (')),None)
        if lc is None: print(f"| {nm} | – | – | {hu(a)} / {hu(p)} ft | – (length to find) |"); continue
        ca,cp,ty=coupler(nm,lc)
        i=round(lc*12); print(f"| {nm} | {i//12}' {i%12}\" | {ty} | {hu(a)} / {hu(p)} ft | **{hu(ca)} / {hu(cp)} ft** |")
