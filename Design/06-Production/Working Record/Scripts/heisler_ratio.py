"""Heisler gear ratio set by grip (decided 2026-12-05, Engines and tenders chat).
Ratio = the one at which the geared rating (0.75 x P, vault formula) equals 25% of the weight on drivers
(the shop's dry, unsanded grip), rounded to 0.01. Replaces the 2.1:1 estimate.
Prints ratio, tractive effort, factor of adhesion, practical/integrity speed (Mechanics A2b: shaft rpm by size,
M 340, L 371; integrity x 1.45), benchmarks (b2.bench), price (Purchase Prices formula), descent check."""
import sys, os, io, contextlib
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from new import E
from b2 import bench
K=0.75/0.85
RPM={'M':340,'L':371}
def size(W): t=W/2204.6; return 'S' if t<30 else 'M' if t<45 else 'L' if t<=65 else 'XL'
r50=lambda x:int(round(x/50.0))*50
def heislers():
    out={}
    for L,n,typ,old,e in E:
        if 'Heisler' not in n: continue
        te_old=round(e['TE']*K); per=te_old/e['ratio']
        r=round(0.25*e['Wd']/per,2)
        e2=dict(e); e2['ratio']=r; e2['TE']=round(per*r)
        eo=dict(e); eo['TE']=te_old
        sz=size(e['W']); v=RPM[sz]*3.14159*e['D']/12*60/5280/r; vo=RPM[sz]*3.14159*e['D']/12*60/5280/e['ratio']
        b,lim,_=bench(e2,k=1.0); bo,limo,_=bench(eo,k=1.0)
        us=min(e2['TE'],0.25*e['Wd']); base=0.15*e['W']; mod=0.25*(us-0.206*e['W'])
        out[n]=dict(e=e2,old=eo,r=r,te=e2['TE'],te_old=te_old,foa=e['Wd']/e2['TE'],v=v,vo=vo,b=b,bo=bo,lim=lim,limo=limo,
                    wood=r50(base+mod),mod=r50(mod),us=round(us),sz=sz)
    return out
if __name__=='__main__':
    H=heislers()
    for n,h in H.items():
        print(f"{n}: ratio 2.1 -> {h['r']}; TE {h['te_old']:,} -> {h['te']:,}; FoA {h['foa']:.2f}; practical {h['vo']:.1f} -> {h['v']:.1f} mph, integrity {h['v']*1.45:.1f}; bench {h['bo']} ({h['limo']}) -> {h['b']} ({h['lim']}); usable {h['us']:,}, wood ${h['wood']:,} (mod {h['mod']:+})")
    import descent_test as d
    with contextlib.redirect_stdout(io.StringIO()): pass
    for n,h in H.items():
        s=lambda z: 'stall' if z['stall'] else ('ok' if z['ok'] else f"X@{z['x']/1000:.1f}km")
        res=[]
        for tag,ee in (('old',h['old']),('new',h['e'])):
            r6=d.run(ee,n,6,6400,'air+ret'); r75=d.run(ee,n,7.5,5333,'air+ret')
            res.append(f"{tag}: 6% {s(r6)} 7.5% {s(r75)}")
        print(n,' | '.join(res))
