import io,contextlib,copy
with contextlib.redirect_stdout(io.StringIO()):
    import groups as gm, solve as sv
d=gm.d; d.R[:]=copy.deepcopy(sv.BASE); W=sv.W; LOSS=sv.LOSS
def run(use_groups):
    f={}
    for it in range(300):
        P=gm.price(floor=0.0,use_groups=use_groups)
        for g,v in f.items(): P[g]*=v
        # re-propagate is implicit: prices are display-only, costs unchanged; recovery uses display prices
        done=True
        for i,o in d.R:
            tgt=0.85 if any(g in LOSS for g in o) else 1.0
            r=sv.rec(P,i,o)
            if abs(r/tgt-1)>1e-4: done=False
            for g in o: f[g]=f.get(g,1)*(tgt/r)**0.5
        if done: break
    P=gm.price(floor=0.0,use_groups=use_groups)
    for g,v in f.items(): P[g]*=v
    return P,f
for ug in (False,True):
    P,f=run(ug)
    print('== groups' if ug else '== no groups')
    for i,o in d.R:
        main=max(o,key=lambda g:P[g]); dear=max(i,key=lambda g:P[g])
        print(f"{'+'.join(o):24s} rec {sv.rec(P,i,o):4.2f} step {P[main]/P[dear]:5.2f}  factor {f[main]:4.2f}  " + "  ".join(f"{g} {P[g]:.0f}" for g in o))
