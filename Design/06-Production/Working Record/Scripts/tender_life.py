import importlib.util,sys,io,contextlib
src=open('topup.py').read()
# reuse definitions without printing
buf=io.StringIO()
ns={}
with contextlib.redirect_stdout(buf):
    exec(src,ns)
rate=ns['rate']
rows=[v for v in ns.values() if isinstance(v,list) and v and isinstance(v[0],tuple) and len(v[0])==7]
E={r[0]:r for r in rows[0]}
GAL=3.785
def life(name,gal,coal_t,pace=0.25):
    n,f,g,fb,tb,d,L=E[name]
    ev=(55*fb+rate(d,L)*tb)*0.4536
    water_h=gal*GAL/(ev*pace)
    fuel_h=coal_t*1000/(ev*pace/6.75)
    return water_h,fuel_h
T=[("C-16",2600,5.0,2500,5.44),("C-19",3000,5.4,2500,5.44),("RGS 20",3600,6.4,2500,4.54),
   ("EBT No. 12",3200,6.4,3000,5.44),("Tweetsie 12",3400,5.9,3000,5.9),("K-27",4100,7.71,3500,7.71),
   ("DSP&P 51",2000,4.5,1600,4.54),("DSP&P Cooke",2400,4.5,1600,5.44),("Bell's Gap No. 1",1000,1.8,750,1.8)]
for n,g0,c0,g1,c1 in T:
    a=life(n,g0,c0); b=life(n,g1,c1)
    print(f"{n:18s} water {a[0]:.2f}h -> {b[0]:.2f}h   coal {a[1]:.1f}h -> {b[1]:.1f}h")
