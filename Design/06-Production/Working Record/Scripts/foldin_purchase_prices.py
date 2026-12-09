# Fold-in of engine prices, the tender table and car prices into 03-Content/Purchase Prices.md (2026-12-03).
# Run on the device from the Railroad Game folder.
import sys
P = '03-Content/Purchase Prices.md'
s = open(P, encoding='utf-8').read(); L = s.split('\n')
def find(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix): return i
    raise SystemExit('not found: '+prefix)
def table_end(i):
    while i < len(L) and L[i].startswith('|'): i += 1
    return i
def sub(i, a, b):
    assert a in L[i], (a, L[i][:200]); L[i] = L[i].replace(a, b)

# ---------- starters ----------
i = find('- **Starting kit:**')
L[i] = ("- **Starting kit:** the player starts with a **free engine and $2,000 starter cash**, and **no free cars** (decided 2026-11-29), so they pick their own path. "
        "**Starter choice (decided 2026-12-02):** any level 1 engine priced from 25% below the level 1 median up to the median ($4,988–6,650): **Bell's Gap No. 1** ($5,000, coal), ***Eureka*** ($5,250, wood), ***Bully Boy*** ($6,650, wood) or ***San Juan*** ($6,650, coal). "
        "The Porter 0-4-0ST, *Glenbrook* and *Mountaineer* are buyable from level 1; *Mountaineer* is the premium model of the period. If engine prices change, recheck the band edges (Bell's Gap is $12 inside; *Bully Boy* and *San Juan* sit on the median). Replaces the two-starter choice of 2026-11-28 (Porter 8-ton or Bell's Gap No. 1).")
i = find('  - **Engine prices include a default tender.**')
sub(i, '**Engine prices include a default tender.**', '**Engine prices include the paired tender** (tenders are paired with their matching engines, decided 2026-12-02; they can still be swapped at purchase or bought as spares).')
i = find('**Named tenders (decided direction):**')
sub(i, 'S up to 1,800 gal, M 2,000–2,800 gal, L 3,000–4,100 gal, XL 5,000 gal and up', 'S up to 1,400 gal, M 1,500–1,800 gal, L 2,500–4,000 gal, XL 5,000 gal and up (bands redrawn 2026-12-02 for the as-built tenders)')
sub(i, 'Figures user-sourced; most weights and dimensions are estimates.', "Water and fuel are as built, from the builders' catalogues and records where they exist (Baldwin 1885 and c. 1872, Brooks 1899); the rest are estimates. **Empty weight where there is no source (decided 2026-12-02): 9,500 lb + 6 lb per gallon**; the 1870s Baldwin tenders are anchored on *Glenbrook* (12,900 lb at 1,200 gal). **Length where the tank changed:** 13.3 ft + 1.6 ft per 1,000 gal over couplers, total wheelbase 0.71 × length (fitted to the earlier table). ~ = estimate.")

# ---------- tender table ----------
t = find('| Engine | Historical fuel | Size | Length over couplers'); te_ = table_end(t)
# name: (fuel, size, length, total wheelbase, empty, water gal, fuel text, note); None = keep the old cell
T = {
 "Bell's Gap No. 1": ('C','S',None,None,'~8,050 lb (3.7 t)',750,'1.35 t coal (estimate)',"750 gal from Baldwin's c. 1872 catalogue (same 11×16 six-coupled class); weight by the Glenbrook ratio"),
 "*Glenbrook*": ('W','S',None,None,'12,900 lb (5.85 t)',1200,'2.0 cords / 2.2 t coal','weight and water sourced'),
 "DSP&P No. 51": ('C','M','15\' 10"','11\' 3"','~22,600 lb (10.3 t)',1600,'4.54 t coal (5 short tons)','1,600 gal from the 1885 catalogue; weight derived from a later record (C&S 191)'),
 "C&C *Candelaria*": ('W','M',None,None,'~19,100 lb (8.7 t)',1600,'2.5 cords / 3.2 t coal','1,600 gal confirmed by the 1885 catalogue'),
 "ET&WNC *Watauga*": ('W','M','15\' 8"','11\' 1"','~18,500 lb (8.4 t)',1500,'2.0 cords','1885 catalogue (was 1,800 gal)'),
 "D&RG C-19": ('C','M','16\' 2"','11\' 6"','~20,300 lb (9.2 t)',1800,'5.0 t coal (estimate)','1885 catalogue, as built (the later 2,500 gal tender is not modelled)'),
 "Brooks U&N 2-6-0": ('C','S','15\' 6"','11\' 0"','~17,650 lb (8.0 t)',1358,'2.7 t coal (3 short tons)','sourced; now a coal engine'),
 "D&RG C-16": ('C','M','15\' 10"','11\' 3"','~19,100 lb (8.7 t)',1600,'4.54 t coal (estimate)','1885 catalogue, as built (the later 2,500 gal tender is not modelled)'),
 "C&C *Belleville*": ('W','M',None,None,'~19,100 lb (8.7 t)',1600,'2.5 cords / 3.2 t coal',''),
 "ET&WNC *Unaka*": ('W','M','15\' 8"','11\' 1"','~18,500 lb (8.4 t)',1500,'2.0 cords','1885 catalogue (was 2,200 gal)'),
 "SV Baldwin 10-26-E": ('W','M','16\' 2"','11\' 6"','~20,300 lb (9.2 t)',1800,'2.5 cords / 5.0 t coal','1885 catalogue (was 2,800 gal)'),
 "D&RG C-18": ('C','L','17\' 4"','12\' 4"','~24,500 lb (11.1 t)',2500,'5.4 t coal','estimate'),
 "Brooks B-4F": ('C','L','18\' 3"','13\' 0"','~27,200 lb (12.3 t)',3100,'6.35 t coal (7 short tons)','Brooks 1899 catalogue p. 111; 67,000 lb loaded'),
 "D&RG K-27": ('C','L','18\' 11"','13\' 5"','~30,500 lb (13.8 t)',3500,'7.71 t coal (estimate)','slope-back tender as built 1903; the later 4,100 gal rectangular tender is not modelled'),
 "White Pass No. 69": ('C','L',None,None,'~33,500 lb (15.2 t)',4000,'7.5 t coal','coal sourced'),
 "EBT No. 12": ('C','L',None,None,'~27,500 lb (12.5 t)',3000,'5.44 t coal (6 short tons)','sourced water and coal'),
 "SV No. 18": ('W','L',None,None,'~33,500 lb (15.2 t)',4000,'6.5 cords / 6.8 t coal',''),
 "SV No. 19": ('W','L','19\' 8"','14\' 0"','~33,500 lb (15.2 t)',4000,'6.0 cords / 6.4 t coal','water is an estimate (was 3,500 gal)'),
 "D&RGW K-36": ('C','XL',None,None,'39,800 lb (18.1 t)',5000,'8.16 t coal','~100,000 lb loaded'),
 "D&RGW K-37": ('C','XL',None,None,'46,000 lb (20.9 t)',6000,'8.16 t coal','ex-C-41 tender; ~114,000 lb loaded'),
 "D&RG T-12": ('C','M','15\' 10"','11\' 3"','~19,100 lb (8.7 t)',1600,'4.54 t coal (estimate)','1885 catalogue (was 2,500 gal)'),
 "D&RGW K-28": ('C','XL',None,None,'40,850 lb (18.5 t)',5000,'7.26 t coal','98,500 lb loaded'),
 "*Eureka*": ('W','S','15\' 3"','10\' 10"','~12,900 lb (5.85 t)',1200,'2.0 cords','1885 catalogue tank; weight as *Glenbrook* (same builder, year and tank)'),
 "*General Vallejo*": ('W/C','S','15\' 3"','10\' 10"','~12,900 lb (5.85 t)',1200,'2.0 cords / 2.5 t coal','estimate, figured as a Baldwin 8-18 C'),
 "DSP&P Cooke 2-6-0": ('C','M','15\' 10"','11\' 3"','~23,900 lb (10.8 t)',1600,'5.44 t coal (6 short tons)','sourced (one source); weight derived from a later record (C&S 9)'),
 "RGS 20": ('C','L','17\' 4"','12\' 4"','~24,500 lb (11.1 t)',2500,'4.54 t coal','as built'),
 "Tweetsie No. 12": ('C','L','18\' 1"','12\' 10"','~27,500 lb (12.5 t)',3000,'5.9 t coal','3,000 gal sourced'),
}
new = []; seen = set()
for r_ in L[t:te_]:
    c = r_.split('|'); k = c[1].strip() if len(c) > 5 else ''
    if k in T:
        fuel,size,length,twb,empty,gal,ftxt,note = T[k]; seen.add(k)
        c[2] = f' {fuel} '; c[3] = f' {size} '
        if length: c[4] = f' {length} '
        if twb: c[8] = f' {twb} '
        c[7] = f' {empty} '; c[10] = f' {gal:,} gal ({gal*3.785/1000:.1f} t) '; c[11] = f' {ftxt} '; c[12] = f' {note} '
        r_ = '|'.join(c)
    new.append(r_)
assert seen == set(T), set(T)-seen
L[t:te_] = new

i = find('**Onboard bunkers (tank engines):**'); sub(i, 'Porter 8-ton saddle tank: 200 gal', 'Porter 6-ton saddle tank: 200 gal')
L[i] += ' **The engine-by-engine onboard figures are in the brakes and capacity table of [[Game Projects/Railroad Game/03-Content/Engine Data|Engine Data]]** (catalogue values for the Shays, Climaxes, Porters and the Lima 70-3 since 2026-12-03); the ranges below are the earlier class guide.'

# ---------- engine prices ----------
t = find('| Size | Engine | Rated TE (lbf)'); te_ = table_end(t)
CM = {'S':300,'M':500,'L':800,'XL':1200}
R = [  # name, size, weight, weight on drivers, rated TE, fuels
("Porter 0-4-0ST, 6-ton","S",12000,12000,2499,"W"),("Porter 0-4-2T (1908)","S",21500,16500,3332,"W"),("Shay A 10-ton","S",20000,20000,3927,"WC"),
("Shay A 13-ton","S",28200,28200,6854,"WC"),("Bell's Gap No. 1","S",33000,33000,5714,"C"),("Climax A 15-ton","S",30000,30000,13456,"W"),
("Dunkirk / Gilbert 15-ton","S",30000,30000,9520,"WC"),("General Vallejo","S",39000,26000,5829,"WC"),("Eureka","S",39000,26000,5595,"W"),
("Maine Forney","S",40000,24000,5566,"C"),("Climax A 18-ton","S",36000,36000,13900,"W"),("Shay A 18-ton","S",41300,41300,9442,"WC"),
("Dunkirk / Gilbert 20-ton","S",40000,40000,11588,"WC"),("Bully Boy","S",46000,39000,8386,"W"),("San Juan","S",43850,37200,8064,"C"),
("C&C 4-4-0s (Candelaria, Belleville)","S",48000,32000,9639,"W"),("BRB&L 5","S",50000,34000,6567,"C"),("Glenbrook","S",52000,42000,7288,"W"),
("Climax A 22-ton","S",44000,44000,14875,"W"),("Brooks U&N","S",45800,38500,10240,"C"),("Watauga","S",50000,42000,10259,"W"),
("Unaka","S",52000,44000,12157,"W"),("T-12","S",53000,40000,10366,"C"),("Dunkirk / Gilbert 25-ton","S",50000,50000,15300,"WC"),
("Cooke 2-6-0","S",58300,50500,10871,"C"),("DSP&P 51","S",56000,48000,12095,"C"),("Mountaineer","S",62000,62000,10985,"WC"),("C-16","S",60000,52000,13439,"C"),
("B&SR 7","M",66500,38000,10072,"C"),("SV 10-26-E","M",68000,60000,17643,"W"),("C-19","M",68000,60000,17055,"C"),("Climax B 35-ton","M",70000,70000,19171,"W"),
("C-18","M",72000,64000,17055,"C"),("Heisler 2-truck 36-ton","M",72000,72000,21090,"W"),("Shay B 36-ton","M",78000,78000,16223,"W"),
("Climax B 40-ton","M",80000,80000,21874,"W"),("RGS 20","M",85000,69000,18651,"C"),("Shay B 42-ton","M",87000,87000,19138,"W"),
("Heisler 2-truck 42-ton","M",84000,84000,24951,"W"),("Climax B 45-ton","M",90000,90000,23367,"W"),("Tweetsie 12","M",98800,80050,19149,"C"),
("Brooks B-4F","M",94500,86000,21172,"C"),("Heisler 2-truck 50-ton","M",100000,100000,31161,"W"),("Shay B 50-ton","M",105200,105200,25571,"W"),
("SV 18","L",110400,95000,23161,"W"),("Climax C 50-ton three-truck","L",100000,100000,26991,"C"),("EBT Mikado","L",112000,88000,22108,"C"),
("SV 19","L",128000,100000,23711,"W"),("K-27 (as built)","L",125500,100000,25703,"C"),("K-28","L",140000,112000,27540,"C"),("White Pass 69","L",134360,124000,31416,"C"),
("Lima Shay 70-3 (West Side Lumber)","XL",158200,158200,34397,"W"),("K-36","XL",187100,143800,36164,"C"),("K-37","XL",187250,148250,37091,"C"),("Uintah 2-6-6-2T","XL",246000,194000,42075,"C"),
]
r50 = lambda x: int(round(x/50.0))*50
money = lambda x: ('−$' if x < 0 else '+$')+f'{abs(x):,}'
rows = []
order = {'S':0,'M':1,'L':2,'XL':3}
for n,sz,W,Wd,te,f in R:
    us = min(te, 0.25*Wd); base = 0.15*W; mod = 0.25*(us-0.206*W)
    wood = r50(base+mod) if 'W' in f else None; coal = r50(base+mod+CM[sz]) if 'C' in f else None
    rows.append((order[sz], wood or coal-CM[sz], f"| {sz} | {n} | {te:,} | {round(us):,} | ${r50(base):,} | {money(r50(mod))} | {('+$'+format(CM[sz],',')) if 'C' in f else '–'} | {('$'+format(wood,',')) if wood else '–'} | {('$'+format(coal,',')) if coal else '–'} |"))
rows.sort(key=lambda x: (x[0], x[1]))
L[t+2:te_] = [r[2] for r in rows]
i = find('**Engine prices (decided 2026-11-28')
L[i] = '**Engine prices (decided 2026-11-28; recalculated 2026-12-03 for the 59 as-built engines; working values, era handling pending)**'
i = find('- **Geared families are priced per variant.**')
L[i] = ('- **Geared families are priced per size.** Dunkirk and Gilbert share rows (same figures); the two Carson & Colorado 4-4-0s share a row.\n'
        '- **Recalculated 2026-12-03** by the same formula from the as-built weights and tractive efforts (usable tractive effort = the lesser of the rated figure and 25% of weight on drivers). Rows removed with their engines: Climax C 60 and 70-ton, Heisler 3-truck 55 / 60 / 70-ton, Shay C (GC&E). The Climax A rows are on the low gear and the Heisler rows on 2.1:1 gearing, so both are adhesion-limited.')

# ---------- car prices ----------
t = find('**Car prices**')
e2 = find('Historical anchors: 1870s narrow-gauge flat', t)
CAR = '''**Car prices (by ton class; decided 2026-12-02, written 2026-12-03)**

Car sizes S / M / L are retired: every car is a named car of a type at a **ton class** (5 / 8 / 10 / 15 / 20 / 25 / 35). **Rule (decided):** price = rating in tonnes × the type's old price per tonne (the old M rate up to 15 tons, the old L rate from 20 tons); 5-ton cars keep the old S prices; nearest $5. Level 1 prices are unchanged. Stock cars are priced by head count (floor-limited); the 35-ton log car keeps $550 (logs are capped at 7).

| Type | 5 | 8 | 10 | 12 t (counts as 10) | 14 t (counts as 15) | 15 | 20 | 25 | 35 |
|---|---|---|---|---|---|---|---|---|---|
| Box | $225 | $275 | $340 | $410 | $475 | $510 | $775 | $975 | |
| Flat (staked flat same cost) | $175 | $195 | $245 | $295 | $340 | $365 | $545 | | |
| Gondola, low wall | $180 | $195 | $240 | | | | | | |
| Gondola, medium wall | $195 | | $280 | | | | $620 | | |
| Gondola, high wall | | $225 (East Broad Top, 7 t) | $325 | | | $485 | $725 (Sumpter Valley) | $910 | ⚠ see note |
| Drop-bottom | | $255 (East Broad Top, 7.5 t) | | | | | $780 (DSP&P) | $975; $1,000 with racks | |
| Reefer | | | $800 | | | $1,200 | $1,630 | | |
| Stock | | | $450 (DSP&P) | $490 (Sumpter Valley) | $490 (Sumpter Valley) | | | $775 | |
| Log | | $180 (Carter) | | $275 (Sumpter Valley) | $320 (Sumpter Valley) | $340 (Sumpter Valley) | | | $550 (East Broad Top) |

⚠ **Gondola high at level 26 (1923):** the unlock list still calls it "Gondola high 32", but its capacity was decided as the historical 25 short tons (875 cu ft). It is priced as a 25-ton high gondola ($910) until the name and class are settled.

**Unchanged for now:**

| Car | Price | Note |
|---|---|---|
| Tank, 5 t water / 10 t oil / M / L | $250 / $350 / $600 / $1,000 | old prices; tank cars are being redesigned (water tanks and oil tanks on our own flats) |
| **Secure express**, M / L | **$4,000 / $7,000** | |
| Coach, M / L | $2,000 / $3,000 | |
| Combination (M) / Mail car (L) | $1,800 / $2,500 | |
| Caboose, 4-wheel / short / long | $500 / $750 / $1,250 | |
| Wrecking cranes: Traveling Derrick (light) / Derrick OZ (70-ton) | $9,000 / $16,000 | train cranes are on pause (2026-12-02) |
| Loader cars: Barnhart / Lidgerwood / Model C / Universal | $4,800 / $8,500 / $7,800 / $10,000 | decided 2026-12-01, working values; train cranes are on pause. The car-top prices include a host flat; the Model C needs a 30 ft flat as host (decided 2026-12-02, hence $7,800). No documented price was found for the Lidgerwood loader or the Model C |
'''.split('\n')
L[t:e2] = CAR
out = '\n'.join(L)
if '--dry' not in sys.argv: open(P, 'w', encoding='utf-8').write(out)
import re
tbl = [r for r in out.split('\n') if r.startswith('| S |') or r.startswith('| M |') or r.startswith('| L |') or r.startswith('| XL |')]
print(len(tbl), 'price rows'); print('\n'.join(x for x in tbl if any(k in x for k in ('Bell','Eureka','Bully','San Juan','Climax A','Heisler','C-19','K-27','Climax C','70-3','Candelaria','Mountaineer','Porter'))))
