# 2026-12-03: every count rounds down (round-down rule); earlier versions rounded Grain, Coal, Pig Iron and Logs to nearest
import math, numpy as np
T=0.9072; CF=0.02832; SF=0.0929
# wall adder regression on 1923 D&RG flats and gondolas (tons, length over sills, side inches, weight)
P=[(20,30,0,14700),(15,26.75,0,13600),(10,26.75,0,13600),(25,34,0,15400),(20,34,0,16200),(15,27,36,15400),(20,30,30,16900),(20,30,30,16800),(25,32,40,20700),(25,32,40,19400),(25,32,50,19300),(25,32,40,19000)]
X=np.array([[1,t,L,h] for t,L,h,w in P]); y=np.array([w for *_,w in P]); c=np.linalg.lstsq(X,y,rcond=None)[0]
print('1923 fit: lb per inch of side =',round(c[3],1),'| per ton',round(c[1]),'| per ft',round(c[2]))
print('pair: 20-ton 30 ft gondola (30 in) 16,900 vs flat 14,700 ->',round(2200/30,1),'lb/in')
def gw(t,L,h): return round((1630+570*t+100*L+70*(min(h,40)-30))/50)*50
for n,t,L,h in [('low 5',5,17,14),('med 5',5,14,24),('low 8',8,23.58,16),('low 10',10,22,16),('med 10',10,26,26),('high 10',10,26,40),('high 15',15,27,36),('med 20',20,30,30),('SV gon 20',20,27.5,36),('EBT high 7',7,14,40)]: print(' ',n,gw(t,L,h),end=';')
print()
# ---- goods: name:(car type, lot t, lot m3 or None, even?)
ev=lambda x: int(x)//2*2
def cnt(cap,vol,lot,lv,even,rnd='floor'):
    n=cap/lot if lv is None or vol is None else min(cap/lot, vol/lv)
    n=n+1e-6
    return ev(n) if even else (int(n) if rnd=='floor' else int(n+0.5))
box={'Paper':(.75,None,0),'Books':(.75,None,1),'Raw Copper':(1,None,0),'Cu Sheets (box)':(1,None,1),'Tools':(1,None,1),'Seeds':(.3,2.9,1),'Grain':(1,None,0),'Hay':(.65,3.2,1),'Hops':(.8,3.2,1),'Fruit':(.75,None,1),'Canned Meat':(.75,None,1)}
reef={'Eggs':(1,2.9,1),'Milk':(1,2.4,1),'Beer':(1,None,0),'Cheese':(.75,None,1)}
flat={'Lumber':(1,1.75,1),'Timber':(1,1.6,1),'Cordwood':(1,2.0,1),'Steel Billet':(1,None,1),'Steel Beams':(2,None,1),'Rails':(1.5,None,1),'Iron Pipes':(1,1.6,1),'Minecarts':(1.1,1.68,1),'Cu Sheets (flat)':(2.25,None,1)}
price={'Paper':38,'Books':110,'Raw Copper':147,'Cu Sheets (box)':250,'Tools':113,'Seeds':10,'Grain':39,'Hay':25,'Hops':53,'Fruit':38,'Canned Meat':110,'Eggs':87,'Milk':87,'Beer':113,'Cheese':65,'Lumber':30,'Timber':30,'Cordwood':10,'Steel Billet':66,'Steel Beams':132,'Rails':170,'Iron Pipes':51,'Minecarts':87,'Cu Sheets (flat)':562.5,'Iron Ore':30,'Coal':30,'Pig Iron':51,'Cattle':113,'Logs':10}
# cars: name, type, short tons, volume m3 (box/reefer/gondola) or deck m2 (flat) or floor m2 (stock), wall
cars=[
('Box 5 (plantation, est.)','box',5,550*CF),('Box 8 D&RG','box',8,820*CF),('Box 10 D&RG 24 ft','box',10,923*CF),('Box 10 St. Charles','box',10,860*CF),('SV box 10 (23 ft 8)','box',10,932*CF),('SV box 12','box',12,928*CF),('SV box 14','box',14,928*CF),('SV box 15 (26 ft 7)','box',15,1085*CF),('SV box 15 (29 ft 7)','box',15,29.6*7.5*6.5*CF),('Box 20 D&RG','box',20,1193*CF),('SV box 20 (35 ft 8)','box',20,1828*CF),('Box 25 AC&F','box',25,1267*CF),
('Reefer 10','reef',10,725*CF),('SV reefer 15','reef',15,886*CF),('Reefer 20','reef',20,1031*CF),
('Flat 5','flat',5,113*SF),('Flat 8','flat',8,182*SF),('Flat 10 (26 ft 9)','flat',10,199*SF),('Flat 15 (26 ft 9)','flat',15,199*SF),('Flat 20','flat',20,224*SF),('SV lumber 27 ft 12 t','flat',12,182*SF),('SV lumber 27 ft 15 t','flat',15,189*SF),('SV wood/lumber 30 ft 14 t','flat',14,210*SF),('SV lumber 30 ft 15 t','flat',15,210*SF),('SV lumber 30 ft 20 t','flat',20,225*SF),('SV lumber 34 ft 12 t','flat',12,252*SF),('SV lumber 35 ft 14 t','flat',14,262*SF),('SV lumber 35 ft 15 t','flat',15,262*SF),('SV lumber 36 ft 20 t','flat',20,279*SF),
('Gondola low 5','gon',5,130*CF,'low'),('Gondola med 5','gon',5,175*CF,'med'),('EBT high 7','gon',7,280*CF,'high'),('Gondola low 8','gon',8,210*CF,'low'),('Gondola low 10 (est.)','gon',10,185*CF,'low'),('Gondola med 10','gon',10,380*CF,'med'),('Gondola high 10','gon',10,580*CF,'high'),('Gondola high 15','gon',15,550*CF,'high'),('Gondola med 20','gon',20,486*CF,'med'),('SV gondola 20','gon',20,598*CF,'high'),('Gondola high 25','gon',25,710*CF,'high'),('Gondola high 25 (1923, 875 cu ft)','gon',25,875*CF,'high'),
('EBT drop-bottom 7.5','db',7.5,275*CF),('Drop-bottom 20 DSP&P','db',20,540*CF),('Drop-bottom 25','db',25,710*CF),('Drop-bottom 25 racks','db',25,890*CF),
('Stock 10 DSP&P','stock',10,172*SF),('SV stock 10/12/14','stock',12,180*SF),('Stock 25','stock',25,212.7*SF),
('Carter log 8','log',8,0),('SV log 12 t','log',12,0),('SV log 14 t','log',14,0),('SV log 15 t','log',15,0),('Log 35 EBT','log',35,0)]
ORE,COAL=0.91,0.69; MET={'low':.9,'med':.7,'high':.4}
out={}
for c in cars:
    n,ty,tn,v=c[:4]; cap=tn*T; r={}
    if ty=='box':
        for g,(lot,lv,e) in box.items():
            if tn==5 and g in ('Paper','Books','Raw Copper','Cu Sheets (box)','Tools','Canned Meat'): continue
            r[g]=cnt(cap,v,lot,lv,e,'floor')
    if ty=='reef':
        for g,(lot,lv,e) in reef.items(): r[g]=cnt(cap,v,lot,lv,e)
    if ty=='flat':
        for g,(lot,lv,e) in flat.items(): r[g]=cnt(cap,v*1.2,lot,lv,e)
        r['Logs']=min(7,int(cap/2+1e-6))
    if ty=='log': r['Logs']=min(7,int(cap/2+1e-6))
    if ty in('gon','db'):
        r['Iron Ore']=int(min(cap,v*ORE)+1e-6); r['Coal']=int(min(cap,v*COAL)+1e-6)
        if ty=='gon': r['Pig Iron']=int(cap*MET[c[4]]+1e-6)
    if ty=='stock': r['Cattle']=int(v/1.36)
    out[n]=(ty,tn,r)
import json; json.dump(out,open('out.json','w'))
def show(names,goods):
    print('car | '+' | '.join(goods))
    for n in names:
        ty,tn,r=out[n]; print(n,'|',' | '.join(str(r.get(g,'–')) for g in goods))
show([c[0] for c in cars if c[1]=='box'],['Paper','Tools','Grain','Seeds','Hay','Hops','Fruit'])
show([c[0] for c in cars if c[1]=='reef'],list(reef))
show([c[0] for c in cars if c[1]=='flat'],['Lumber','Cordwood','Steel Billet','Steel Beams','Rails','Iron Pipes','Minecarts','Cu Sheets (flat)','Logs'])
show([c[0] for c in cars if c[1] in('gon','db')],['Iron Ore','Coal','Pig Iron'])
show([c[0] for c in cars if c[1] in('stock','log')],['Cattle','Logs'])
