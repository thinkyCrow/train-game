import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import groups as gm, cars as c
d=gm.d; W={'Cattle':0.45}
L15={g:v[1] for g,v in c.L.items()}; L15.update({'Books':13.5,'Canned Meat':13.5,'Raw Copper':12,'Copper Sheets':12,'Copper Ore':13,'Steel Beams':12,'Minecarts':12,'Crude Oil':11.3})
bulk={g:max(1,(12/L15[g])**0.5) for g in L15}
P2=gm.price(floor=0)                       # groups + fresh, no floor
P3=dict(P2)
for g,b in bulk.items():
    if g in P3 and g not in ('Water',): P3[g]*=b
today={'Lumber':30,'Paper':51,'Grain':39,'Hay Bales':38,'Fruit':67,'Hops':51,'Cattle':193,'Milk':113,'Cheese':147,'Chickens':66,'Eggs':87,'Beer':113,'Canned Meat':147,'Books':113,'Iron Ore':30,'Coal':30,'Pig Iron':51,'Steel Billet':66,'Tools':113,'Rails':87,'Iron Pipes':51,'Kerosene':148,'Raw Copper':147,'Copper Ingots':192,'Copper Sheets':250}
def rec(P,i,o): return sum(P[g]*n*W.get(g,1) for g,n in o.items())/sum(P[g]*n*W.get(g,1) for g,n in i.items())
print('good, today, row3, bulk, $/car15')
for g in today: print(f"{g:14s} {today[g]:5d} {P3[g]:6.0f}  x{bulk.get(g,1):.2f}  {P3[g]*L15.get(g,0):7.0f}")
print()
for i,o in d.R:
    main=max(o,key=lambda g:P3[g]); dear=max(i,key=lambda g:P3[g])
    r=rec(P3,i,o); s=P3[main]/P3[dear]
    flag=('' if 0.8<=r<=1.2 else ' REC') + ('' if 1.25<=s<=2.5 else ' STEP')
    print(f"{'+'.join(o):24s} rec {r:4.2f} step {s:5.2f} vs {dear}{flag}")
