import sys
M=float(sys.argv[1]) if len(sys.argv)>1 else 1.25
# lot weight (t) per unit
W={'Logs':2,'Cordwood':1,'Water':1,'Seeds':None,'Lumber':1,'Timber':1,'Paper':0.75,'Books':0.75,'Iron Ore':1,'Copper Ore':1,'Gold Ore':1,
'Coal':1,'Fuel Coal':1,'Pig Iron':1,'Raw Copper':1,'Copper Ingots':1,'Copper Sheets':1,'Steel Billet':1,'Steel Beams':2,'Rails':1.5,'Iron Pipes':1,
'Minecarts':None,'Tools':1,'Crude Oil':0.85,'Kerosene':0.80,'Stagecoach':1.13,'Automobile':0.54,'Grain':1,'Hay Bales':0.65,'Hops':0.8,'Fruit':0.75,
'Eggs':1,'Canned Meat':0.75,'Cattle':0.45,'Chickens':1.0,'Milk':1,'Beer':1,'Cheese':0.75,'Raw Gold':1,'Gold Ingots':1}
cur={'Logs':10,'Cordwood':10,'Water':10,'Seeds':10,'Lumber':30,'Timber':30,'Paper':38,'Books':85,'Iron Ore':30,'Copper Ore':39,'Gold Ore':820,'Coal':30,'Fuel Coal':10,
'Pig Iron':51,'Copper Ingots':192,'Raw Copper':147,'Copper Sheets':250,'Steel Billet':66,'Steel Beams':132,'Rails':131,'Iron Pipes':51,'Minecarts':87,'Tools':113,
'Crude Oil':33,'Kerosene':118,'Stagecoach':1200,'Automobile':2800,'Grain':39,'Hay Bales':25,'Hops':41,'Fruit':50,'Eggs':87,'Canned Meat':110,'Cattle':87,'Chickens':66,
'Milk':113,'Beer':113,'Cheese':110,'Raw Gold':3900,'Gold Ingots':8200}
P={'Logs':10,'Cordwood':10,'Water':10,'Seeds':10}   # anchors per unit
R=[({'Logs':1},{'Lumber':1,'Timber':1}),({'Cordwood':2},{'Paper':1}),({'Seeds':1,'Water':1},{'Grain':1,'Hay Bales':1}),
({'Seeds':1,'Water':1},{'Fruit':1}),({'Seeds':1,'Water':1,'Lumber':1},{'Hops':1}),({'Paper':2,'Lumber':1,'Pig Iron':1},{'Books':1}),
({'Lumber':1,'Timber':1},{'Iron Ore':1}),({'Lumber':1,'Timber':1},{'Copper Ore':1}),({'Iron Ore':2,'Cordwood':1},{'Pig Iron':1}),
({'Lumber':2,'Pig Iron':1},{'Minecarts':1}),({'Hay Bales':3,'Grain':1,'Water':2},{'Cattle':1}),
({'Lumber':1,'Cattle':1,'Minecarts':1},{'Coal':2}),   # Fuel Coal kept as fixed-price fuel
({'Pig Iron':4,'Coal':1},{'Steel Beams':1,'Steel Billet':1}),({'Steel Billet':1,'Lumber':1},{'Tools':1}),({'Steel Billet':1,'Timber':1},{'Rails':1}),
({'Pig Iron':1,'Coal':1},{'Iron Pipes':1}),({'Copper Ore':4,'Cordwood':1,'Steel Billet':1},{'Raw Copper':1}),({'Raw Copper':2,'Coal':1},{'Copper Ingots':1}),
({'Copper Ingots':2,'Coal':1},{'Copper Sheets':1}),({'Iron Pipes':1,'Steel Beams':1,'Tools':1},{'Crude Oil':1}),
({'Crude Oil':1,'Iron Pipes':1,'Coal':1},{'Kerosene':1}),({'Timber':1,'Pig Iron':1,'Tools':1},{'Stagecoach':1}),
({'Iron Pipes':1,'Pig Iron':1,'Tools':1,'Kerosene':1},{'Automobile':1}),({'Hay Bales':6,'Grain':2,'Water':4},{'Milk':2,'Cheese':1}),
({'Grain':2,'Water':1},{'Chickens':1,'Eggs':1}),({'Cattle':1,'Pig Iron':1,'Water':1},{'Canned Meat':1}),({'Hops':1,'Grain':1,'Water':3},{'Beer':1}),
({'Tools':1,'Rails':1,'Minecarts':1,'Timber':1,'Coal':1},{'Gold Ore':1}),({'Gold Ore':4,'Coal':1,'Water':2,'Copper Sheets':1},{'Raw Gold':1}),
({'Raw Gold':2,'Coal':1},{'Gold Ingots':1})]
done=False
while not done:
    done=True
    for i,o in R:
        if all(k in P for k in o): continue
        if not all(k in P for k in i): done=False; continue
        v=M*sum(P[k]*n for k,n in i.items())
        # split by weight (units with no weight count as 1 t)
        wt={k:n*(W[k] or 1) for k,n in o.items()}; tw=sum(wt.values())
        for k,n in o.items(): P[k]=v*wt[k]/tw/n
        done=False
P['Fuel Coal']=10
order=['Logs','Cordwood','Water','Seeds','Lumber','Timber','Grain','Hay Bales','Fruit','Hops','Paper','Iron Ore','Copper Ore','Pig Iron','Minecarts','Cattle','Coal',
'Steel Billet','Steel Beams','Tools','Rails','Iron Pipes','Books','Raw Copper','Copper Ingots','Copper Sheets','Crude Oil','Kerosene','Chickens','Eggs','Milk','Cheese',
'Canned Meat','Beer','Stagecoach','Automobile','Gold Ore','Raw Gold','Gold Ingots']
for k in order:
    w=W[k]; pt=f"{P[k]/w:9.0f}" if w else "        -"; ct=f"{cur[k]/w:7.0f}" if w else "      -"
    print(f"{k:14s} unit ${P[k]:10.0f}  per t ${pt}   now/unit ${cur[k]:6}  now/t {ct}  x{P[k]/cur[k]:6.2f}")
