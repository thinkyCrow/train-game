import numpy as np, math
RAIL=1.6875; T_BLIND=5.5
H_BLIND=(T_BLIND-RAIL)/2          # in, each way: blind tread still covering the railhead
ADV_RATIO=1.5                      # advised = 1.5 x practicable for computed limits (geared rule's two-thirds)
# name, coupled axles, rigid wheelbase ft, blind axle indices, lateral-motion lead axle
ROD=[("Porter 0-4-0ST",2,4.5,(),0),("Bell's Gap No. 1",3,8.5,(),0),("Eureka",2,7.5,(),0),("Bully Boy (power bogie)",3,6.5,(),0),
("San Juan (power bogie)",3,6.583,(1,),0),("Glenbrook",3,12.75,(1,),0),("Mountaineer (bogie)",2,4.667,(),0),("DSP&P No. 51",4,11.5,(1,2),0),
("Candelaria/Belleville",2,7.5,(),0),("Watauga",3,11.0,(1,),0),("C-19",4,11.667,(1,2),0),("Brooks U&N 2-6-0",3,11.5,(1,),0),
("C-16",4,11.5,(1,2),0),("Unaka",4,11.5,(1,2),0),("T-12",3,10.5,(1,),0),("Cooke 2-6-0",3,11.667,(1,),0),("BRB&L No. 5 (bogie)",2,6.5,(),0),
("SV 10-26-E",4,11.667,(1,2),0),("General Vallejo",2,7.0,(),0),("Maine Forney",2,5.0,(),0),("C-18",4,11.5,(1,2),0),("Brooks B-4F",4,11.667,(1,2),0),
("RGS 20",3,10.667,(1,),0),("K-27",4,11.417,(1,2),0),("White Pass No. 69",4,11.833,(1,2),0),("EBT No. 12",4,10.667,(1,2),0),("B&SR No. 7",2,5.5,(),0),
("SV No. 18",4,11.5,(1,2),0),("Tweetsie No. 12",3,11.0,(1,),0),("SV No. 19",4,11.75,(1,2),0),("K-28",4,12.25,(),1),("K-36",4,12.25,(),1),("K-37",4,12.25,(),1),
("Uintah (each unit)",3,8.5,(1,),0)]
def feasible(xs,h,R):
    sag=xs**2/(2*R); lo=sag-h; hi=sag+h
    for b in np.linspace(-2.0,2.0,8001)*xs[-1]/R:
        if (lo-b*xs).max()<=(hi-b*xs).min()+1e-9: return True
    return False
def geo_min_R(n,L_in,blind,lmd,play):
    xs=np.linspace(0,L_in,n); h=np.full(n,play/2)
    for i in blind: h[i]=H_BLIND
    if lmd: h[0]=max(h[0],1.0/2) if play<1.0 else h[0]+0.1   # lead axle 1 in total
    lo,hi=1.0,1e6
    for _ in range(60):
        m=math.sqrt(lo*hi)
        if feasible(xs,h,m): hi=m
        else: lo=m
    return hi/12
def limits(n,L,blind,lmd,play):
    if n==2: return 7.25*L, 3.8*L, 'a'
    flanged=[i for i in range(n) if i not in blind]
    span=(flanged[-1]-flanged[0])/(n-1)*L
    geo=geo_min_R(n,L*12,blind,lmd,play)
    if blind:
        prac=max(3.8*span,geo); adv=max(7.25*span,ADV_RATIO*geo); return adv,prac,'d'
    return ADV_RATIO*geo, geo, 'c'
if __name__=='__main__':
    for play in (0.8,1.0,1.2):
        print(f"\n== standard play {play} in (lead axle with lateral device: 1 in or play+0.2)")
        for nm,n,L,bl,lmd in ROD:
            a,p,r=limits(n,L,bl,lmd,play)
            if nm in ('K-28','K-36',"Bell's Gap No. 1",'C-16','C-19','K-27','EBT No. 12','Uintah (each unit)','Glenbrook','T-12','Bully Boy (power bogie)') or play==1.2:
                print(f"  {nm:24s} rule {r}: advised {a:5.0f} ft ({5729.6/a:4.1f}°)  practicable {p:5.0f} ft ({5729.6/p:4.1f}°)")
