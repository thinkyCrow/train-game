# Price model v4: input-derived cost -> curve (k) with group factors -> bulk factor; checks; enhancer returns.
M=1.25; K=0.7; N=10
ANCH={'Logs':10,'Cordwood':10,'Water':10,'Seeds':10,'Limestone':10}
GRP={'Animals':1.68,'Manufactures':1.39,'Agriculture':1.12,'Forests':0.87,'Mines':0.74}
G={**{g:'Animals' for g in ['Cattle','Chickens','Eggs','Milk','Cheese','Canned Meat']},
   **{g:'Manufactures' for g in ['Pig Iron','Steel Billet','Steel Beams','Tools','Rails','Iron Pipes','Minecarts','Copper Ingots','Copper Sheets','Kerosene','Books','Beer','Paper']},
   **{g:'Agriculture' for g in ['Grain','Hay Bales','Fruit','Hops']},
   **{g:'Forests' for g in ['Lumber','Timber','Charcoal']},
   **{g:'Mines' for g in ['Iron Ore','Copper Ore','Coal','Crude Oil','Raw Copper']}}
# t per car at the 15-ton class (Rolling Stock); Charcoal est. 3.3 t (0.21 t/m3 bulk in a high gondola), Limestone as ore
L15={'Iron Ore':13,'Copper Ore':13,'Coal':10,'Pig Iron':13,'Copper Ingots':12,'Lumber':12,'Timber':12,'Cordwood':10,'Steel Billet':12,'Steel Beams':12,
 'Rails':12,'Iron Pipes':12,'Paper':13.5,'Tools':12,'Grain':13,'Hay Bales':5.2,'Hops':6.4,'Fruit':13.5,'Eggs':8,'Milk':10,'Beer':13,'Cheese':13.5,
 'Cattle':5.4,'Chickens':6.8,'Water':11.4,'Crude Oil':11.3,'Kerosene':10.6,'Books':13.5,'Canned Meat':13.5,'Raw Copper':12,'Copper Sheets':12,
 'Minecarts':12,'Charcoal':3.3,'Limestone':13,'Logs':12,'Seeds':8}
W={'Cattle':0.45}   # t per unit where units are items
# recipes: (materials+fuel, supplies/minor, outputs, shares)
R=[
 ({'Logs':3},{},{'Lumber':1,'Timber':1},{}),
 ({'Cordwood':2},{},{'Paper':1},{}),
 ({'Cordwood':10},{},{'Charcoal':3},{}),                                   # sourced-ish: ~0.3 t charcoal per t wood
 ({'Seeds':1,'Water':1},{},{'Grain':1,'Hay Bales':1},{'Grain':2,'Hay Bales':1}),
 ({'Seeds':1,'Water':1},{},{'Fruit':1},{}),
 ({'Seeds':1,'Water':1},{'Lumber':0.1},{'Hops':1},{}),
 ({'Hay Bales':3,'Grain':1,'Water':2},{},{'Cattle':1},{}),
 ({'Hay Bales':6,'Grain':2,'Water':4},{},{'Milk':2,'Cheese':1},{'Milk':1,'Cheese':3}),
 ({'Grain':2,'Water':1},{},{'Chickens':1,'Eggs':1},{'Chickens':1,'Eggs':1.6}),
 ({'Grain':1,'Water':3},{'Hops':0.1},{'Beer':1},{}),
 ({'Paper':2},{'Pig Iron':0.1,'Lumber':0.1},{'Books':1},{}),
 # --- iron and steel (sourced drafts) ---
 ({'Iron Ore':7,'Charcoal':3,'Limestone':2},{},{'Pig Iron':4},{}),
 ({'Pig Iron':3,'Coal':1},{},{'Steel Billet':1,'Steel Beams':1},{}),
 ({'Steel Billet':10,'Coal':2},{'Lumber':1},{'Tools':10},{}),
 ({'Steel Billet':1,'Timber':1},{},{'Rails':1},{}),
 ({'Pig Iron':9,'Coal':1},{},{'Iron Pipes':8},{}),
 ({'Lumber':2,'Pig Iron':1},{},{'Minecarts':1},{}),
 # --- copper (sourced draft) ---
 ({'Copper Ore':13,'Water':3,'Coal':3},{'Tools':0.3},{'Raw Copper':3},{}),
 ({'Raw Copper':3,'Coal':1},{},{'Copper Ingots':2},{}),
 ({'Copper Ingots':4,'Coal':1},{},{'Copper Sheets':4},{}),
 ({'Crude Oil':1,'Coal':1},{'Iron Pipes':0.1},{'Kerosene':1},{}),
 ({'Cattle':11,'Water':1},{'Pig Iron':0.3},{'Canned Meat':3},{}),
]
GROUND={'Iron Ore':{'Timber':1},'Copper Ore':{'Timber':1},'Coal':{'Timber':1,'Minecarts':1},'Crude Oil':{'Iron Pipes':1,'Timber':1,'Tools':1}}
def costs():
    C=dict(ANCH)
    for _ in range(80):
        for g,s in GROUND.items():
            if all(k in C for k in s): C[g]=10+sum(C[k]*n*W.get(k,1) for k,n in s.items())/N
        for i,s,o,sh in R:
            if all(k in C for k in list(i)+list(s)):
                v=M*(sum(C[k]*n*W.get(k,1) for k,n in i.items())+sum(C[k]*n*W.get(k,1) for k,n in s.items()))
                w=sum(sh.get(k,1)*n*W.get(k,1) for k,n in o.items())
                for k in o: C[k]=v*sh.get(k,1)/w     # per tonne
    return C
def prices(fresh={'Milk':1.25,'Eggs':1.25,'Fruit':1.25},b=0.5):
    C=costs(); P={}
    for g,c in C.items():
        gf=GRP[G[g]]/0.74 if g in G else 1
        P[g]=10*((c*gf)/10)**K if c*gf>10 else c
        if g in L15 and g not in ANCH: P[g]*=max(1,(12/L15[g])**b)
        P[g]*=fresh.get(g,1)
    return P,C
def checks(P):
    rows=[]
    for i,s,o,sh in R:
        vin=sum(P[k]*n*W.get(k,1) for k,n in i.items()); tin=sum(n*W.get(k,1) for k,n in i.items())
        vout=sum(P[k]*n*W.get(k,1) for k,n in o.items()); tout=sum(n*W.get(k,1) for k,n in o.items())
        main=max(o,key=lambda k:P[k]); dear=max(i,key=lambda k:P[k])
        car=None
        if main in L15:
            dc=max([k for k in i if k in L15],key=lambda k:P[k]*L15[k]); car=(P[main]*L15[main])/(P[dc]*L15[dc])
        rows.append(('+'.join(o),vout/vin,P[main]/P[dear],car,tin/tout))
    return rows
if __name__=='__main__':
    P,C=prices()
    for g in ['Charcoal','Limestone','Iron Ore','Coal','Pig Iron','Steel Billet','Steel Beams','Tools','Rails','Iron Pipes','Minecarts','Raw Copper','Copper Ingots','Copper Sheets','Lumber','Timber','Canned Meat','Kerosene']:
        print(f"{g:14s} ${P[g]:6.0f}/t  ${P[g]*L15.get(g,0):7.0f}/car")
    print()
    for n,r,s,c,t in checks(P):
        fl=('' if 0.8<=r<=1.2 else ' REC')+('' if 1.25<=s<=2.5 else ' STEP')+('' if (c is None or c>1) else ' CAR')
        print(f"{n:26s} rec {r:4.2f} step {s:5.2f} car {c if c is None else round(c,2)}  t-in/t-out {t:4.2f}{fl}")
