"""Whole-train test on curves (2026-12-05). Coupler forces from curve_train_sim (the slack model as decided),
then the decided wheel-climb check per truck: sideways / downward > 0.8 derails (Mechanics).
Sideways at each car end = coupler force x angle between coupler and car axis, taken as half the angle between
adjacent cars: (Lc_a + Lc_b) / (4 R) (couplers in line with their cars). Push (buff) acts outward, pull inward.
Truck reactions by moment balance (coupling line a ft beyond the truck centre, trucks c ft apart), plus the
unbalanced curve force W/2 * v^2/(g R) (no superelevation). Car: 30 ft over couplers (the sim's car), trucks 16.8 ft
apart, a = 6.6 ft. Peaks at the two ends of a car are combined even if they did not coincide (conservative)."""
import numpy as np, curve_train_sim as ts
G=32.174; MPH=1.46667; LC=30.0; C=16.8; A=(LC-C)/2
def lv(F_front,F_rear,R,W,v,lc_f=LC,lc_r=LC):
    # outward-positive sideways at the front and rear coupling (F positive = push)
    P1=F_front*(LC+lc_f)/(4*R); P2=F_rear*(LC+lc_r)/(4*R)
    cent=W/2*(v*MPH)**2/(G*R)
    fr=P1*(C+A)/C-P2*A/C+cent; rr=P2*(C+A)/C-P1*A/C+cent
    return max(abs(fr),abs(rr))/(W/2)
def worst(T,r,R,empty_wt=None):
    """worst truck L/V over the cars; empty_wt: test one empty car placed anywhere in a loaded train"""
    N=len(T['m']); out=0; where=None
    for i in range(1,N):                      # car i: front coupling i-1, rear coupling i (if any)
        W=empty_wt or T['m'][i]
        for kind in ('push','pull'):
            Fa=r[KEYS[0]] if kind=='push' else -r[KEYS[1]]
            Va=r[KEYS[0][0]+('sv' if KEYS[0]=='Bs' else 'v')] if kind=='push' else r[KEYS[1][0]+('sv' if KEYS[1]=='Ts' else 'v')]
            ff=Fa[i-1]; fr=Fa[i] if i<N-1 else 0.0; v=max(Va[i-1],Va[i] if i<N-1 else 0)
            x=lv(ff,fr,R,W,v)
            if x>out: out=x; where=(i,kind)
    return out,where
KEYS=('Bs','Ts')   # forces held for at least 50 ms (AAR Chapter XI allows the L/V limit to be exceeded for under 50 ms)
TR=[("Bell's Gap No. 1",115000),('C-19',115000),('K-36',275000)]
RADII=(84,100,150,191)
def case(lbl,T,r,tare):
    s=[]
    for R in RADII:
        a,_=worst(T,r,R); b,_=worst(T,r,R,empty_wt=tare) if T['loaded'] else (None,None)
        s.append(f"{R:3d} ft {a:4.2f}"+(f" (one empty {b:4.2f})" if b is not None else ""))
    print(f"  {lbl:34s} push {r['Bs'].max()/1000:5.0f}k (peak {r['Bc'].max()/1000:4.0f}k) pull {r['Ts'].max()/1000:4.0f}k | L/V: "+" | ".join(s))
if __name__=='__main__':
    print("wheel climb limit 0.8 per truck; radii: 84 ft = a 30 ft car's coupler limit (practicable)")
    for name,strg in TR:
        for loaded in (True,False):
            T=ts.train(name,loaded); tare=T['m'][1]*(1 if not loaded else 0.38)
            print(f"\n== {name}, {T['n']} {'loaded' if loaded else 'empty'} cars")
            case('service stop from 15 mph',T,ts.run(T,120,start='stretched',v0=15,brake=(0,'service'),strength=strg,dt=6e-4),tare)
            case('emergency from 25 mph (320 ft/s)',T,ts.run(T,120,start='stretched',v0=25,brake=(0,'emergency'),c_prop=320,strength=strg,dt=6e-4),tare)
            case('snap start, bunched',T,ts.run(T,25,start='bunched',reg=lambda t:1.0,strength=strg,dt=6e-4),tare)
            T2=dict(T); T2['shove']=True
            case('shove, gentle (60% over 6 s)',T2,ts.run(T2,25,start='bunched',reg=lambda t:min(0.6,t/6*0.6),strength=strg,dt=6e-4),tare)
            case('shove, full regulator at once',T2,ts.run(T2,25,start='stretched',reg=lambda t:1.0,strength=strg,dt=6e-4),tare)
            for spd in (3,6):
                case(f'engine backs into cut at {spd} mph',T,ts.run(T,6,hit=(spd,1),strength=strg,dt=6e-4),tare)
