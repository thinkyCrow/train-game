import sys,os,math
import numpy as np
S=os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else os.environ['HOME']+"/mnt/Railroad Game/06-Production/Working Record/Scripts"; sys.path.insert(0,S); sys.dont_write_bytecode=True
from b2 import bench as bm
from new import E
from bench import speed_factor, piston_speed
ENG={n:e for L,n,t,o,e in E}
G=32.174; MPH=1.46667
TEMPTY={"Bell's Gap No. 1":8050,'Eureka':12900,'C-19':20300,'K-27 (compound, as built)':30500,'K-36':39800}
mu=lambda mph:0.33/(1+0.0375*mph)
# --- decided values (Mechanics, 2026-12-04/05)
SLACK=4.5/12            # full-size MCB free slack per coupling, ft
END_CAP=25000.0         # 1909 spring draft gear, lb at solid, per car end
END_TRAVEL=2.0/12       # ft per car end
K_SOLID=5.4e6*12        # lb/ft past solid (from RME 1923 impact test: 70,000 -> 630,000 lb between 2 and 2.5 mph, 40-ton cars)
def train(name,loaded=True,ncars=None):
    e=ENG[name]; y=0.7*bm(e,k=1.0)[0][1]; n=ncars or max(1,round(y/14.3))
    car_gross=14.3/0.907185*2000; tare=0.38*car_gross; m_car=car_gross if loaded else tare
    tl=e.get('tender',0); te=TEMPTY.get(name,0.46*tl)
    m=np.array([e['W']+tl]+[m_car]*n,float)               # lb
    shoe=np.array([0.75*e['Wd']+0.40*(e['W']-e['Wd'])+1.0*te]+[0.70*tare]*n)   # lb at 50 lb cylinder
    axles=np.array([4+(4 if tl else 0)]+[4]*n,float)
    return dict(e=e,n=n,m=m,shoe=shoe,axles=axles,carlen=30.0,name=name,loaded=loaded)
def run(T,dur,win=0.05,slider=13.0,start='stretched',v0=0.0,brake=None,reg=None,c_prop=95.0,hit=None,dt=4e-4,strength=115000,grade=0.0,preload=0.0,zeta=0.19):   # 0.19 = friction gear (decided 2026-12-05)
    m=T['m']/G; W=T['m']; N=len(m); e=T['e']
    kg=(END_CAP*4.0/END_TRAVEL)/2; trav=2*END_TRAVEL*(slider/4.0)**0.5; Fsolid=kg*trav     # long travel (2026-12-06): stiffness fixed at the old 4x, slider sets travel     # two ends in series per coupling
    Eg=0.5*kg*trav**2
    u0=(SLACK/2 if start=='stretched' else -SLACK/2)
    x=-np.arange(N)*T['carlen']; x=x+np.concatenate([[0],np.cumsum(np.full(N-1,-u0))])  # positions incl. slack offset
    L0=T['carlen']
    v=np.full(N,v0*MPH); dist=np.zeros(N) if v0==0 else np.full(N,100.0); pc=np.zeros(N); pos_from_front=np.arange(N)*T['carlen']
    Bc=np.zeros(N-1); Tc=np.zeros(N-1); Bv=np.zeros(N-1); Tv=np.zeros(N-1)
    nh=max(1,int(round(win/dt))); hist=np.zeros((nh,N-1)); hi=0; Bs=np.zeros(N-1); Ts=np.zeros(N-1); Bsv=np.zeros(N-1); Tsv=np.zeros(N-1)
    amax=np.zeros(N-1); Fmax=np.zeros(N-1); vclose=np.zeros(N-1); inslack=np.ones(N-1,bool)
    ctime=None
    c_damp=2*zeta*np.sqrt(kg*np.minimum(m[:-1],m[1:])/2)
    Ften=0.0; Fbuf=0.0
    fpk=0.0; tpeak=0.0; vpeak=0.0; dupk=0.0
    t=0.0; stopped_t=None; x_start=x[0]; x_last0=x[-1]
    if hit is not None:   # engine+cut moving at hit mph toward a standing cut: split masses: first 'hit_n' bodies moving
        nmov=hit[1]; v[:]=0; v[:nmov]=-hit[0]*MPH; dist[:nmov]=100.0  # engine + nmov-1 cars backing into a standing cut
    _u=(x[:-1]-x[1:])-T['carlen']; assert abs(_u[0]-u0)<1e-9 if N>1 else True
    while t<dur:
        u=(x[:-1]-x[1:])-L0; du=v[:-1]-v[1:]
        a_=np.abs(u)-SLACK/2
        ins=a_>0
        dlt=0.02/12; P=preload; k2=(Fsolid-P)/(trav-dlt) if P>0 else kg
        if P>0: Fg=np.where(a_<=dlt,P*a_/dlt,P+k2*(a_-dlt))
        else: Fg=kg*a_
        Fs=np.where(a_<=0,0.0,np.where(a_<=trav,Fg,Fsolid+K_SOLID*(a_-trav)))*np.sign(u)
        Fd=np.where(ins,c_damp*du,0.0)
        Fc=Fs+Fd                      # tension positive
        # record
        newcontact=ins & inslack
        vclose=np.where(newcontact,np.maximum(vclose,np.abs(du)/MPH),vclose)
        inslack=~ins
        _fm=np.abs(Fs).max()
        if _fm>fpk: fpk=_fm; tpeak=t; vpeak=float(np.abs(v).mean()/MPH); dupk=float(np.abs(du[np.abs(Fs).argmax()])/MPH) if True else 0
        _sp=float(np.abs(v).mean())/MPH
        _b=-Fs; _nb=_b>Bc; Bc=np.where(_nb,_b,Bc); Bv=np.where(_nb,_sp,Bv)
        _nt=Fs>Tc; Tc=np.where(_nt,Fs,Tc); Tv=np.where(_nt,_sp,Tv)
        hist[hi%nh]=Fs; hi+=1
        if hi>=nh:
            _bm=(-hist).min(axis=0); _tm=hist.min(axis=0)
            _n1=_bm>Bs; Bs=np.where(_n1,_bm,Bs); Bsv=np.where(_n1,_sp,Bsv)
            _n2=_tm>Ts; Ts=np.where(_n2,_tm,Ts); Tsv=np.where(_n2,_sp,Tsv)
        amax=np.maximum(amax,a_); Fmax=np.maximum(Fmax,np.abs(Fs)); Ften=max(Ften,float(Fs.max())); Fbuf=max(Fbuf,float((-Fs).max()))
        Fext=np.zeros(N); Fext[:-1]-=Fc; Fext[1:]+=Fc
        Fext-=W*grade/100.0
        mph=np.abs(v)/MPH
        if reg is not None:
            r=reg(t)
            ps=piston_speed(max(mph[0],0.5),e['stroke'],e['D'],e.get('ratio',1.0))
            Fe=min(r*e['TE']*min(1.0,speed_factor(ps)),0.25*e['Wd'])
            Fext[0]+=Fe*(-1 if T.get('shove') else 1)
        # brakes with propagation
        if brake is not None:
            tb,kind=brake
            if t>=tb:
                arr=tb+pos_from_front/c_prop
                tgt=np.where(t>=arr,50.0 if kind=='service' else 60.0,0.0)
                tau=2.0 if kind=='service' else 0.5
                pc+= (tgt-pc)*dt/tau
        Fb=mu(mph)*T['shoe']*pc/50.0
        # rolling + starting resistance (Davis per body, starting 20 lb/ton fading over first 3 ft)
        st=W/2000; wpa=st/T['axles']
        roll=(1.3+29/wpa+0.045*mph)*st
        start_r=20*st
        Rr=np.where(dist<3.0,start_r+(roll-start_r)*np.clip(dist/3.0,0,1),roll)
        R=Rr+Fb
        moving=np.abs(v)>1e-3
        dirn=np.where(moving,np.sign(v),np.sign(Fext))
        acc=np.where(moving|(np.abs(Fext)>R),(Fext-dirn*R)/m,0.0)
        vn=v+acc*dt
        # friction can't reverse motion
        vn=np.where(moving&(np.sign(vn)!=np.sign(v)),0.0,vn)
        dist=dist+np.abs(vn)*dt
        v=vn; x=x+v*dt; t+=dt
        if brake is not None and stopped_t is None and np.all(np.abs(v)<1e-3) and t>brake[0]+1: stopped_t=t; break
    Eextra=np.where(amax>trav,0.5*K_SOLID*(amax-trav)**2,0.0)
    cls=np.where(Eextra>3*Eg,'DAMAGE',np.where(amax>trav,'slam',np.where(amax>0,'jolt','-')))
    return dict(Bc=Bc,Tc=Tc,Bv=Bv,Tv=Tv,Bs=Bs,Ts=Ts,Bsv=Bsv,Tsv=Tsv,vclose=vclose.max(),Fmax=Fmax.max(),where=int(Fmax.argmax())+1,cls=cls,stop_ft=abs(x[0]-x_start),t=t,Fsolid=Fsolid,v_end=v.mean()/MPH,
                ndam=int((cls=='DAMAGE').sum()),Ften=Ften,Fbuf=Fbuf,tpeak=tpeak,vpeak=vpeak,dupk=dupk,last_moved=float(abs(x[-1]-x_last0)),nslam=int((cls=='slam').sum()),broke=int((Fmax>strength).sum()))
