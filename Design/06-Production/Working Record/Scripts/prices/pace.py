from cars import L
R={'Pig Iron':({'Iron Ore':2,'Cordwood':1},'Pig Iron'),'Billet':({'Pig Iron':2,'Coal':1},'Steel Billet'),
'Cattle Farm':({'Hay Bales':3,'Grain':1,'Water':1},'Cattle'),'Dairy (milk)':({'Hay Bales':3,'Grain':1,'Water':2},'Milk'),
'Brewery':({'Hops':1,'Grain':1,'Water':3},'Beer'),'Paper Mill':({'Cordwood':2},'Paper'),'Kerosene':({'Crude Oil':1,'Iron Pipes':1,'Coal':1},'Kerosene'),
'Chicken Farm (eggs)':({'Grain':2,'Water':1},'Eggs'),'Tools':({'Steel Billet':1,'Lumber':1},'Tools')}
for n,(i,o) in R.items():
    t=[sum(L[g][c]*k for g,k in i.items())/L[o][c] for c in range(3)]
    print(f"{n:20s} t in per t out: "+"  ".join(f"{x:.2f}" for x in t))
