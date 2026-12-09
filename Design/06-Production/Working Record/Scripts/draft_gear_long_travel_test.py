"""Long-travel draft gear test (2026-12-06, Operation and physics). Stiffness fixed at the old 4x feel; the slider
sets travel (2 in x sqrt(setting/4) per car end). Gear-solid closing speeds, peak force by closing speed, and
whole-train stops/starts at 1x / 4x / 13x, friction damping 0.19 (train_slack_sim defaults)."""
import sys,os
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S); sys.dont_write_bytecode=True
import numpy as np, train_slack_sim as ts
SL=(1,4,13)
car_l=14.3/0.907185*2000; car_e=0.38*car_l; base=ts.train('C-19',True)
def T(m):
    n=len(m); return dict(e=base['e'],n=n-1,m=np.array(m,float),shoe=np.ones(n),axles=np.full(n,4.0),carlen=30.0,name='x',loaded=True)
def solid(Tt,sl):
    lo,hi=0.2,40
    for _ in range(16):
        mid=(lo+hi)/2; r=ts.run(Tt,3,slider=sl,hit=(mid,1),dt=2e-4)
        lo,hi=(lo,mid) if r['Fmax']>r['Fsolid']*1.0001 else (mid,hi)
    return lo
if __name__=='__main__':
    print("Gear-solid closing speed, mph")
    for k,m in {'2 loaded cars':[car_l]*2,'2 empty cars':[car_e]*2,'empty car into 20 loaded':[car_e]+[car_l]*20,'C-19 into 10 loaded':[base['m'][0]]+[car_l]*10}.items():
        print(f"  {k:26s}"+"".join(f"  {s:>2}x {solid(T(m),s):5.1f}" for s in SL),flush=True)
    print("Peak force, two loaded cars, 1000 lb")
    for v in (2,4,6,8,10,12,15,40):
        print(f"  {v:3d} mph"+"".join(f"  {s:>2}x {ts.run(T([car_l]*2),3,slider=s,hit=(v,1),dt=1e-4)['Fmax']/1000:6.0f}" for s in SL),flush=True)
