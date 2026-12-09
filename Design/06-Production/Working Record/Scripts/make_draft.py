import json
rows=json.load(open('bench_new.json'))
caps={'Shay A':(14,20),'Shay B':(16,23),'West Side':(18,26),'Climax A':(10,14),'Climax B':(14,20),'Climax three':(15,22),'Heisler':(15,22),'Dunkirk':(12,17),'Gilbert':(12,17)}
def cap(n):
    for k,v in caps.items():
        if n.startswith(k): return v
out=["# Hauling and Speed Benchmarks – recalculated draft (2026-12-03)","",
"**Draft for the fold-in.** Recalculated for all 59 engines from the as-built figures in the Pending Decisions Log. It replaces the table in `03-Content/Hauling Benchmarks.md` at the fold-in. Scripts: `Scripts/bench.py`, `Scripts/b2.py`, `Scripts/new.py`, `Scripts/make_draft.py`.","",
"## Method","",
"- **Moving figure:** tonnes behind the engine kept moving at 5 mph on the grade (all engines, rod and geared).",
"- Pull = the least of: rated tractive effort × Cole's speed factor at 5 mph; 25% of weight on drivers (dry, unsanded rail); the boiler limit, 375 × horsepower ÷ mph.",
"- **Boiler basis (decided 2026-12-03): the full Cole output**, as Mechanics states for performance. The 2026-11-29 table had used half of it (50% for coal and dual-fuel engines, about 42% for wood-only), which held back 19 engines, nearly all geared. On full output no engine is boiler-limited at 5 mph.",
"- Drawbar pull = pull − 25 lb per short ton of weight on drivers (machine friction) − Davis rolling resistance of undriven engine wheels and the fully loaded tender − 20 lb per short ton per 1% of grade on engine and loaded tender.",
"- Tonnage = drawbar pull ÷ (20 × grade % + 8.89 lb per short ton). The 8.89 is the standard rolling resistance (Davis, plain bearings, 5 mph, a loaded four-axle car of about 14 t). **Capacity is stated in tonnes; no car count is involved.**",
"- **Start figure (flat, hidden):** (lesser of tractive effort and 25% of weight on drivers − 20 lb per short ton on engine and tender) ÷ 20 lb per short ton.",
"- **Loading yardstick:** yardstick train = 70% of the 2% figure; goods = 62% of that.",
"- **Speeds, rod engines:** practical = 1,100 ft/min piston speed, integrity = 1,600 ft/min. Geared engines: practical = the published cap, integrity = cap × 1.45. **Climax A (low gear 7.5:1, decided 2026-12-03):** 10 mph practical and 14 mph integrity from the piston-speed rule, which matches the sourced 8–12 mph working and 14 mph top. **Heislers:** sourced top speed about 15 mph (was 22).",
"- The method reproduces the 2026-11-29 table to within 1–3 t on the 36 old rows tested (on that table's half-output basis).","",
"| Level | Engine | Type | 1% | 2% | 4% | 6% | Start (hidden) | Limited by | Yardstick train | 2% in the old table | Practical / integrity mph |",
"|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    n=r['full']; c=cap(r['name'])
    sp=r['speed'].replace('/',' / ') if r['speed'] else (f"{c[0]} / {c[1]}" if c else '')
    old=r['old'][1] if r['old'] else '–'
    out.append(f"| {r['level']} | {r['name']} | {'Geared' if r['type']=='geared' else 'Rod'} | {n[0]:,} | {n[1]:,} | {n[2]:,} | {n[3]:,} | {n[4]:,} | {r['limit_full']} | {round(0.7*n[1])} t | {old} | {sp} |")
out+=["","## Inputs that are estimates","","Tender loaded weights use the tender table in the log (empty weight by record or by 9,500 lb + 6 lb per gallon, full water, full fuel; a cord of wood taken as 1.2 t). Coal loads for C-16, C-19, C-18, T-12 and the K-27 slope-back tender are estimates. Boilers for re-weighted engines are scaled from the old rows by weight. The Mountaineer is figured without its auxiliary tender, as before."]
open('/mnt/user-data/outputs/wr/Hauling Benchmarks - recalculated draft.md','w').write('\n'.join(out)+'\n')
print([l for l in out if 'Climax A' in l and l.startswith('| 27')])
