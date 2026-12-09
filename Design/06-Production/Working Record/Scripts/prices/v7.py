import v6, v4
from v4 import *
R=v4.R
def setR(outkey,new):
    for j,r in enumerate(R):
        if outkey in r[2]: R[j]=new; return
    R.append(new)
setR('Beer',({'Grain':1,'Water':2},{'Hops':0.05},{'Beer':2},{}))            # mostly water; ~0.5 t grain per t beer (real ~0.2)
setR('Whiskey',({'Grain':5,'Water':3,'Coal':1},{},{'Whiskey':3},{}))        # IRS: ~4.3 proof gal per bushel -> ~0.6 t per t grain
setR('Lead',({'Silver-Lead Ore':16,'Coal':4,'Limestone':4},{},{'Lead':4,'Silver':1},{'Lead':1,'Silver':20}))
setR('Machinery',({'Steel Billet':2,'Pig Iron':2,'Coal':1},{'Tools':0.2},{'Machinery':3},{}))
setR('Bricks',({'Coal':1},{},{'Bricks':7},{}))                              # ~23 t coal + 13 cords per 100,000 brick (Wis.)
setR('Soap',({'Tallow':2,'Cordwood':1},{},{'Soap':3},{}))                   # estimate
setR('Canned Fruit',({'Fruit':4,'Water':1},{'Pig Iron':0.3},{'Canned Fruit':4},{}))
setR('Tallow',({'Cattle':33,'Water':3},{'Pig Iron':0.9},{'Canned Meat':9,'Bone Meal':1,'Tallow':1},{'Canned Meat':1,'Bone Meal':0.3,'Tallow':0.6}))
v4.GROUND['Silver-Lead Ore']={'Timber':1}
v4.G.update({'Whiskey':'Manufactures','Lead':'Manufactures','Silver':'Manufactures','Machinery':'Manufactures','Bricks':'Manufactures',
 'Soap':'Manufactures','Canned Fruit':'Manufactures','Bone Meal':'Animals','Tallow':'Animals','Silver-Lead Ore':'Mines'})
v4.L15.update({'Whiskey':13,'Lead':13,'Silver':12,'Machinery':12,'Bricks':13,'Soap':13.5,'Canned Fruit':13.5,'Bone Meal':12,'Tallow':10.6,'Silver-Lead Ore':13})
if __name__=='__main__':
    P,_=prices()
    for g in ['Beer','Grain','Whiskey','Silver-Lead Ore','Lead','Silver','Machinery','Bricks','Tallow','Soap','Bone Meal','Fruit','Canned Fruit','Canned Meat','Paper','Lumber']:
        print(f"{g:16s} ${P[g]:6.0f}/t ${P[g]*L15.get(g,0):7.0f}/car")
    for n,r,s,c,t in checks(P):
        if any(k in n for k in ['Beer','Whiskey','Lead','Machinery','Bricks','Soap','Canned']):
            print(f"{n:30s} rec {r:4.2f} step {s:5.2f} car {c and round(c,2)}")

# --- fixes after first run ---
def fix():
    for j,r in enumerate(R):
        if 'Bricks' in r[2]: R.pop(j); break
    v4.GROUND['Bricks']={'Coal':1.4}                      # Brickyard as an anchored producer: $10 clay + kiln fuel (1 Coal per 7 t -> 1.4 per 10)
    setR('Lead',({'Silver-Lead Ore':16,'Coal':4,'Limestone':4},{},{'Lead':4},{}))   # Silver on a precious-metal anchor, outside the model
    setR('Soap',({'Tallow':2,'Cordwood':1},{},{'Soap':2},{}))
    setR('Tallow',({'Cattle':33,'Water':3},{'Pig Iron':0.9},{'Canned Meat':9,'Bone Meal':1,'Tallow':1},{'Canned Meat':1,'Bone Meal':0.3,'Tallow':0.35}))
