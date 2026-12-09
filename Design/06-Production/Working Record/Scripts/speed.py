from bench import speed_factor, piston_speed, davis, ST, T_PER_ST
from b2 import evap, bench
from new import E
def r_car(v): return 1.3+29.0/((14.3/T_PER_ST)/4)+0.045*v
def pull(e,v):
    ps=piston_speed(v,e['stroke'],e['D'],e.get('ratio',1.0))
    return min(e['TE']*speed_factor(ps),0.25*e['Wd'],375*(evap(e['boiler'])/27)/v)
def resist(e,v,train_t,g):
    W,Wd=e['W'],e['Wd']; tend=e.get('tender',0)
    fixed=25*Wd/ST+davis((W-Wd)/ST,e.get('idle',0),v)+davis(tend/ST,4 if tend else 0,v)
    return fixed+20*g*(W+tend)/ST+(train_t/T_PER_ST)*(20*g+r_car(v))
def vmax(e,train_t,g):
    k=e['D']/(56.02*e['stroke']*e.get('ratio',1.0)); lim=1600*k
    v=0.5; best=0
    while v<=lim+1e-9:
        if pull(e,v)>=resist(e,v,train_t,g): best=v
        v+=0.1
    return best
def row(n,e):
    k=e['D']/(56.02*e['stroke']*e.get('ratio',1.0))
    b=bench(e,k=1.0)[0]; y=0.7*b[1]
    return f"{n:28} prac {1100*k:5.1f} integ {1600*k:5.1f} | 2% {b[1]:4d} yard {y:5.0f} t | light {vmax(e,0,0):5.1f} | level {vmax(e,y,0):5.1f} | 1% {vmax(e,y,1):5.1f} | 2% {vmax(e,y,2):5.1f}"
if __name__=='__main__':
    for L,n,typ,old,e in E:
        if typ=='geared': print(row(n,e))
    print('--- Heisler at 2.1:1')
    for L,n,typ,old,e in E:
        if n.startswith('Heisler'):
            e2=dict(e); e2['TE']=e['TE']*2.1/1.5; e2['ratio']=2.1
            b1=bench(e,k=1.0); b2=bench(e2,k=1.0)
            print(n,'TE',e['TE'],'->',round(e2['TE']),f"({e2['TE']/e['W']*100:.0f}% of wt)",b1[0],b1[1],'->',b2[0],b2[1]); print(row(n+' @2.1',e2))
    print('--- rod samples')
    for L,n,typ,old,e in E:
        if n in ('C-19','K-27 (compound, as built)','K-36','Eureka','Uintah Nos. 50/51','T-12'): print(row(n,e))
