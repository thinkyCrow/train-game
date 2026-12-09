"""Descent check (Scripts/descent_test.py, unchanged model) for the geared engines at 75% (2026-12-05):
reference train = 70% of the 2% benchmark, longest 32 km mountain-map descents, air with retainers."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import descent_test as d
K=0.75/0.85
for L,n,typ,o,e in d.E:
    if typ!='geared': continue
    e2=dict(e); e2['TE']=round(e['TE']*K)
    out=[]
    for tag,ee in (('85',e),('75',e2)):
        r6=d.run(ee,n,6,6400,'air+ret'); r75=d.run(ee,n,7.5,5333,'air+ret')
        s=lambda z: 'stall' if z['stall'] else ('ok' if z['ok'] else f"X@{z['x']/1000:.1f}km")
        out.append(f"{tag}%: 6% {s(r6)} 7.5% {s(r75)}")
    print(f"{n:28} | "+" | ".join(out))
