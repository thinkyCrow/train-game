import descent_test as d
PICK=["Porter starter (1874)","Bell's Gap No. 1",'Eureka','C-19','K-27 (compound, as built)','K-36','Uintah Nos. 50/51','Shay A 18-ton','Shay B 36-ton','West Side Lumber Shay 70-3','Heisler 36-ton','Climax B 35-ton']
GR=[(2,6400),(4,6400),(6,6400),(7.5,5333)]   # longest descents: 32 km mountain map
for L,n,typ,o,e in d.E:
    if n not in PICK: continue
    row=[]
    for g,Lm in GR:
        h=d.run(e,n,g,Lm,'hand'); a=d.run(e,n,g,Lm,'air'); r=d.run(e,n,g,Lm,'air+ret')
        def s(z): return "stall" if z["stall"] else ("ok" if z["ok"] else f"X@{z['x']/1000:.1f}km")
        row.append(f"{g}%: H {'ok' if h['hold'] else 'X'} A {s(a)}({a['apps']},{a['pamin']:.0f}) R {s(r)}({r['apps']},{r['pamin']:.0f})")
    print(f"{n[:22]:22s} {h['ncars']:2d}c | "+" | ".join(row))
