import math
W={'Lumber':1,'Cordwood':1,'Billet':1,'Beams':2,'Rails':1.5,'Pipes':1,'Minecarts':1,'CuSheets':2.25,'Logs':2}
names=list(W)
flat={5:[4,4,4,2,2,4,4,2,3],8:[6,6,6,2,4,6,6,2,4],10:[8,8,8,4,6,8,8,4,5],15:[12,10,12,6,8,12,12,6,7],20:[14,12,18,8,12,14,14,8,7]}
flatw={5:6.3,8:10.3,10:12.7,15:18.5,20:24.3}
budget={'S':65,'M':160,'L':260,'XL':390}
def hand(w): return 15+3*max(0,w-1)
def steam(w): return {1:14.25,1.5:14.4,2:14.5,2.25:14.55}[w]
T={'H1':(2,1,hand),'H2':(2,2,hand),'H3':(4,2,hand),'S1':(4,2,steam),'S2':(4,3,steam)}
def t(units,w,tier,cars):
    cr,per,cyc=T[tier]; return math.ceil(units/per)*cyc(w)*math.ceil(cars/cr)/60
for e in budget:
    print('\n',e,budget[e],'t')
    for c in flat:
        n=round(budget[e]/flatw[c])
        if n<2: continue
        lum=n*flat[c][0]; mx=n*max(flat[c])
        line=f"  {n:>2} x {c:>2} t  lumber units {lum:>3} (max {mx:>3}) |"
        for tier in T:
            ts=[t(u,W[nm],tier,n) for nm,u in zip(names,flat[c])]
            line+=f" {tier} {min(ts):.1f}-{max(ts):.1f}"
        print(line)
