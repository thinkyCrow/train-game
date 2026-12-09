"""Endurance of onboard engines (rod tank engines, two-truck geared) and three-truck geared engines,
on the as-built engines (55 since 2026-12-05) (Engines and tenders chat, 2026-12-05). Pace model (Mechanics A2b): typical pace =
25% of Cole's maximum evaporation for coal, 20% for wood; fuel = steam / 6.75 (coal) or / 3 (wood).
Carried shares (Mechanics, 'Fuel carried'): onboard 31% coal / 46% wood for fuel and water alike;
three-truck geared use the tender shares: fuel 35% coal / 40% wood, water 45% coal / 36% wood.
Capacities from Engine Data ('Onboard water and fuel'); a cord of wood = 1.36 t. Hours at typical pace."""
import sys, os, statistics
sys.dont_write_bytecode=True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from new import E
from b2 import evap
CORD=1360; GAL=3.785
# name in E: (gal, coal t, wood cords)  -- from Engine Data
CAP={"Porter starter (1874)":(200,0.27,0.16),"Bully Boy":(700,1.13,0.5),"San Juan":(750,1.2,None),
"Mountaineer":(960,0.91,None),"Dunkirk 15-ton":(450,0.54,0.25),"Dunkirk 20-ton":(650,0.77,0.35),"Dunkirk 25-ton":(850,1.00,0.45),
"Shay A 10-ton":(300,0.45,0.25),"Shay A 18-ton":(730,0.91,0.75),"Shay A 13-ton":(400,0.68,1/3),"BRB&L No. 5":(900,1.36,None),
"Gilbert 15-ton":(400,0.45,0.2),"Gilbert 20-ton":(600,0.73,0.3),"Gilbert 25-ton":(800,0.91,0.4),"Maine Forney":(600,0.68,None),
"Heisler 36-ton":(1200,2.17,1.3),"Heisler 42-ton":(1400,2.53,1.5),"Heisler 50-ton":(1650,3.01,1.8),"Porter 0-4-2T (1908)":(200,0.18,0.2),
"Shay B 36-ton":(1200,1.59,1.5),"Shay B 42-ton":(1560,1.81,1.5),"Shay B 50-ton":(1750,2.95,2.0),"B&SR No. 7":(1000,1.36,None),
"Climax A 15-ton":(450,0.91,0.75),"Climax A 18-ton":(750,0.91,0.75),"Climax A 22-ton":(750,0.91,0.75),
"Climax B 35-ton":(1000,1.54,1.5),"Climax B 40-ton":(1200,1.68,1.5),"Climax B 45-ton":(1400,1.81,2.0),
"Uintah Nos. 50/51":(2800,2.0,None),"Climax three-truck 50-ton":(2000,3.2,None),"West Side Lumber Shay 70-3":(3000,4.54,2.5)}
THREE={"Climax three-truck 50-ton","West Side Lumber Shay 70-3"}
# Roster change 2026-12-05 (Scripts/dunkirk_gilbert.py): 59 -> 55 engines
REMOVED={"Dunkirk 15-ton","Dunkirk 20-ton","Dunkirk 25-ton","Gilbert 15-ton","Gilbert 20-ton","Gilbert 25-ton","Climax A 15-ton"}
from dunkirk_gilbert import NEW
E=[x for x in E if x[1] not in REMOVED]+[(v['L'],n,'geared',None,dict(v)) for n,v in NEW.items()]
CAP.update({n:(v['gal'],v['coal'],v['cord']) for n,v in NEW.items()})
def run():
    out=[]
    for L,n,typ,b,e in E:
        if n not in CAP: continue
        gal,coal,cord=CAP[n]; f=e['fuel']
        ev=evap(e['boiler'])*0.4536            # kg steam per hour at Cole's maximum
        pace=0.25 if f=='C' else 0.20
        steam=ev*pace; fuelrate=steam/(6.75 if f=='C' else 3.0)
        if n in THREE: fs,ws=(0.35,0.45) if f=='C' else (0.40,0.36)
        else: fs=ws=0.31 if f=='C' else 0.46
        fuel_kg=(coal*1000 if f=='C' else (cord or 0)*CORD)
        wh=gal*GAL*ws/steam; fh=fuel_kg*fs/fuelrate
        out.append((L,n,typ,f,'three-truck' if n in THREE else 'onboard',wh,fh))
    return out
if __name__=='__main__':
    R=run()
    for L,n,typ,f,k,wh,fh in R:
        print(f"L{L:<2} {n:28} {typ:6} {f} {k:11} water {wh:4.2f} h  fuel {fh:4.2f} h  -> {'water' if wh<fh else 'fuel'} first, {min(wh,fh):.2f} h")
    for k in ('onboard','three-truck'):
        for f in 'CW':
            s=[r for r in R if r[4]==k and r[3]==f]
            if s: print(k,f,len(s),'water %.2f-%.2f (med %.2f)'%(min(r[5] for r in s),max(r[5] for r in s),statistics.median(r[5] for r in s)),
                         'fuel %.2f-%.2f (med %.2f)'%(min(r[6] for r in s),max(r[6] for r in s),statistics.median(r[6] for r in s)))
