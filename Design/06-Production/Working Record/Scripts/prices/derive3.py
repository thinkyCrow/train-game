import sys
M=1.25;N=10;HEAD=0.45  # cattle head ~0.45 t (same conversion as before)
R=[({'Logs':3},{'Lumber':1,'Timber':1}),({'Cordwood':2},{'Paper':1}),({'Seeds':1,'Water':1},{'Grain':1,'Hay Bales':1}),
({'Seeds':1,'Water':1},{'Fruit':1}),({'Seeds':1,'Water':1,'Lumber':1},{'Hops':1}),
({'Hay Bales':3,'Grain':1,'Water':2},{'Cattle':1}),({'Hay Bales':6,'Grain':2,'Water':4},{'Milk':2,'Cheese':1}),
({'Grain':2,'Water':1},{'Chickens':1,'Eggs':1}),({'Hops':1,'Grain':1,'Water':3},{'Beer':1}),
({'Paper':2,'Lumber':1,'Pig Iron':1},{'Books':1}),
({'Iron Ore':2,'Cordwood':1},{'Pig Iron':1}),({'Lumber':2,'Pig Iron':1},{'Minecarts':1}),
({'Pig Iron':4,'Coal':1},{'Steel Beams':1,'Steel Billet':1}),({'Steel Billet':1,'Lumber':1},{'Tools':1}),({'Steel Billet':1,'Timber':1},{'Rails':1}),
({'Pig Iron':1,'Coal':1},{'Iron Pipes':1}),({'Copper Ore':4,'Cordwood':1,'Steel Billet':1},{'Raw Copper':1}),({'Raw Copper':2,'Coal':1},{'Copper Ingots':1}),
({'Copper Ingots':2,'Coal':1},{'Copper Sheets':1}),({'Crude Oil':1,'Iron Pipes':1,'Coal':1},{'Kerosene':1}),
({'Cattle':1,'Pig Iron':1,'Water':1},{'Canned Meat':1})]
G={'Iron Ore':{'Lumber':1,'Timber':1},'Copper Ore':{'Lumber':1,'Timber':1},'Coal':{'Lumber':1,'Cattle':1,'Minecarts':1},
   'Crude Oil':{'Iron Pipes':1,'Steel Beams':1,'Tools':1}}
ITEM={'Cattle':HEAD,'Minecarts':1}  # per-item goods; tonnes per item for $/t comparisons
def cost(share):
    P={'Logs':10,'Cordwood':10,'Water':10,'Seeds':10}
    for _ in range(60):
        for g,s in G.items():
            if all(k in P for k in s): P[g]=10+sum(P[k]*n for k,n in s.items())/N
        for i,o in R:
            if all(k in P for k in i):
                v=M*sum(P[k]*n for k,n in i.items()); w=sum(share.get(k,1)*n for k,n in o.items())
                for k in o: P[k]=v*share.get(k,1)/w
    return P
def price(share,k=0.7,floor=0,bonus={}):
    C=cost(share); pt={g:C[g]/ITEM.get(g,1) for g in C}       # $/t cost
    P={g:(10*(c/10)**k if c>10 else c)*bonus.get(g,1) for g,c in pt.items()}
    if floor:
        for _ in range(30):
            for i,o in R:
                d=max(P[x] for x in i)
                for g in o: P[g]=max(P[g],d*(1+floor))
            for g,s in G.items():
                pass  # ground goods are anchored, no floor
    return P,C
A,_=price({})
B,_=price({'Grain':2,'Hay Bales':1,'Cheese':3,'Milk':1,'Eggs':1.6,'Chickens':1})
Cc,_=price({'Grain':2,'Hay Bales':1,'Cheese':3,'Milk':1,'Eggs':1.6,'Chickens':1},floor=0.25)
F={'Milk':1.5,'Eggs':1.5,'Fruit':1.5,'Cheese':1.25,'Chickens':1.25,'Cattle':1.25}
D,_=price({'Grain':2,'Hay Bales':1,'Cheese':3,'Milk':1,'Eggs':1.6,'Chickens':1},floor=0.25,bonus=F)
order=['Lumber','Paper','Grain','Hay Bales','Fruit','Hops','Cattle','Milk','Cheese','Chickens','Eggs','Beer','Canned Meat','Books','Iron Ore','Coal','Pig Iron','Steel Billet','Steel Beams','Iron Pipes','Tools','Rails','Minecarts','Crude Oil','Kerosene','Copper Ore','Raw Copper','Copper Ingots','Copper Sheets']
for g in order: print(f"{g:14s} {A[g]:6.0f} {B[g]:6.0f} {Cc[g]:6.0f} {D[g]:6.0f}")
