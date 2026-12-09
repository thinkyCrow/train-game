import math, importlib.util, sys
from bench import speed_factor, piston_speed, davis, R_CAR_OLD, ST, T_PER_ST
T={1.75:[(8,12.20),(9,11.65),(10,11.15),(11,10.70),(12,10.25),(13,9.85),(14,9.50),(15,9.15),(16,8.85),(18,8.30),(20,7.80)],
   2.0:[(8,13.00),(9,12.45),(10,11.95),(11,11.50),(12,11.05),(13,10.65),(14,10.25),(15,9.90),(16,9.55),(18,9.00),(20,8.50)]}
def rate(d,L):
    t=T[d]
    if L<=8: return t[0][1]
    for (a,ra),(b,rb) in zip(t,t[1:]):
        if a<=L<=b: return ra+(rb-ra)*(L-a)/(b-a)
    return t[-1][1]
K={'C':0.5,'W':0.4192}          # share of Cole's maximum evaporation behind the vault's 2026-11-29 table (reverse-checked)
def evap(b): fb,tu,d,L=b; return fb*55+tu*rate(d,L)
def bench(e,r_car=R_CAR_OLD,mph=5.0,k=None):
    W,Wd,TE=e['W'],e['Wd'],e['TE']; tend=e.get('tender',0); Wst=(W+tend)/ST
    ps=piston_speed(mph,e['stroke'],e['D'],e.get('ratio',1.0))
    kk=(K['W'] if e['fuel']=='W' else K['C']) if k is None else k
    boiler=375*(kk*evap(e['boiler'])/27)/mph
    cands={'cylinders':TE*speed_factor(ps),'adhesion':0.25*Wd,'boiler':boiler}
    lim=min(cands,key=cands.get); pull=cands[lim]
    fixed=25*Wd/ST+davis((W-Wd)/ST,e.get('idle',0),mph)+davis(tend/ST,4 if tend else 0,mph)
    out=[round(max(0,(pull-fixed-20*g*Wst)/(20*g+r_car))*T_PER_ST) for g in (1,2,4,6)]
    start=round((min(TE,0.25*Wd)-20*Wst)/20*T_PER_ST)
    return out+[start],lim,pull
ft=lambda f,i=0: f+i/12
if __name__=='__main__':
    old=[
    ('Shay B 36',dict(W=72000,Wd=72000,TE=16223,stroke=10,D=29,ratio=2.05,fuel='W',boiler=(66,624,1.75,ft(9,6))),(342,189,89,51,703)),
    ('Shay B 42',dict(W=84000,Wd=84000,TE=20072,stroke=12,D=29.5,ratio=2.15,fuel='W',boiler=(75,740,1.75,ft(10,1))),(392,216,102,58,872)),
    ('Shay B 48',dict(W=96000,Wd=96000,TE=23014,stroke=12,D=32,ratio=2.21,fuel='W',boiler=(82,838,1.75,ft(10,7))),(431,237,111,63,1000)),
    ('Pacific Coast Shay',dict(W=154400,Wd=154400,TE=33210,stroke=15,D=34,ratio=2.05,fuel='W',boiler=(114,1346,2.0,13.0)),(644,352,162,90,1436)),
    ('Shay C GC&E',dict(W=140000,Wd=140000,TE=31365,stroke=15,D=36,ratio=2.05,fuel='C',boiler=(107,1233,2.0,12.5)),(739,411,198,117,1359)),
    ('Heisler 2T 36',dict(W=72000,Wd=72000,TE=15311,stroke=12,D=33,ratio=2.15,fuel='W',boiler=(66,614,1.75,ft(9,5))),(338,187,88,51,662)),
    ('Heisler 3T 55',dict(W=110000,Wd=110000,TE=25073,stroke=14,D=36,ratio=2.15,fuel='C',boiler=(89,936,1.75,11.0)),(571,317,152,89,1087)),
    ('Climax A 15',dict(W=30000,Wd=30000,TE=8746,stroke=8,D=24,ratio=4.5,fuel='W',boiler=(35,260,1.75,ft(7,8))),(165,92,45,26,326)),
    ('Climax A 20',dict(W=40000,Wd=40000,TE=14123,stroke=10,D=26,ratio=4.5,fuel='W',boiler=(43,347,1.75,ft(8,1))),(212,118,57,34,434)),
    ('Climax B 35',dict(W=70000,Wd=70000,TE=13581,stroke=12,D=28,ratio=2.33,fuel='W',boiler=(65,600,1.75,ft(9,4))),(333,184,87,50,584)),
    ('Climax C 70',dict(W=140000,Wd=140000,TE=31839,stroke=16,D=36,ratio=2.15,fuel='C',boiler=(107,1233,2.0,12.5)),(739,411,198,117,1381)),
    ('Dunkirk 15',dict(W=30000,Wd=30000,TE=9520,stroke=10,D=26,ratio=3.25,fuel='C',boiler=(34,256,1.75,ft(7,8))),(196,110,55,33,326)),
    ('Dunkirk 25',dict(W=50000,Wd=50000,TE=15300,stroke=12,D=30,ratio=3.0,fuel='C',boiler=(50,420,1.75,ft(8,6))),(302,169,83,50,545)),
    ('Shay A 20',dict(W=40000,Wd=40000,TE=9949,stroke=12,D=29.5,ratio=2.81,fuel='C',boiler=(45,370,1.75,ft(8,3))),(264,148,74,45,433)),
    ('Uintah',dict(W=246000,Wd=194000,TE=42075,stroke=22,D=42,idle=2,fuel='C',boiler=(125,1975,2.0,18.0)),(916,496,223,119,1797)),
    ('White Pass 69',dict(W=134360,Wd=124000,TE=31416,stroke=22,D=42,idle=1,tender=81365,fuel='C',boiler=(100,1576,2.0,ft(13,5))),(835,454,206,112,1308)),
    ('EBT 12',dict(W=112000,Wd=88000,TE=22108,stroke=24,D=48,idle=2,tender=28000+26688+14110,fuel='C',boiler=(110,1576,2.0,ft(15,4))),(590,316,137,69,916)),
    ('SV 18',dict(W=110400,Wd=95000,TE=23161,stroke=22,D=42,idle=2,tender=30500+33360+17199,fuel='W',boiler=(115,1365,2.0,ft(13,1))),(621,332,144,73,965)),
    ('B&SR 7',dict(W=66500,Wd=38000,TE=10072,stroke=16,D=35,idle=3,fuel='C',boiler=(56,515,1.75,ft(8,8))),(258,140,64,35,401)),
    ('Maine Forney',dict(W=40000,Wd=24000,TE=5566,stroke=14,D=33,idle=2,fuel='C',boiler=(38,277,1.75,ft(7,4))),(150,81,37,20,234)),
    ('Candelaria',dict(W=40000,Wd=26000,TE=7082,stroke=18,D=42,idle=2,tender=14500+13344+6615,fuel='W',boiler=(54,471,1.75,ft(8,9))),(163,83,30,10,261)),
    ('T-12',dict(W=56550,Wd=44500,TE=11847,stroke=20,D=45,idle=2,tender=22000+20850+9921,fuel='C',boiler=(76,785,1.75,ft(10,10))),(290,151,61,26,455)),
    ]
    for n,e,v in old:
        r,lim,pull=bench(e); print(f"{n:20}",r,'|',list(v),lim)
