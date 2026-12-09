import math
W={'Lumber':1,'Cordwood':1,'Billet':1,'Beams':2,'Rails':1.5,'Pipes':1,'Minecarts':1,'CuSheets':2.25,'Logs':2}
names=list(W)
flat={5:[4,4,4,2,2,4,4,2,3],8:[6,6,6,2,4,6,6,2,4],10:[8,8,8,4,6,8,8,4,5],15:[12,10,12,6,8,12,12,6,7],20:[14,12,18,8,12,14,14,8,7]}
flatw={5:6.3,8:10.3,10:12.7,15:18.5,20:24.3}
boxu={5:6,10:12,20:24,25:30}; boxw={5:7.8,10:13.9,20:26.1,25:32.6}
budget={'S':65,'M':160,'L':260,'XL':390}
def hand(w): return 15+3*max(0,w-1)
def hand12(w): return 12+3*max(0,w-1)
def steam(w): return {1:14.25,1.5:14.4,2:14.5,2.25:14.55}[w]
T={'H1':(2,1,hand),'H2':(3,1,hand12),'H3':(4,1,hand12),'H4':(4,2,hand),'S1':(4,2,steam),'S2':(4,3,steam)}
def t(units,w,tier,cars):
    cr,per,cyc=T[tier]; return math.ceil(units/per)*cyc(w)*math.ceil(cars/cr)/60
print('GRID heaviest flat train (range across car classes with >=3 cars), lightest in brackets')
for e in budget:
    line=f"{e:>2}:"
    for tier in T:
        mx=[];mn=[]
        for c in flat:
            n=round(budget[e]/flatw[c])
            if n<3 or n>30: continue
            ts=[t(u,W[nm],tier,n) for nm,u in zip(names,flat[c])]; mx.append(max(ts)); mn.append(min(ts))
        line+=f"  {tier} {min(mx):.1f}-{max(mx):.1f} [{min(mn):.1f}]"
    print(line)
def eng(L): return 'S' if L<=2 else 'M' if L<=12 else 'L' if L<=27 else 'XL'
def fcls(L): return 5 if L<=2 else 10 if L<=4 else 15 if L<=7 else 20
def bcls(L): return 5 if L<=2 else 10 if L<=10 else 20 if L<=16 else 25
def tier(L): return 'H1' if L<=2 else 'H2' if L<=5 else 'H3' if L<=12 else 'H4' if L<=21 else 'S2'
print('\nTIMELINE (H2 at L3, H3 at L6, H4/S1 at L13, S2 at L22)'); rows=[]
for L in range(1,31):
    e=eng(L);fc=fcls(L);bc=bcls(L);nf=round(budget[e]/flatw[fc]);nb=round(budget[e]/boxw[bc]);tr=tier(L)
    ts=[t(u,W[nm],tr,nf) for nm,u in zip(names,flat[fc])]
    r=f"{e} {nf}x{fc}t {tr}: flats {min(ts):.1f}-{max(ts):.1f} box({nb}x{bc}) {t(boxu[bc],1,tr,nb):.1f}"
    if tr=='H4':
        ts2=[t(u,W[nm],'S1',nf) for nm,u in zip(names,flat[fc])]; r+=f" | S1 {min(ts2):.1f}-{max(ts2):.1f}"
    rows.append((L,r))
s=1
for i,(L,r) in enumerate(rows):
    if i+1==len(rows) or rows[i+1][1]!=r: print(f"L{s}-{L}: {r}"); s=L+1
print('\nS engine 10x5t and 5x10t at new tiers:',[ (tr,round(max(t(u,W[nm],tr,10) for nm,u in zip(names,flat[5])),1), round(max(t(u,W[nm],tr,5) for nm,u in zip(names,flat[10])),1)) for tr in ('H1','H2','H3','H4')])
