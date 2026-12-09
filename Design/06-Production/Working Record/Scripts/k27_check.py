import sys,os,math
S=os.environ['HOME']+"/mnt/Railroad Game/06-Production/Working Record/Scripts"; sys.path.insert(0,S); sys.dont_write_bytecode=True
from bench import speed_factor, piston_speed
from b2 import evap, bench
from new import E
from airdrag import resist, engine_areas, area_key
ENG={n:e for L,n,t,o,e in E}; A=engine_areas()
f=lambda c: c*(1+math.log(1/c)); CF=0.80
def cole(ps): return speed_factor(ps) if ps<=1000 else max(0.0,456.5/ps-0.0444)
def fac(e,v):
    kk=e['D']/(56.02*e['stroke']); g=1600*kk; v0=1.1*g; ps=piston_speed(v,e['stroke'],e['D'],1.0); s=cole(ps)
    return s if v<=g else s*max(0,1-math.sqrt(v/v0))/(1-math.sqrt(g/v0))
def wr(c): return 27*max(1.0,(c/f(c))/(0.25/f(0.25)))
comp=dict(ENG['K-27 (compound, as built)']); simp=dict(comp,W=136850,Wd=104255,TE=27022)
a=A[area_key('K-27 (compound, as built)')]
y=0.7*bench(comp,k=1.0)[0][1]
boil=evap(comp['boiler'])
print(f"yardstick train {y:.0f} t; boiler {boil:,.0f} lb/h; adhesion limit compound {0.25*comp['Wd']:,.0f} simple {0.25*simp['Wd']:,.0f}")
def run(e,econ,label):
    out=[]
    for grade in (0,1,2,3):
        best=0;lev=None
        v=1.0
        while v<70:
            need=resist(e,v,y,grade,a); ok=False
            for lever in [x/100 for x in range(10,101,5)]:
                c=lever*CF; Fmax=e['TE']*min(f(c)/f(CF),fac(e,v)); Fmax=min(Fmax,0.25*e['Wd'])
                if Fmax>=need and need*v/375*wr(c)*econ<=boil: ok=True; L=lever; break
            if ok: best=v; lev=L
            v+=0.5
        out.append(f"{grade}%: {best:4.1f} mph (lever {int(lev*100) if lev else '-'}%)")
    # light-engine top speed
    v=1;top=0
    while v<90:
        if min(e['TE']*fac(e,v),0.25*e['Wd'])>=resist(e,v,0,0,a) and resist(e,v,0,0,a)*v/375*27*econ<=boil: top=v
        v+=0.5
    print(f"{label:34s} sustained with train: "+" | ".join(out)+f" | light top {top:.1f}")
run(comp,0.87,'Compound, water x0.87 (vault)')
run(comp,1.00,'Compound, no economy factor')
run(simp,1.00,'Simple rebuild 1907-09 (for compare)')
# pull at speed
print("\nmax pull (full gear, regulator open), lb:")
for v in (5,10,15,20,25,30,36,45,52):
    print(f" {v:2} mph  compound {min(comp['TE']*fac(comp,v),0.25*comp['Wd']):7,.0f}  simple {min(simp['TE']*fac(simp,v),0.25*simp['Wd']):7,.0f}  | boiler-limited pull compound {375*boil/(27*0.87)/v:7,.0f}  simple {375*boil/27/v:7,.0f}")
print(f"\nmax sustained ihp at Cole's best rate: compound {boil/(27*0.87):,.0f} hp, simple {boil/27:,.0f} hp")
