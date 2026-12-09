"""Geared engines at 75% of boiler pressure (decided 2026-12-05, Engines and tenders chat).
Lima's rating rule (Railway and Locomotive Engineering, Mar 1906): mean pressure 75% of boiler pressure,
taken to include gear losses (Operation and physics, 2026-12-04: no separate gear-loss factor).
Rod engines stay on 0.85 x P. Geared TE = vault TE x 75/85.
Prints: tractive effort, hauling benchmarks (b2.bench, full Cole output), prices (Purchase Prices formula),
strongest engine per level and its fill time (loading yardstick)."""
import sys, os, statistics
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from new import E
from b2 import bench
K = 0.75/0.85
CM = {'S':300,'M':500,'L':800,'XL':1200}
def size(W): t=W/2204.6; return 'S' if t<30 else 'M' if t<45 else 'L' if t<=65 else 'XL'
r50 = lambda x: int(round(x/50.0))*50
rows=[]
for L,n,typ,old,e in E:
    e2=dict(e)
    if typ=='geared': e2['TE']=round(e['TE']*K)
    b85,lim85,_=bench(e,k=1.0); b75,lim75,_=bench(e2,k=1.0)
    rows.append((L,n,typ,e,e2,b85,b75,lim75))
print('== Geared tractive effort and benchmarks (1/2/4/6/start)')
for L,n,typ,e,e2,b85,b75,lim in rows:
    if typ!='geared': continue
    us=min(e2['TE'],0.25*e['Wd'])
    sz=size(e['W']); base=0.15*e['W']; mod=0.25*(us-0.206*e['W'])
    w=r50(base+mod); c=r50(base+mod+CM[sz])
    print(f"L{L:<2} {n:28} TE {e['TE']:6,} -> {e2['TE']:6,}  FoA {e['Wd']/e2['TE']:.2f}  {b85} -> {b75} ({lim})  usable {round(us):,} mod {r50(mod):+} wood ${w:,} coal ${c:,}")
# roster median of usable TE per lb (informational; the price formula keeps 0.206)
u=[min(e2['TE'],0.25*e['Wd'])/e['W'] for *_,e,e2,b85,b75,lim in [(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]) for r in rows]]
print('median usable TE per lb, 85% for all:',round(statistics.median([min(r[3]['TE'],0.25*r[3]['Wd'])/r[3]['W'] for r in rows]),3),
      ' geared at 75%:',round(statistics.median(u),3))
print('== Strongest engine by level (2% benchmark), yardstick fill by hand')
TP={1:8,2:8}; 
def tier(L): return 8 if L<3 else 16 if L<12 else 24 if L<18 else 32
best=None
for lev in range(1,31):
    avail=[r for r in rows if r[0]<=lev]
    if not avail: continue
    top=max(avail,key=lambda r:r[6][1])
    y=0.7*top[6][1]; g=0.62*y
    print(f"L{lev:<2} {top[1]:28} 2% {top[6][1]:4}  yard {y:5.0f}  goods {g:5.0f}  tier {tier(lev)} t/min  hand {g/tier(lev):4.1f} min  steam {0.9*g/tier(lev):4.1f}")
