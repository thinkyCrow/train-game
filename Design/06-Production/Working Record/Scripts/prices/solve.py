import io,contextlib,copy
with contextlib.redirect_stdout(io.StringIO()):
    import groups as gm
d=gm.d
BASE=copy.deepcopy(d.R)
LOSS={'Lumber','Paper','Cattle','Milk','Pig Iron','Steel Billet','Raw Copper','Copper Ingots'}  # mass-losing steps -> target 0.85
W={'Cattle':0.45}
def rec(P,i,o):
    vin=sum(P[g]*n*W.get(g,1) for g,n in i.items()); vout=sum(P[g]*n*W.get(g,1) for g,n in o.items())
    return vout/vin
def solve(floor=0.0,iters=400):
    s=[1.0]*len(BASE)
    for it in range(iters):
        d.R[:]=[({g:n*s[j] for g,n in i.items()},o) for j,(i,o) in enumerate(BASE)]
        P=gm.price(floor=floor)
        err=0
        for j,(i,o) in enumerate(d.R):
            tgt=0.85 if any(g in LOSS for g in o) else 1.0
            r=rec(P,i,o); err=max(err,abs(r/tgt-1))
            s[j]*= (r/tgt)**0.5   # damped
    return P,s,err
P,s,err=solve()
print('max error',round(err,4))
for j,(i,o) in enumerate(d.R):
    tin=sum(n*W.get(g,1) for g,n in i.items()); tout=sum(n*W.get(g,1) for g,n in o.items())
    dear=max(i,key=lambda g:P[g]); main=max(o,key=lambda g:P[g])
    ins=' + '.join(f"{n/tout:.2f} {g}" for g,n in i.items())
    print(f"{'+'.join(o):24s} scale {s[j]:4.2f}  t in/t out {tin/tout:5.2f}  rec {rec(P,i,o):4.2f}  step {P[main]/P[dear]:4.2f} | per t out: {ins}")
print({g:round(P[g]) for g in ['Lumber','Paper','Grain','Hay Bales','Fruit','Hops','Cattle','Milk','Cheese','Chickens','Eggs','Beer','Canned Meat','Books','Iron Ore','Coal','Pig Iron','Steel Billet','Tools','Rails','Iron Pipes','Minecarts','Crude Oil','Kerosene','Copper Ore','Raw Copper','Copper Ingots','Copper Sheets']})
