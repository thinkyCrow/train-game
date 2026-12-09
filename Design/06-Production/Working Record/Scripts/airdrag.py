"""Air drag (Davis 1926), decided 2026-12-03. Level and grade speeds with the yardstick train.
Per vehicle: R = 1.3 + 29/w + b*V + C*A*V^2/(w*n) lb per short ton, so the air term in lb = C * A * V^2.
b: engines, tenders, passenger cars 0.03; freight cars 0.045.
C: leading vehicle 0.0024; trailing freight cars, tenders and trailing engines 0.0005; trailing passenger cars 0.00034.
A = height x width (sq ft); flats and log cars add the 1.2 m load height when loaded.
Engines: driven axles carry Cole's 25 lb per ton machine friction (track resistance included); undriven axles Davis.
Cars here: a 14.3 t average loaded car of 65 sq ft (the yardstick train has no car list); tenders 70 sq ft.
Run from this folder: python3 airdrag.py
"""
import re, os, sys
sys.dont_write_bytecode=True
from bench import speed_factor, piston_speed, ST, T_PER_ST
from b2 import evap, bench
from new import E
HERE=os.path.dirname(os.path.abspath(__file__))
def davis(st,axles,v,b):
    return 0.0 if st<=0 or axles<=0 else (1.3+29.0/(st/axles)+b*v)*st
def engine_areas():
    t=open(os.path.join(HERE,'..','..','..','03-Content','Engine Data.md'),encoding='utf8').read().splitlines()
    i=next(k for k,l in enumerate(t) if l.startswith('| Engine | Length (engine) | Height'))
    def ft(s):
        s=s.replace('~','').strip(); m=re.match(r"(\d+)'\s*(\d+)?(½|¼|¾)?",s)
        fr={'½':.5,'¼':.25,'¾':.75}.get(m.group(3),0)
        return int(m.group(1))+(int(m.group(2) or 0)+fr)/12
    out={}
    for l in t[i+2:]:
        if not l.startswith('|'): break
        c=[x.strip() for x in l.strip('|').split('|')]; out[c[0].replace('*','')]=ft(c[2])*ft(c[3])
    return out
ALIAS={'Porter starter (1874)':'Porter 0-4-0ST, 6-ton','San Juan':'DSP&P No. 4 San Juan','Mountaineer':'D&RG Mountaineer','DSP&P No. 51':'DSP&P 51 (Baldwin 2-8-0)','Candelaria':'C&C Candelaria','Belleville':'C&C Belleville','C-19':'D&RG C-19','C-16':'D&RG C-16','C-18':'D&RG C-18','T-12':'D&RG T-12','Brooks U&N':'Brooks U&N 2-6-0','Cooke 2-6-0':'DSP&P Cooke 2-6-0','BRB&L No. 5':'BRB&L No. 5 Mason Bogie','SV 10-26-E':'SV Baldwin 10-26-E','Maine Forney':'Maine Forney 0-4-4T','Climax three-truck 50-ton':'Climax C, 50-ton three-truck','Brooks B-4F':'Brooks B-4F (RGS 74)','K-27 (compound, as built)':'D&RG K-27','Porter 0-4-2T (1908)':'Porter 0-4-2T','K-28':'D&RGW K-28','K-36':'D&RGW K-36','K-37':'D&RGW K-37','West Side Lumber Shay 70-3':'Lima Shay 70-3 (West Side Lumber)'}
def area_key(n):
    if n in ALIAS: return ALIAS[n]
    k=re.sub(r' (\d+-ton)$',r', \1',n); return k.replace('Heisler,','Heisler 2-truck,')
def pull(e,v):
    ps=piston_speed(v,e['stroke'],e['D'],e.get('ratio',1.0))
    return min(e['TE']*speed_factor(ps),0.25*e['Wd'],375*(evap(e['boiler'])/27)/v)
def resist(e,v,train_t,g,A_eng,drag=True,car_t=14.3,A_car=65.0,A_tender=70.0,slider=1.0):
    W,Wd=e['W'],e['Wd']; tend=e.get('tender',0)
    r=25*Wd/ST+davis((W-Wd)/ST,e.get('idle',0),v,0.03)+davis(tend/ST,4 if tend else 0,v,0.03)
    cars=train_t/car_t
    r+=cars*davis(car_t/T_PER_ST,4,v,0.045)
    r+=20*g*((W+tend)/ST+train_t/T_PER_ST)
    if drag: r+=slider*(0.0024*A_eng+(0.0005*A_tender if tend else 0)+0.0005*A_car*cars)*v*v
    return r
def vmax(e,t,g,A,**k):
    lim=1600*e['D']/(56.02*e['stroke']*e.get('ratio',1.0)); v=0.5;best=0
    while v<=lim+1e-9:
        if pull(e,v)>=resist(e,v,t,g,A,**k): best=v
        v+=0.1
    return best
if __name__=='__main__':
    A=engine_areas(); rows=[]
    for L,n,typ,old,e in E:
        a=A[area_key(n)]; b=bench(e,k=1.0)[0]; y=0.7*b[1]; k=e['D']/(56.02*e['stroke']*e.get('ratio',1.0))
        r=(L,n,typ,a,1100*k,1600*k,vmax(e,0,0,a),vmax(e,y,0,a,drag=False),vmax(e,y,0,a),vmax(e,b[0],0,a),vmax(e,y,1,a),vmax(e,y,2,a))
        rows.append(r); print("L%-2d %-27s %-6s A%4.0f prac %4.1f integ %4.1f | light %4.1f | yard level %4.1f -> %4.1f | 1%%-train level %4.1f | yard 1%% %4.1f 2%% %4.1f"%r)
    for typ in ('rod','geared'):
        R=[r for r in rows if r[2]==typ]
        print(typ,'yardstick on the level with drag: %.0f-%.0f mph; below integrity: %d of %d; light below integrity: %d'%(min(r[8] for r in R),max(r[8] for r in R),sum(r[8]<r[5]-0.2 for r in R),len(R),sum(r[6]<r[5]-0.2 for r in R)))
