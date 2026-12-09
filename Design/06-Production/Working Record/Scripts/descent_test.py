import sys,os,math
S=os.environ['HOME']+"/mnt/Railroad Game/06-Production/Working Record/Scripts"; sys.path.insert(0,S); sys.dont_write_bytecode=True
from b2 import bench as bm
from new import E
from airdrag import davis
ST=2000; TPS=0.907185; ATM=14.7; G=32.174
mu=lambda v:0.33/(1+0.0375*v)
TEMPTY={"Bell's Gap No. 1":8050,'Eureka':12900,'C-19':20300,'K-27 (compound, as built)':30500,'K-36':39800}
# --- air figures (ICS Westinghouse Air-Brake Handbook 1913 unless noted)
VC6=math.pi/4*6**2*8+48          # 6-in cyl, 8-in travel + 48 cu in clearance (p.344 method) = 274 cu in
VA=2.5*VC6                        # 70->50 on a 20-lb reduction (p.170) => Va/Vc = 50/20 = 2.5 (Boyle, isothermal)
VPIPE=math.pi/4*1.38**2*30*12     # 1-1/4 in pipe (1.38 in bore), 30 ft per car  [assumption]
MR_VOL=float(os.environ.get('MR','20000'))  # cu in, narrow-gauge main reservoir [assumption; handbook std-gauge freight 50,000-70,000]
PUMP=float(os.environ.get('PUMP','39'))*1728/60   # free cu in per s (9-1/2 in pump 39 cfm)
# feed groove: calibrate so aux goes 0 -> 69 lb in 70 s from a 70-lb pipe (p.156: "0 up to 70 lb. in about 70 sec.")
GAM=1.4
def f(r):
    r=max(r,0.528); return math.sqrt(2*GAM/(GAM-1)*(r**(2/GAM)-r**((GAM+1)/GAM)))
def tcharge(k,p0,p1,pu=70):
    pa=p0; t=0; dt=0.01
    while pa<p1:
        pa+=k*(pu+ATM)*f((pa+ATM)/(pu+ATM))*dt; t+=dt
    return t
lo,hi=1e-4,1.0
for _ in range(50):
    m=(lo+hi)/2
    if tcharge(m,0,69)>70: lo=m
    else: hi=m
KFG=m
def run(e,n,grade,L_m,mode,vhi=15,vlo=8,dt=0.25,log=False):
    y=0.7*bm(e,k=1.0)[0][1]; cars_t=y; ncars=max(1,round(y/14.3)); tare_lb=0.38*cars_t/TPS*ST
    W=e['W']; Wd=e['Wd']; tl=e.get('tender',0); te=TEMPTY.get(n,0.46*tl)
    tot_lb=W+tl+cars_t/TPS*ST; mass=tot_lb/G
    def rr(v): return davis(cars_t/TPS,4*ncars,v,0.045)+davis(tl/ST,4 if tl else 0,v,0.03)+davis(W/ST,4,v,0.03)
    gradeF=tot_lb*grade/100
    if mode=='hand':
        Fmax=0.55*Wd+0.20*te+0.20*tare_lb      # steam/hand on engine, hand on tender and every car
        return dict(hold=mu(vhi)*Fmax+rr(vhi)>=gradeF, ncars=ncars)
    # air: shoe force at 50 lb cylinder (1909 ratios: drivers 75%, trucks 40%, tender 100% empty, cars 70% empty)
    shoe50=0.75*Wd+0.40*(W-Wd)+1.00*te+0.70*tare_lb
    ret=15 if mode=='air+ret' else 0
    nunit=ncars+1+(1 if tl else 0)          # engine and tender count as brake units like cars [simplification]
    va=VA*nunit; vc=VC6*nunit; vp=VPIPE*nunit
    pa=70.0; pc=0.0; pp=70.0; mr=130.0; applied=False; v=10*1.4667; x=0; t=0; vmax=v; apps=0; pamin=70; mrmin=130; step_t=0; emerg=False; stall=0
    while x<L_m/0.3048:
        mph=v/1.4667
        # engineer
        if not applied and mph>=vhi:
            need=max(0,(gradeF-rr(mph)))/ (mu(mph)*shoe50/50)
            target=max(need*1.25, pc+15)       # min effective reduction ~6 lb -> +15 lb
            applied=True; apps+=1; step_t=t
            pp=min(pp,pa)                       # pipe must fall to aux pressure before the triple moves (wasted pipe air)
            d=max(0,(target-pc)/2.5); pp=pa-d
        elif applied and mph>vhi+0.3 and t-step_t>3:
            pp-=5; step_t=t
        elif applied and mph<=vlo:
            applied=False; pp=70.0
        # triple valve: service
        if applied and pp<pa:
            x_eq=(va*pa+vc*pc)/(va+vc)
            new=max(pp,x_eq); pc+= (pa-new)*va/vc; pa=new
            if new==x_eq: pp=max(pp,x_eq-0.0)   # equalized: further reduction is wasted
        # release / recharge
        if not applied:
            if pp<70:  # pipe refilled from main reservoir through brake valve (fast)
                dp=70-pp; need_free=vp*dp/ATM
                avail=(mr-70)*MR_VOL/ATM
                take=min(need_free,avail); pp+=take*ATM/vp; mr-=take*ATM/MR_VOL
            if pa<pp-0.01:
                dpa=KFG*(pp+ATM)*f((pa+ATM)/(pp+ATM))*dt; dpa=min(dpa,pp-pa)
                pa+=dpa; free=va*dpa/ATM; mr-=free*ATM/MR_VOL
                if mr<70: pp=min(pp,mr)
            floor=ret
            if pc>floor: pc=max(floor, pc-pc*(dt/(37 if ret else 2)))
        if mr<130: mr=min(130,mr+PUMP*dt*ATM/MR_VOL)
        F=mu(mph)*shoe50*pc/50
        a=(gradeF-rr(mph)-F)/mass
        v=max(0.0,v+a*dt); x+=v*dt; t+=dt
        vmax=max(vmax,v); pamin=min(pamin,pa); mrmin=min(mrmin,mr)
        if v/1.4667>vhi+5: break
        if t>3600: break
        if v<0.01 and not applied: stall+=dt
        else: stall=0
        if stall>60: return dict(vmax=vmax/1.4667,apps=apps,pamin=pamin,mrmin=mrmin,x=x*0.3048,t=t,ncars=ncars,ok=False,stall=True)
    return dict(vmax=vmax/1.4667, apps=apps, pamin=pamin, mrmin=mrmin, x=x*0.3048, t=t, ncars=ncars, ok=vmax/1.4667<=vhi+1, stall=False)
