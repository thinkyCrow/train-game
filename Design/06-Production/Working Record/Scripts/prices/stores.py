"""Industry stores in tonnes (2026-12-06, night). AGREED: option A, a flat 300 t / 350 m3 base on the growth ladder.
The one-season figures below were option B (not adopted); kept for the flow numbers.
Rule: each store holds one season of its flow at the industry's current size (small 1x, medium 1.5x, large 2x),
rounded up to 10 t, never less than the biggest yardstick train's goods (Uintah, level 29: 279 t -> 280 t;
liquids 350 m3, the Uintah kerosene train being 340.7 m3). Liquids in m3. Capped lines (Cheese, Soap) and
enhancer slots are listed separately."""
import io,contextlib,math
with contextlib.redirect_stdout(io.StringIO()):
    import v9,v8
W=v8.W; FLOOR=280; LFLOOR=350
DENS={'Water':1.0,'Kerosene':0.8,'Crude Oil':0.85,'Gasoline':0.74,'Lubricating Oil':0.9,'Tallow':0.9,'Milk':1.03,'Beer':1.01,'Whiskey':0.95}
def up(x,step=10): return int(math.ceil(x/step)*step)
def store(good,t):
    if good in DENS: return f"{max(LFLOOR,up(t/DENS[good],10))} m3"
    return f"{max(FLOOR,up(t))} t"
rows=[]
for ind,(g,t) in v9.out.items():
    r=v8.recipe_for(g)
    outs={g:t}; ins={}
    if r:
        i,s,o=r
        per=o[g]*W.get(g,1)
        for k,n in o.items():
            if k!=g: outs[k]=n*W.get(k,1)/per*t
        for k,n in i.items(): ins[k]=n*W.get(k,1)/per*t
    if g=='Steel Billet': outs['Steel Beams']=t
    rows.append((ind,{k:(round(v),store(k,v)) for k,v in outs.items()},{k:(round(v),store(k,v)) for k,v in ins.items()}))
if __name__=='__main__':
    for ind,o,i in rows:
        print(f"{ind:26s} OUT {o}  IN {i}")
