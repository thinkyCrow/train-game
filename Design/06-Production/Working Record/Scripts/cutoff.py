import sys,os,math
sys.path.insert(0,os.environ['HOME']+"/mnt/Railroad Game/06-Production/Working Record/Scripts"); sys.dont_write_bytecode=True
from bench import speed_factor, piston_speed
from b2 import evap, bench
from new import E
from airdrag import resist, engine_areas, area_key
ENG={n:e for L,n,t,o,e in E}; A=engine_areas()
f=lambda c: c*(1+math.log(1/c))
CF=0.80
def force(e,v,lever,reg=1.0):
    c=max(lever,0.01)*CF; ps=piston_speed(v,e['stroke'],e['D'],e.get('ratio',1.0))
    return e['TE']*reg*min(f(c)/f(CF),speed_factor(ps)), c
def steam(e,v,F,c):  # lb/h
    ihp=F*v/375; return 27*ihp*(c/f(c))/(0.25/f(0.25))
for n,grade in (('C-19',1),('C-19',0),('K-36',1)):
    e=ENG[n]; y=0.7*bench(e,k=1.0)[0][1]; boil=evap(e['boiler']); a=A[area_key(n)]
    print(f"\n{n}  yardstick {y:.0f} t, {grade}% grade, boiler {boil:,.0f} lb/h, rated TE {e['TE']:,}")
    for v in (5,15,25,35):
        need=resist(e,v,y,grade,a)
        row=[]
        for lever in (0.25,0.5,0.75,1.0):
            F,c=force(e,v,lever); st=steam(e,v,F,c)
            row.append(f"{int(lever*100)}%: {F:6,.0f} lb {100*st/boil:4.0f}%")
        print(f"  {v:2} mph needs {need:6,.0f} lb | "+" | ".join(row))
print("\nexpansion: ", {int(c*100):round(f(c)/f(CF),2) for c in (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8)})

print("\n=== HOLDING SPEED: regulator eased to give just the force needed; steam per hp floored at Cole's 27 lb ===")
def wr(c): return 27*max(1.0,(c/f(c))/(0.25/f(0.25)))
for n,grade in (('C-19',1),('C-19',0),('K-36',1)):
    e=ENG[n]; y=0.7*bench(e,k=1.0)[0][1]; boil=evap(e['boiler']); a=A[area_key(n)]
    print(f"\n{n} {y:.0f} t on {grade}%  (boiler {boil:,.0f} lb/h)")
    for v in (10,20,25,30,40):
        need=resist(e,v,y,grade,a); out=[]
        for lever in (0.25,0.5,0.75,1.0):
            Fmax,c=force(e,v,lever)
            if Fmax<need: out.append(f"{int(lever*100)}%: too weak"); continue
            st=need*v/375*wr(c); out.append(f"{int(lever*100)}%: reg {100*need/Fmax:3.0f}% steam {100*st/boil:4.0f}%")
        print(f"  {v:2} mph needs {need:5,.0f} lb | "+" | ".join(out))
