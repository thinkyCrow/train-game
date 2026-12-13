"""Curve limits (Mechanics D1), as decided 2026-12-05.
Standard sideways play 1.2 in; 30 lb rail (railhead 1-11/16 in); blind tires 5.5 in.
Advised = 1.25 x practicable for rod engines (rules a, c, d); geared engines (rule e) use 1.5 (decided 2026-12-05).
Builder figures: Porter 0-4-2T printed both (kept as printed); Lima printed advised only
(practicable = advised / 1.5). Geared engines without a printed figure: advised = 2.6 x total wheelbase.
Rounded to the nearest foot."""
import numpy as np, math
PLAY=1.2; RAIL=1.6875; T_BLIND=5.5; RATIO=1.25; RATIO_GEARED=1.5
H_BLIND=(T_BLIND-RAIL)/2
# name, coupled axles, rigid wheelbase ft, blind axle indices, lateral-motion lead axle
ROD=[("Porter 0-4-0ST",2,4.5,(),0),("Bell's Gap No. 1",3,8.5,(),0),("Eureka",2,7.5,(),0),("Bully Boy (power bogie)",3,6.5,(),0),
("San Juan (power bogie)",3,6.583,(1,),0),("Glenbrook",3,12.75,(1,),0),("Mountaineer (bogie)",2,4.667,(),0),("DSP&P No. 51",4,11.5,(1,2),0),
("Candelaria/Belleville",2,7.5,(),0),("Watauga",3,11.0,(1,),0),("C-19",4,11.667,(1,2),0),("Brooks U&N 2-6-0",3,11.5,(1,),0),
("C-16",4,11.5,(1,2),0),("Unaka",4,11.5,(1,2),0),("T-12",3,10.5,(1,),0),("Cooke 2-6-0",3,11.667,(1,),0),("BRB&L No. 5 (bogie)",2,6.5,(),0),
("SV 10-26-E",4,11.667,(1,2),0),("General Vallejo",2,7.0,(),0),("Maine Forney",2,5.0,(),0),("H.K. Porter 0-4-2T",None,None,None,None),
("C-18",4,11.5,(1,2),0),("Brooks B-4F",4,11.667,(1,2),0),
("RGS 20",3,10.667,(1,),0),("K-27",4,11.417,(1,2),0),("White Pass No. 69",4,11.833,(1,2),0),("EBT No. 12",4,10.667,(1,2),0),("B&SR No. 7",2,5.5,(),0),
("SV No. 18",4,11.5,(1,2),0),("Tweetsie No. 12",3,11.0,(1,),0),("SV No. 19",4,11.75,(),1),("K-28",4,12.25,(),1),("K-36",4,12.25,(),1),("K-37",4,12.25,(),1),
("Uintah (each unit)",3,8.5,(1,),0)]
# geared: name, Lima printed advised ft or None, total wheelbase ft
GEARED=[("Shay A 10-ton",30,None),("Shay A 13-ton",50,None),("Shay A 18-ton",50,None),("Shay B 36-ton",75,None),("Shay B 42-ton",75,None),
("Shay B 50-ton",75,None),("Lima Shay 70-3",100,None),
("Climax A 15-ton",None,19+3.5/12),("Climax A 18-ton",None,19+6.75/12),("Climax A 22-ton",None,20+0.75/12),
("Climax B 35-ton",None,23.75),("Climax B 40-ton",None,24+7/12),("Climax B 45-ton",None,27+4/12),("Climax C 50-ton three-truck",None,42.0),
("Dunkirk / Gilbert 15-ton",None,18.0),("Dunkirk / Gilbert 20-ton",None,19+10/12),("Dunkirk / Gilbert 25-ton",None,21.5),
("Heisler 36-ton",None,24+10/12),("Heisler 42-ton",None,26+2/12),("Heisler 50-ton",None,27.5)]
def feasible(xs,h,R):
    sag=xs**2/(2*R); lo=sag-h; hi=sag+h
    for b in np.linspace(-2.0,2.0,8001)*xs[-1]/R:
        if (lo-b*xs).max()<=(hi-b*xs).min()+1e-9: return True
    return False
def geo_min_R(n,L_in,blind,lmd):
    xs=np.linspace(0,L_in,n); h=np.full(n,PLAY/2)
    for i in blind: h[i]=H_BLIND
    if lmd: h[0]=max(h[0],0.5)          # lateral-motion lead axle: larger of 1 in total and the standard play
    lo,hi=1.0,1e6
    for _ in range(60):
        m=math.sqrt(lo*hi)
        if feasible(xs,h,m): hi=m
        else: lo=m
    return hi/12
def rod(n,L,blind,lmd):
    if n is None: return 70,50,'b (Porter printed)'
    if n==2: p=3.8*L; return RATIO*p,p,'a (two coupled axles)'
    geo=geo_min_R(n,L*12,blind,lmd)
    if blind:
        fl=[i for i in range(n) if i not in blind]; span=(fl[-1]-fl[0])/(n-1)*L
        p=max(3.8*span,geo); return RATIO*p,p,'d (blind drivers)'
    return RATIO*geo,geo,'c (all flanged, 3+ coupled)'
def geared(adv,wb):
    if adv: return adv,adv/RATIO_GEARED,'e (Lima printed advised)'
    a=2.6*wb; return a,a/RATIO_GEARED,'e (2.6 × total wheelbase)'
r5=lambda x:int(math.floor(round(x,6)+0.5))   # exact halves round up (decided 2026-12-09)
def deg(r): return f"{5729.6/r:.0f}°"
if __name__=='__main__':
    print("| Engine | Rule | Advised | Practicable |\n|---|---|---|---|")
    rows=[(nm,)+rod(n,L,b,l) for nm,n,L,b,l in ROD]+[(nm,)+geared(a,w) for nm,a,w in GEARED]
    for nm,a,p,r in rows:
        A,P=r5(a),r5(p); print(f"| {nm} | {r} | {A} ft ({deg(A)}) | {P} ft ({deg(P)}) |")
