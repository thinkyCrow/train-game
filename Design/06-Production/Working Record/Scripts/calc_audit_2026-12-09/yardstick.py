"""Audit check (2026-12-09): crane cycles, tier throughputs and loading-yardstick fills, from the rules in Mechanics E2b
and Progression and Economy. Prints the unrounded figures. Writes nothing."""
import math
hu=lambda x,d=1: math.floor(round(x*10**d,6)+0.5)/10**d
def speed(load_t, rating=5.0):
    pct=load_t/rating*100
    return (172.4-49.7*math.tan(math.radians(0.973*(pct-39.5))))/100
def cycle(load_t,k): return k*(7.78+9.84/speed(load_t))
KH,KS=1.066,0.924
print('anchor 2.9 t:',round(cycle(2.9,KH),3),round(cycle(2.9,KS),3))
tiers={'H1':(2,1),'H2':(2,2),'H3':(3,2),'H4':(4,2),'H5':(4,3)}
TP={}
for t,(n,l) in tiers.items():
    h=n*l*60/cycle(l,KH); s=n*l*60/cycle(l,KS); TP[t]=(h,s)
    print(t,'cycle %.3f / %.3f s'%(cycle(l,KH),cycle(l,KS)),'throughput %.3f / %.3f'%(h,s),'->',hu(h),hu(s))
rows=[('1 starters',(69,128),'H1'),('1-2',(166,170),'H1'),('3-7',(219,219),'H2'),('8-11',(220,230),'H2'),('12-17',(367,367),'H3'),('18-27',(462,462),'H4'),('28',(522,522),'H4'),('29-30',(643,643),'H5')]
for name,(a,b),t in rows:
    g=[x*0.7*0.62 for x in (a,b)]
    fh=[x/TP[t][0] for x in g]; fs=[x/TP[t][1] for x in g]
    print(name,t,'goods %.2f-%.2f'%tuple(g),'hand %.3f-%.3f'%tuple(fh),'->',hu(fh[0]),hu(fh[1]),'| steam %.3f-%.3f'%tuple(fs),'->',hu(fs[0]),hu(fs[1]))
