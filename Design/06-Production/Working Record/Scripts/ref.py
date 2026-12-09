import math
W={'Lumber':1,'Cordwood':1,'Billet':1,'Beams':2,'Rails':1.5,'Pipes':1,'Minecarts':1,'CuSheets':2.25,'Logs':2}
names=list(W)
flat={5:[4,4,4,2,2,4,4,2,3],8:[6,6,6,2,4,6,6,2,4],10:[8,8,8,4,6,8,8,4,5],15:[12,10,12,6,8,12,12,6,7],20:[14,12,18,8,12,14,14,8,7]}
flatw={5:6.3,8:10.3,10:12.7,15:18.5,20:24.3}          # loaded t (two-step tare + rating)
boxu={5:6,10:12,20:24,25:30}; boxw={5:7.8,10:13.9,20:26.1,25:32.6}
budget={'S':65,'M':160,'L':260,'XL':390}
def eng(L): return 'S' if L<=2 else 'M' if L<=12 else 'L' if L<=27 else 'XL'
def fcls(L): return 5 if L==1 else 8 if L==2 else 10 if L<=4 else 15 if L<=7 else 20
def bcls(L): return 5 if L<=2 else 10 if L<=10 else 20 if L<=16 else 25
def hand_now(w): return 15+3*max(0,w-1)
def hand_w(w): return 15+10*max(0,w-1)
def steam(w): return {1:14.25,1.5:14.4,2:14.5,2.25:14.55}[w]
T={'H1':(2,1,'h'),'H2':(2,2,'h'),'H3':(4,2,'h'),'S1':(4,2,'s'),'S2':(4,3,'s')}
def tier_now(L): return 'H1' if L<=5 else 'H2' if L<=12 else '3' if L<=21 else 'S2'
def tier_mv(L): return 'H1' if L<=5 else 'H2' if L<=10 else '3' if L<=19 else 'S2'
def t(units,w,tier,hand,cars):
    cr,per,k=T[tier]; cyc=hand(w) if k=='h' else steam(w)
    return math.ceil(units/per)*cyc*math.ceil(cars/cr)/60
def row(L,tier,hand):
    e=eng(L); fc=fcls(L); bc=bcls(L); nf=round(budget[e]/flatw[fc]); nb=round(budget[e]/boxw[bc])
    out=[f"{e} eng, {nf}x{fc}t flats ({nf*flatw[fc]:.0f} t), {nb}x box {bc}"]
    for tr in (['H3','S1'] if tier=='3' else [tier]):
        ts=[t(u,W[n],tr,hand,nf) for n,u in zip(names,flat[fc])]
        hv=[t(u,W[n],tr,hand,nf) for n,u in zip(names,flat[fc]) if W[n]>1]
        out.append(f"{tr}: flats {min(ts):.1f}-{max(ts):.1f} heavy {min(hv):.1f}-{max(hv):.1f} box {t(boxu[bc],1,tr,hand,nb):.1f}")
    return ' | '.join(out)
for name,tf,hf in (('NOW',tier_now,hand_now),('OPT1',tier_mv,hand_now),('OPT3',tier_now,hand_w),('BLEND',tier_mv,hand_w)):
    print('\n==',name); rows=[(L,row(L,tf(L),hf)) for L in range(1,31)]; start=1
    for i,(L,r) in enumerate(rows):
        if i+1==len(rows) or rows[i+1][1]!=r: print(f"L{start}-{L}: {r}"); start=L+1
