import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import derive3 as d
S={'Grain':2,'Hay Bales':1,'Cheese':3,'Milk':1,'Eggs':1.6,'Chickens':1}
R=[r for r in d.R if not any(k in r[1] for k in ('Raw Copper','Copper Ingots','Copper Sheets'))]
R+=[({'Copper Ore':13,'Water':3,'Coal':3,'Steel Billet':0.3},{'Raw Copper':3}),({'Raw Copper':3,'Coal':1},{'Copper Ingots':2}),({'Copper Ingots':4,'Coal':1},{'Copper Sheets':4})]
d.R[:]=R
GRP={'Animals':['Cattle','Chickens','Eggs','Milk','Cheese','Canned Meat'],
 'Manufactures':['Pig Iron','Steel Billet','Steel Beams','Tools','Rails','Iron Pipes','Minecarts','Copper Ingots','Copper Sheets','Kerosene','Books','Beer','Paper'],
 'Agriculture':['Grain','Hay Bales','Fruit','Hops'],'Forests':['Lumber','Timber'],'Mines':['Iron Ore','Copper Ore','Coal','Crude Oil','Raw Copper']}
BARGER={'Animals':1.68,'Manufactures':1.39,'Agriculture':1.12,'Forests':0.87,'Mines':0.74}
gf={g:BARGER[k]/0.74 for k,v in GRP.items() for g in v}   # normalised so Mines = 1 (ground anchors hold)
def price(k=0.7,floor=0.25,fresh=1.25,use_groups=True):
    C=d.cost(S); pt={g:C[g]/d.ITEM.get(g,1) for g in C}
    P={g:(10*((c*(gf.get(g,1) if use_groups else 1))/10)**k if c>10 else c) for g,c in pt.items()}
    for g in ('Milk','Eggs','Fruit'): P[g]*=fresh
    for _ in range(30):
        for i,o in d.R:
            dd=max(P[x] for x in i)
            for g in o: P[g]=max(P[g],dd*(1+floor))
    return P
W={'Cattle':0.45}
def table(P,label):
    print('==',label)
    for i,o in d.R:
        tin=sum(n*W.get(g,1) for g,n in i.items()); vin=sum(P[g]*n*W.get(g,1) for g,n in i.items())
        tout=sum(n*W.get(g,1) for g,n in o.items()); vout=sum(P[g]*n*W.get(g,1) for g,n in o.items())
        avin=vin/tin; pout=vout/tout
        print(f"{'+'.join(o):26s} out {pout:6.0f}/t  in avg {avin:5.0f}/t  out/in {pout/avin:4.2f}  t in per t out {tin/tout:4.2f}  recovery {vout/vin:4.2f}")
if __name__=='__main__':
    table(price(use_groups=False),'no groups (fresh x1.25 on Milk/Eggs/Fruit)')
    table(price(),'Barger groups')
    P=price(); print({g:round(P[g]) for g in ['Grain','Hay Bales','Cattle','Milk','Cheese','Eggs','Chickens','Canned Meat','Pig Iron','Steel Billet','Tools','Copper Ingots','Copper Sheets','Kerosene','Lumber','Paper','Books','Beer','Coal','Iron Ore']})
