import sys,os,math
S=os.environ['HOME']+"/mnt/Railroad Game/06-Production/Working Record/Scripts"; sys.path.insert(0,S); sys.dont_write_bytecode=True
import bench
from b2 import evap, bench as bm
from new import E
from airdrag import resist, engine_areas, area_key
from geared_speeds import SPD
A=engine_areas(); base=bench.speed_factor
ZERO_AT=1.1     # power gone at 1.1 x integrity for every engine (decided 2026-12-03)
def cole(ps): return base(ps) if ps<=1000 else max(0.0,456.5/ps-0.0444)
def vf(e,t,a,fac,g=0):
    v=0.3;best=0
    while v<=95:
        P=min(e['TE']*fac(v),0.25*e['Wd'],375*(evap(e['boiler'])/27)/v)
        if P>=resist(e,v,t,g,a): best=v
        v+=0.1
    return best
out=[]
for L,n,typ,o,e in E:
    k_=area_key(n); a=A[k_]; y=0.7*bm(e,k=1.0)[0][1]; R=e.get('ratio',1.0)
    if typ=='geared':
        key=next(x for x in SPD if k_.startswith(x) or k_.replace('(West Side Lumber)','').strip().startswith(x))
        p,g=map(float,SPD[key]); vs=p          # last sourced speed = Lima limit (practical)
    else:
        kk=e['D']/(56.02*e['stroke']); p,g=1100*kk,1600*kk; vs=g   # last sourced = end of Cole's table (integrity)
    v0=ZERO_AT*g
    def fac(v):
        ps=bench.piston_speed(v,e['stroke'],e['D'],R); f=cole(ps)
        if v<=vs: return f
        return f*max(0.0,1-math.sqrt(v/v0))/(1-math.sqrt(vs/v0))
    li=vf(e,0,a,fac); yd=vf(e,y,a,fac)
    out.append((typ,n,p,g,li,yd))
for typ in ('geared','rod'):
    R_=[r for r in out if r[0]==typ]
    for r in R_: print(f"{typ[0]} {r[1]:28s} prac {r[2]:4.1f} integ {r[3]:4.1f} | light {r[4]:4.1f} ({r[4]/r[3]*100:3.0f}% of integ) | yard {r[5]:4.1f} ({r[5]/r[3]*100:3.0f}%)")
    print(typ,'light %% of integ range: %.0f-%.0f; yard: %.0f-%.0f'%(min(r[4]/r[3] for r in R_)*100,max(r[4]/r[3] for r in R_)*100,min(r[5]/r[3] for r in R_)*100,max(r[5]/r[3] for r in R_)*100))
