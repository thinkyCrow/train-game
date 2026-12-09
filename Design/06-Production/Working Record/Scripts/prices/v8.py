import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import v7
v7.fix()
v4=v7.v4; R=v4.R; L15=v4.L15; W=v4.W
v7.setR('Soap',({'Tallow':2,'Cordwood':1},{},{'Soap':2},{}))
# gold chain through the model
v4.GROUND['Gold Ore']={'Timber':1,'Tools':1,'Minecarts':1,'Rails':1,'Coal':1}
v7.setR('Raw Gold',({'Gold Ore':4,'Water':2,'Coal':1},{'Copper Sheets':0.2},{'Raw Gold':1},{}))
v7.setR('Gold Ingots',({'Raw Gold':2,'Coal':1},{},{'Gold Ingots':1},{}))
v4.G.update({'Gold Ore':'Mines','Raw Gold':'Mines','Gold Ingots':'Manufactures'})
L15.update({'Gold Ore':13,'Raw Gold':12,'Gold Ingots':12})
PRECIOUS={'Gold Ore':2,'Raw Gold':2,'Gold Ingots':2,'Silver':2}
def full_prices():
    # Silver exception: Lead from split with Silver at half its value share; Silver from full share x2
    f=0.52
    v7.setR('Lead',({'Silver-Lead Ore':16,'Coal':4,'Limestone':4},{},{'Lead':4,'Silver':1},{'Lead':1,'Silver':4*f/(1-f)}))
    Pfull,_=v4.prices()
    v7.setR('Lead',({'Silver-Lead Ore':16,'Coal':4,'Limestone':4},{},{'Lead':4,'Silver':1},{'Lead':1,'Silver':4*(f/2)/(1-f/2)}))
    P,_=v4.prices()
    P['Silver']=Pfull['Silver']
    for g,x in PRECIOUS.items(): P[g]*=x
    return P
# production bands (trains per season) and 20 reference cars per train-season
BAND={'Fast':4,'Medium':2,'Slow':4/3,'Seasonal':1,'Very slow':2/3}
MAIN={  # industry: (main output, band)
 'Logging Camp':('Logs','Fast'),'Pumping Station':('Water','Fast'),'Seed House':('Seeds','Fast'),'Limestone Quarry':('Limestone','Fast'),
 'Iron Mine':('Iron Ore','Fast'),'Copper Mine':('Copper Ore','Fast'),'Silver-Lead Mine':('Silver-Lead Ore','Fast'),'Coal Mine':('Coal','Fast'),
 'Gold Mine':('Gold Ore','Fast'),'Oil Field':('Crude Oil','Fast'),
 'Sawmill':('Lumber','Medium'),'Paper Mill':('Paper','Medium'),'Charcoal Kiln':('Charcoal','Medium'),'Smelter: Pig Iron':('Pig Iron','Medium'),
 'Foundry: Steel':('Steel Billet','Medium'),'Metalworks: Tools':('Tools','Medium'),'Metalworks: Pipes':('Iron Pipes','Medium'),'Metalworks: Rails':('Rails','Medium'),
 'Foundry: Minecarts':('Minecarts','Medium'),'Stamp Mill: Raw Copper':('Raw Copper','Medium'),'Smelter: Copper Ingots':('Copper Ingots','Medium'),
 'Metalworks: Copper Sheets':('Copper Sheets','Medium'),'Smelter: Lead and Silver':('Lead','Medium'),'Stamp Mill: Raw Gold':('Raw Gold','Medium'),
 'Smelter: Gold Ingots':('Gold Ingots','Medium'),'Machine Shop':('Machinery','Medium'),'Brickyard':('Bricks','Medium'),
 'Refinery':('Kerosene','Slow'),'Printing House':('Books','Slow'),'Cannery':('Canned Meat','Slow'),'Brewery':('Beer','Slow'),'Distillery':('Whiskey','Slow'),
 'Soap Works':('Soap','Slow'),'Cannery: Fruit':('Canned Fruit','Slow'),
 'Grain Farm':('Grain','Seasonal'),'Orchard':('Fruit','Seasonal'),'Hop Farm':('Hops','Seasonal'),'Dairy: Milk':('Milk','Seasonal'),'Dairy: Cheese':('Cheese','Seasonal'),
 'Chicken Farm':('Eggs','Seasonal'),'Hog Farm':('Hogs','Seasonal'),'Cattle Ranch':('Cattle','Very slow')}
def recipe_for(good):
    for i,s,o,sh in R:
        if good in o: return i,s,o
    return None
def table():
    rows=[]
    for ind,(g,b) in MAIN.items():
        t=L15.get(g,12)*20*BAND[b]
        r=recipe_for(g); dem={}
        if r:
            i,s,o=r; per=o[g]*W.get(g,1)
            for k,n in i.items(): dem[k]=n*W.get(k,1)/per*t
        rows.append((ind,g,b,t,dem))
    return rows
if __name__=='__main__':
    P=full_prices()
    import json; json.dump(P,open('prices_v8.json','w'),indent=0)
    out={ind:(g,t) for ind,g,b,t,d in table()}
    supplier={g:t for ind,(g,t) in out.items()}
    for ind,g,b,t,dem in table():
        feed=', '.join(f"{k} {v:.0f} t ({v/supplier[k]:.2f} of a {k} producer)" if k in supplier else f"{k} {v:.0f} t" for k,v in dem.items())
        print(f"{ind:26s} {g:14s} {b:9s} {t:6.0f} t/season  ${P.get(g,0):5.0f}/t | {feed}")
