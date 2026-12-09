M=1.25
def run(N):
    P={'Logs':10,'Cordwood':10,'Water':10,'Seeds':10,'Fuel Coal':10}
    # material recipes: inputs -> outputs (whole tonnes; items as units). Placeholders until yields are sourced.
    R=[({'Logs':3},{'Lumber':1,'Timber':1}),({'Cordwood':2},{'Paper':1}),({'Seeds':1,'Water':1},{'Grain':1,'Hay Bales':1}),
    ({'Hay Bales':3,'Grain':1,'Water':2},{'Cattle':1}),({'Iron Ore':2,'Cordwood':1},{'Pig Iron':1}),({'Lumber':2,'Pig Iron':1},{'Minecarts':1}),
    ({'Pig Iron':4,'Coal':1},{'Steel Beams':1,'Steel Billet':1}),({'Steel Billet':1,'Lumber':1},{'Tools':1}),({'Steel Billet':1,'Timber':1},{'Rails':1}),
    ({'Pig Iron':1,'Coal':1},{'Iron Pipes':1}),({'Copper Ore':4,'Cordwood':1,'Steel Billet':1},{'Raw Copper':1}),({'Raw Copper':2,'Coal':1},{'Copper Ingots':1}),
    ({'Copper Ingots':2,'Coal':1},{'Copper Sheets':1}),({'Crude Oil':1,'Iron Pipes':1,'Coal':1},{'Kerosene':1}),
    ({'Timber':1,'Pig Iron':1,'Tools':1},{'Stagecoach':1}),({'Iron Pipes':1,'Pig Iron':1,'Tools':1,'Kerosene':1},{'Automobile':1}),
    ({'Cattle':1,'Pig Iron':1,'Water':1},{'Canned Meat':1})]
    # ground outputs: $10/t + supplies per N t
    G={'Iron Ore':{'Lumber':1,'Timber':1},'Copper Ore':{'Lumber':1,'Timber':1},'Coal':{'Lumber':1,'Cattle':1,'Minecarts':1},
       'Crude Oil':{'Iron Pipes':1,'Steel Beams':1,'Tools':1},'Gold Ore (supplies only)':{'Tools':1,'Rails':1,'Minecarts':1,'Timber':1,'Coal':1}}
    for _ in range(50):
        for g,s in G.items():
            if all(k in P for k in s): P[g]=(0 if g.startswith('Gold') else 10)+sum(P[k]*n for k,n in s.items())/N
        for i,o in R:
            if all(k in P for k in i):
                v=M*sum(P[k]*n for k,n in i.items()); tot=sum(o.values())
                for k,n in o.items(): P[k]=v/tot
    return P
res={N:run(N) for N in (1,5,10)}
cur={'Lumber':30,'Timber':30,'Iron Ore':30,'Pig Iron':51,'Minecarts':87,'Cattle':87,'Coal':30,'Steel Billet':66,'Steel Beams':66,'Tools':113,'Rails':87,
'Iron Pipes':51,'Copper Ore':39,'Raw Copper':147,'Copper Ingots':192,'Copper Sheets':250,'Crude Oil':39,'Kerosene':148,'Stagecoach':1200,'Automobile':2800,
'Canned Meat':147,'Gold Ore (supplies only)':None}
for k in cur:
    print(f"{k:24s} N1 {res[1][k]:8.0f}  N5 {res[5][k]:8.0f}  N10 {res[10][k]:8.0f}  today {cur[k]}")
