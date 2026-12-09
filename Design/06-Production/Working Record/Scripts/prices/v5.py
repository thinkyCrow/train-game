import v4
from v4 import *
R=v4.R
def rep(outkey,new):
    for j,r in enumerate(R):
        if outkey in r[2]: R[j]=new; return
    R.append(new)
# ranches and feed (sourced drafts / estimates)
rep('Cattle',({'Grain':9,'Hay Bales':5,'Water':5},{},{'Cattle':11},{}))          # 11 head = 4.95 t
rep('Chickens',({'Grain':16,'Water':4},{},{'Eggs':3,'Chickens':1},{'Eggs':1.6,'Chickens':1}))
rep('Milk',({'Hay Bales':7,'Grain':3,'Water':2},{},{'Milk':5},{}))
R.append(({'Milk':10},{},{'Cheese':1},{}))
R.append(({'Grain':5,'Water':1},{},{'Hogs':1},{}))
v4.G.update({'Hogs':'Animals'}); v4.L15.update({'Hogs':5.4})
P,C=prices()
for g in ['Grain','Hay Bales','Cattle','Hogs','Chickens','Eggs','Milk','Cheese','Canned Meat','Beer']:
    print(f"{g:12s} ${P[g]:5.0f}/t ${P[g]*L15.get(g,0):6.0f}/car")
print('Canned Meat batch input: cattle path $',round(4.95*P['Cattle']),' chicken path $',round(5*P['Chickens']),' hog path $',round(5*P['Hogs']))
for n,r,s,c,t in checks(P):
    if any(k in n for k in ['Cattle','Egg','Milk','Cheese','Canned','Hogs','Grain']):
        print(f"{n:20s} rec {r:4.2f} step {s:5.2f} car {c if c is None else round(c,2)} t-in/t-out {t:4.2f}")
