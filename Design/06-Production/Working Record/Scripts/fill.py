import math
W={'Lumber':1,'Cordwood':1,'Billet':1,'Beams':2,'Rails':1.5,'Pipes':1,'Minecarts':1,'CuSheets':2.25,'Logs':2}
names=list(W)
flat={5:[4,4,4,2,2,4,4,2,3],8:[6,6,6,2,4,6,6,2,4],10:[8,8,8,4,6,8,8,4,5],15:[12,10,12,6,8,12,12,6,7],20:[14,12,18,8,12,14,14,8,7]}
# covered cars: max crane units (1 t or lighter) excluding poured grain; min
box={5:(4,6),8:(6,9),10:(8,12),15:(8,18),20:(10,24),25:(10,30)}
reef={10:(6,12),15:(8,18),20:(10,24)}
def hand(w): return 15+3*0.25*max(0,(w-1)/0.25)
def steam(w): return {1:14.25,1.5:14.4,2:14.5,2.25:14.55}[w]
tiers={'H1':(2,1,hand),'H2':(2,2,hand),'H3':(4,2,hand),'S1':(4,2,steam),'S2':(4,3,steam)}
def car(units,per,cyc,w): return math.ceil(units/per)*cyc(w)
for t,(cr,per,cyc) in tiers.items():
    rounds=math.ceil(10/cr)
    print('\n',t,'cranes',cr,'per lift',per,'rounds',rounds)
    for c in (5,8,10,15,20,25):
        row=[]
        if c in flat:
            ts=[(car(u,per,cyc,W[n]),n,u) for n,u in zip(names,flat[c])]
            lo=min(ts);hi=max(ts)
            row.append(f"flat {lo[0]*rounds/60:.1f}-{hi[0]*rounds/60:.1f} min (car {lo[0]:.0f}s {lo[1]} {lo[2]} / {hi[0]:.0f}s {hi[1]} {hi[2]})")
        b=box[c]; row.append(f"box {car(b[0],per,cyc,1)*rounds/60:.1f}-{car(b[1],per,cyc,1)*rounds/60:.1f}")
        if c in reef:
            r=reef[c]; row.append(f"reefer {car(r[0],per,cyc,1)*rounds/60:.1f}-{car(r[1],per,cyc,1)*rounds/60:.1f}")
        print(f"  {c:>2} t: "+' | '.join(row))
    print('  log 35 EBT 7 logs:',f"{car(7,per,cyc,2)*rounds/60:.1f}")
