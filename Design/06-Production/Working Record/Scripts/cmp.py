import math
W={'Lumber':1,'Cordwood':1,'Billet':1,'Beams':2,'Rails':1.5,'Pipes':1,'Minecarts':1,'CuSheets':2.25,'Logs':2}
names=list(W)
flat={5:[4,4,4,2,2,4,4,2,3],8:[6,6,6,2,4,6,6,2,4],10:[8,8,8,4,6,8,8,4,5],15:[12,10,12,6,8,12,12,6,7],20:[14,12,18,8,12,14,14,8,7]}
def flatcls(L): return 5 if L==1 else 8 if L==2 else 10 if L<=4 else 15 if L<=7 else 20
def boxmax(L): return 6 if L<=2 else 12 if L<=9 else 16 if L==10 else 24 if L<=16 else 30
def hand_now(w): return 15+3*max(0,w-1)
def hand_w(w): return 15+10*max(0,w-1)
def steam(w): return {1:14.25,1.5:14.4,2:14.5,2.25:14.55}[w]
T={'H1':(2,1,'h'),'H2':(2,2,'h'),'H3':(4,2,'h'),'S1':(4,2,'s'),'S2':(4,3,'s')}
def tier_now(L): return 'H1' if L<=5 else 'H2' if L<=12 else '3' if L<=21 else 'S2'
def tier_mv(L): return 'H1' if L<=5 else 'H2' if L<=10 else '3' if L<=19 else 'S2'
def train(units,w,t,hand):
    cr,per,k=T[t]; cyc=hand(w) if k=='h' else steam(w)
    return math.ceil(units/per)*cyc*math.ceil(10/cr)/60
def row(L,tier,hand):
    out=[]
    for t in (['H3','S1'] if tier=='3' else [tier]):
        ts=[(train(u,W[n],t,hand),n) for n,u in zip(names,flat[flatcls(L)])]
        heavy=max(x for x in ts if W[x[1]]>1); light=max(x for x in ts if W[x[1]]==1); lo=min(ts)
        out.append(f"{t}: flats {lo[0]:.1f}-{max(ts)[0]:.1f} (heavy goods max {heavy[0]:.1f} {heavy[1]}, 1 t goods max {light[0]:.1f}) box {train(boxmax(L),1,t,hand):.1f}")
    return ' || '.join(out)
for name,tf,hf in (('NOW',tier_now,hand_now),('OPT1 tiers moved',tier_mv,hand_now),('OPT3 weight',tier_now,hand_w),('BLEND',tier_mv,hand_w)):
    print('\n==',name)
    prev=None;start=1
    rows=[(L,row(L,tf(L),hf)) for L in range(1,31)]
    for i,(L,r) in enumerate(rows):
        if i+1==len(rows) or rows[i+1][1]!=r:
            print(f"L{start}-{L}: {r}"); start=L+1
print('\nhand cycle now / opt3:',[(w,hand_now(w),hand_w(w)) for w in (1,1.5,2,2.25)])
