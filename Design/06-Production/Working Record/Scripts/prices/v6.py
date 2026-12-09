import v5, v4
from v4 import *
R=v4.R
for j,r in enumerate(R):
    if 'Grain' in r[2] and 'Hay Bales' in r[2]: R[j]=({'Seeds':1,'Water':4},{},{'Grain':2,'Hay Bales':2},{'Grain':2,'Hay Bales':1})
    if 'Kerosene' in r[2]: R[j]=({'Crude Oil':33,'Coal':3},{'Iron Pipes':0.3},{'Kerosene':25,'Gasoline':4,'Lubricating Oil':1},{'Kerosene':1,'Gasoline':1,'Lubricating Oil':3})
v4.G.update({'Gasoline':'Manufactures','Lubricating Oil':'Manufactures'})
v4.L15.update({'Gasoline':10.0,'Lubricating Oil':11.0})
if __name__=='__main__':
    P,_=prices()
    for g in ['Crude Oil','Kerosene','Gasoline','Lubricating Oil','Grain','Hay Bales','Cattle','Chickens','Eggs','Hogs','Milk','Cheese','Canned Meat','Tools']:
        print(f"{g:16s} ${P[g]:5.0f}/t ${P[g]*L15.get(g,0):6.0f}/car")
    for n,r,s,c,t in checks(P):
        if 'Kerosene' in n or 'Grain' in n: print(n, round(r,2), round(s,2), c and round(c,2))
    print('Canned Meat paths', round(4.95*P['Cattle']), round(5*P['Chickens']), round(3.5*P['Hogs']))
