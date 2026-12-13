"""Step-rate test for the train solver (Technical design, T5 part 2, 2026-12-10).
Runs coupling hits at several substep rates and prints the peak coupler force, the share of
kinetic energy left, and whether the draft gear bottomed out. It reads no note and writes nothing.
Coupler values are the decided ones, as in train_slack_sim.py (full-size MCB slack, 1909 spring
draft gear with long travel, the 1923 impact-test stiffness past solid, friction-gear damping 0.19).
Integration is the same as train_slack_sim.py (speed first, then position).
Usage: python3 step_rate_test.py"""
import numpy as np
G=32.174; MPH=1.46667
SLACK=4.5/12; END_CAP=25000.0; END_TRAVEL=2.0/12; K_SOLID=5.4e6*12
def run(masses_lb, nmov, hit_mph, hz, slider=13.0, zeta=0.19, dur=3.0):
    """The first nmov vehicles run into the rest, standing, at hit_mph."""
    m=np.array(masses_lb,float)/G; N=len(m); dt=1.0/hz
    kg=(END_CAP*4.0/END_TRAVEL)/2; trav=2*END_TRAVEL*(slider/4.0)**0.5; Fsolid=kg*trav
    L0=30.0; u0=-SLACK/2
    x=-np.arange(N)*L0; x=x+np.concatenate([[0],np.cumsum(np.full(N-1,-u0))])
    v=np.zeros(N); v[:nmov]=-hit_mph*MPH
    x[:nmov]+=SLACK
    c=2*zeta*np.sqrt(kg*np.minimum(m[:-1],m[1:])/2)
    E0=0.5*(m*v*v).sum(); Fmax=0; amax=0; t=0
    while t<dur:
        u=(x[:-1]-x[1:])-L0; du=v[:-1]-v[1:]
        a=np.abs(u)-SLACK/2; ins=a>0
        Fs=np.where(a<=0,0.0,np.where(a<=trav,kg*a,Fsolid+K_SOLID*(a-trav)))*np.sign(u)
        Fc=Fs+np.where(ins,c*du,0.0)
        Fmax=max(Fmax,np.abs(Fs).max()); amax=max(amax,a.max())
        F=np.zeros(N); F[:-1]-=Fc; F[1:]+=Fc
        v=v+F/m*dt; x=x+v*dt; t+=dt
        if not np.isfinite(v).all() or np.abs(v).max()>1e4: return None
    return Fmax, 0.5*(m*v*v).sum()/E0, amax>trav
if __name__=='__main__':
    empty=4000; loaded=14000          # Flat 5, lb: empty; with a 5-ton load
    eng=33000+17200                   # Bell's Gap No. 1 and its loaded tender, lb
    big=31500; bigempty=12000         # a 14.3 t loaded car and its tare (train_slack_sim.py's car)
    cases=[
     ("13x: engine and tender into 4 empty Flat 5 at 4 mph",[eng]+[empty]*4,1,4,13.0),
     ("13x: engine and tender into 4 empty Flat 5 at 10 mph",[eng]+[empty]*4,1,10,13.0),
     ("13x: engine and tender into 4 loaded Flat 5 at 10 mph",[eng]+[loaded]*4,1,10,13.0),
     ("13x: engine and tender into 4 empty Flat 5 at 20 mph",[eng]+[empty]*4,1,20,13.0),
     ("1x: engine and tender into 4 empty Flat 5 at 6 mph",[eng]+[empty]*4,1,6,1.0),
     ("1x: 2 empty Flat 5 into 2 empty Flat 5 at 12 mph",[empty]*4,2,12,1.0),
     ("13x: 5 loaded 14 t cars into 5 at 16 mph",[big]*10,5,16,13.0),
     ("13x: 2 empty 5.4 t cars into 20 loaded at 25 mph",[bigempty]*2+[big]*20,2,25,13.0),
    ]
    for label,masses,nmov,mph,sl in cases:
        print(label)
        for hz in [60,120,240,480,960,2400,4800,19200]:
            r=run(masses,nmov,mph,hz,slider=sl)
            print("  %6d Hz: "%hz + ("UNSTABLE" if r is None else "peak %9.0f lb, energy left %.3f, gear solid %s"%r))
