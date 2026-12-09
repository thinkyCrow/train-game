# t per car at 10/15/20 class, main car type (from Rolling Stock load tables)
L={ 'Iron Ore':(9,13,15),'Coal':(9,10,11),'Pig Iron':(9,13,18),'Copper Ingots':(8,12,18),
 'Lumber':(8,12,14),'Timber':(8,12,14),'Cordwood':(8,10,12),'Steel Billet':(8,12,18),'Steel Beams':(8,12,16),'Rails':(9,12,18),'Iron Pipes':(8,12,14),
 'Paper':(9,13.5,18),'Tools':(8,12,18),'Grain':(9,13,17),'Hay Bales':(5.2,5.2,6.5),'Hops':(6.4,6.4,8),'Fruit':(9,13.5,18),
 'Eggs':(6,8,10),'Milk':(8,10,12),'Beer':(9,13,18),'Cheese':(9,13.5,18),
 'Cattle':(5.0,5.4,6.4),'Chickens':(6.2,6.8,7.9),'Water':(7.6,11.4,15.1),'Crude Oil':(6.4,11.3,14.5),'Kerosene':(6.1,10.6,13.6)}
for g,v in L.items(): print(f"{g:14s}"+"".join(f"{x:7.1f}" for x in v)+f"   20/10 {v[2]/v[0]:.2f}")
def conv(rin,rout):
    for c in range(3):
        s=" + ".join(f"{L[g][c]*n:.0f} {g}" for g,n in rin.items())+" -> "+" + ".join(f"{L[g][c]*n:.0f} {g}" for g,n in rout.items())
        print(["10","15","20"][c],s)
conv({'Iron Ore':2,'Cordwood':1},{'Pig Iron':1})
conv({'Hay Bales':3,'Grain':1,'Water':1},{'Cattle':1})
conv({'Pig Iron':2,'Coal':1},{'Steel Billet':1})
