# Fold-in of the as-built 59-engine roster into 03-Content/Engine Data.md (2026-12-03).
# Run on the device from the Railroad Game folder:  python3 "06-Production/Working Record/Scripts/foldin_engine_data.py"
import math, re, sys, io
P = '03-Content/Engine Data.md'
YEAR = {1:'1871–79',2:1880,3:1881,4:1882,5:1883,6:1884,7:1885,8:1888,9:1890,10:1891,11:1896,12:1897,13:1898,14:1899,15:1900,16:1903,17:1905,18:1908,19:1910,20:1911,21:1913,22:1916,23:1917,24:1920,25:1921,26:1923,27:1924,28:1925,29:1926,30:1928}
# name, level, size, cylinders text, n cylinders, bore, stroke, drivers, psi, gear ratio (None = rod), TE, weight, weight on drivers (None = all),
# grate, firebox, tubes, axles total, axles driving, note
E = [
("Porter 0-4-0ST, 6-ton (1874 line)",1,'S',"7×12",2,7,12,24,120,None,2499,12000,None,2.6,17.6,114,2,2,"Porter's 1874 catalogue line (prints 2,495 lbf); was the 8-ton row; boiler and grate are refitted estimates; 200 gal tank and 600 lb coal kept from the old row"),
("Bell's Gap No. 1 (Baldwin 0-6-0)",1,'S',"11×16",2,11,16,36,125,None,5714,33000,None,6.6,39.6,301.4,3,3,"Baldwin 1885 catalogue class 6-16 D (1872 engine, stated year gap); starter"),
("*Eureka* (E&P No. 4, Baldwin 4-4-0)",1,'S',"12×16",2,12,16,42,120,None,5595,39000,26000,7.3,48.7,429.9,4,2,"mixed-use; Baldwin 1885 catalogue class 8-18 C (1875 engine, stated year gap); starter"),
("NPC *Bully Boy* (Mason Bogie 0-6-6T)",1,'S',"13×16",2,13,16,37,135,None,8386,46000,39000,9.0,58,522,6,3,"estimate; starter"),
("Mason Bogie 2-6-6T, DSP&P No. 4 *San Juan*",1,'S',"12×16",2,12,16,34,140,None,8064,43850,37200,9.8,76,504,7,3,"mixed-use; 12×16 and 34 in drivers sourced; weight matches No. 15 *Breckenridge* exactly, may be copied; starter"),
("Baldwin 8-20 D *Glenbrook* 2-6-0",1,'S',"13×16",2,13,16,41,130,None,7288,52000,42000,7.58,48,427,4,3,"41 in drivers sourced; documented 13×16, 52,000 lb kept over the 1885 catalogue row; weight on drivers ~42,000 lb is an estimate"),
("D&RG *Mountaineer* (No. 13, Vulcan double Fairlie)",1,'S',"4× 10×18",4,10,18,39,140,None,10985,62000,None,11.0,76,754,4,4,"published TE 9,280 lbf; about 960 US gal and 1 t coal on board; No. 13 (1873), No. 101 (1876), No. 1001 (1881), retired 1883"),
("DSP&P No. 51 (Baldwin 2-8-0, C&S 191, B-4a)",2,'S',"15×18",2,15,18,37,130,None,12095,56000,48000,13.3,73.0,724.2,5,4,"Baldwin 1885 catalogue class 10-24 E; 130 psi as built"),
("C&C *Candelaria* class 4-4-0",2,'S',"14×18",2,14,18,42,135,None,9639,48000,32000,10.2,64.8,565.2,4,2,"Baldwin 1885 catalogue class 8-22 C"),
("ET&WNC *Watauga* 2-6-0",2,'S',"14×18",2,14,18,38,130,None,10259,50000,42000,9.0,53,587,4,3,"Baldwin c/n 5403 (Dec 1880); cylinders, drivers and pressure per Locobase; weights from the 1885 catalogue class 8-22 D"),
("D&RG C-19 2-8-0",3,'M',"16×20",2,16,20,37,145,None,17055,68000,60000,15.0,81.2,845.8,5,4,"Baldwin 1885 catalogue class 10-26 E; 145 psi as built (later reboilered to 160 psi, about 19,000 lbf)"),
("Brooks 2-6-0, Utah & Northern",3,'S',"14×18",2,14,18,41,140,None,10240,45800,38500,11.0,65,595,4,3,"U&N Nos. 23–45 (1881); coal; 41 in drivers sourced"),
("D&RG C-16 2-8-0",4,'S',"15×20",2,15,20,37,130,None,13439,60000,52000,14.0,88,764,5,4,"Baldwin 1885 catalogue class 10-24½ E; 130 psi as built (14,990 lbf at the later 145 psi)"),
("ET&WNC *Unaka* 2-8-0",4,'S',"14×18",2,14,18,37,150,None,12157,52000,44000,10.8,65.4,633.9,5,4,"Baldwin 1885 catalogue class 10-22 E"),
("Dunkirk, 15-ton",4,'S',"2× 8×10",2,8,10,26,140,3.25,9520,30000,None,5.5,34,256,4,4,"geared; estimate (no source found); same builder as the Gilbert"),
("Dunkirk, 20-ton",4,'S',"2× 9×10",2,9,10,28,145,3.25,11588,40000,None,7.0,42,338,4,4,"geared; estimate"),
("Dunkirk, 25-ton",4,'S',"2× 10×12",2,10,12,30,150,3.0,15300,50000,None,8.5,50,420,4,4,"geared; estimate"),
("D&RG T-12 4-6-0 (Class 47)",5,'S',"14×20",2,14,20,45,140,None,10366,53000,40000,12.0,76,785,5,3,"passenger; Baldwin 1885 catalogue class 10-22 D; 140 psi as built"),
("Shay A, 10-ton",5,'S',"2× 5×8",2,5,8,20,150,3.08,3927,20000,None,4.2,27,188,4,4,"geared; dated 1883, figures from Lima's 1911 listing; weight and fuel are estimates"),
("Shay A, 18-ton",5,'S',"2× 7×12",2,7,12,26,160,3.07,9442,41300,None,8.1,46.5,382.0,4,4,"geared; was the 20-ton row; dated 1883, figures from Lima's 1911 listing, weight and fuel from the 1921 catalogue"),
("C&C *Belleville* class 4-4-0",5,'S',"14×18",2,14,18,42,135,None,9639,48000,32000,10.2,64.8,565.2,4,2,"same class figures as *Candelaria*"),
("DSP&P Cooke 2-6-0",6,'S',"14×18",2,14,18,40,145,None,10871,58300,50500,11.5,64,636,4,3,"mixed-use; 14×18 sourced"),
("Mason Bogie 2-4-4T, BRB&L No. 5",7,'S',"13×16",2,13,16,49,140,None,6567,50000,34000,12.0,68,608,5,2,"passenger"),
("Baldwin 10-26-E, Sumpter Valley",8,'M',"16×20",2,16,20,37,150,None,17643,68000,60000,14.6,79.7,809.2,5,4,"Baldwin 1885 catalogue class 10-26 E"),
("Gilbert, 15-ton",9,'S',"2× 8×10",2,8,10,26,140,3.25,9520,30000,None,5.5,34,256,4,4,"geared; estimate; same builder as the Dunkirk (duplicate rows, open)"),
("Gilbert, 20-ton",9,'S',"2× 9×10",2,9,10,28,145,3.25,11588,40000,None,7.0,42,338,4,4,"geared; estimate"),
("Gilbert, 25-ton",9,'S',"2× 10×12",2,10,12,30,150,3.0,15300,50000,None,8.5,50,420,4,4,"geared; estimate"),
("*General Vallejo* 4-4-0",9,'S',"12×16",2,12,16,42,125,None,5829,39000,26000,7.7,50.3,426.9,4,2,"mixed-use; estimate, figured as a Baldwin 8-18 C (builder unknown)"),
("Maine 2-ft Forney 0-4-4T (SR No. 5 / WW&F No. 9)",10,'S',"10½×14",2,10.5,14,33,140,None,5566,40000,24000,6.2,38,277,4,2,"passenger; working order (36,000 lb empty, 600 gal water, ¾ t coal)"),
("D&RG C-18 2-8-0",11,'M',"16×20",2,16,20,37,145,None,17055,72000,64000,14.0,88,932,5,4,"37 in drivers as built (38 in came with thicker tires c. 1917); No. 315 later reboilered to 160 psi"),
("Climax C, 50-ton three-truck (White Pass & Yukon No. 8)",12,'L',"2× 12½×14",2,12.5,14,31,200,2.25,26991,100000,None,16.8,81.8,863.6,6,6,"geared; shop no. 167 (Dec 1897), the only narrow-gauge three-truck Climax; 31 in wheels and 50 tons sourced (Engineering News 1897); cylinders and pressure from the 1924 catalogue; coal only; replaces the Climax C 55-ton row"),
("Brooks B-4F 2-8-0 (RGS 74)",13,'M',"16×20",2,16,20,37,180,None,21172,94500,86000,19.3,130,1159,5,4,"Brooks 1899 catalogue p. 111 (engine, grate and boiler)"),
("RGS 20 4-6-0 (T-19)",14,'M',"16×20",2,16,20,42,180,None,18651,85000,69000,16.0,86,899,5,3,"mixed-use"),
("D&RG K-27 2-8-2 (as built 1903, Vauclain compound)",16,'L',"4× 13 & 22×22",4,13,22,40,200,None,25703,125500,100000,30.2,106,2027,6,4,"as built (D&RG Class 125); tractive effort by Baldwin's compound formula; economy factor fuel × 0.78, water × 0.87; the 1907–09 simple rebuild (17×22, 136,850 lb, 27,022 lbf) is not modelled"),
("White Pass No. 69 2-8-0",18,'L',"21×22",2,21,22,42,160,None,31416,134360,124000,21.2,100,1576,5,4,"7.5 t coal, 4,000 gal"),
("Heisler 2-truck, 36-ton",18,'M',"2× 14¼×12",2,14.25,12,33,160,2.1,21090,72000,None,12.5,66,614,4,4,"geared; estimate from the 1899–1908 articles and the 1923 size list (36-8-33); gear ratio 2.1:1 is an estimate"),
("Heisler 2-truck, 42-ton",18,'M',"2× 15½×12",2,15.5,12,33,160,2.1,24951,84000,None,14.5,74,721,4,4,"geared; estimate (42-8-33)"),
("Heisler 2-truck, 50-ton",18,'M',"2× 16¾×14",2,16.75,14,36,160,2.1,31161,100000,None,20.1,84,815,4,4,"geared; was the 48-ton row; cylinders, grate and tubes from the real 52-ton of 1907 (50-8-36)"),
("H.K. Porter 0-4-2T (1908 line)",18,'S',"7×12",2,7,12,24,160,None,3332,21500,16500,4.2,30,203,3,2,"Porter 1908 catalogue row in full (prints 3,330 lbf); boiler and grate are refitted estimates"),
("EBT Mikado No. 12",20,'L',"17×24",2,17,24,48,180,None,22108,112000,88000,32.2,110,1576,6,4,""),
("Shay A, 13-ton",20,'S',"2× 6×10",2,6,10,22,160,3.08,6854,28200,None,5.2,32.0,235.9,4,4,"geared; was the 15-ton row; Lima 1911 listing and 1921 catalogue"),
("Shay B, 36-ton",20,'M',"3× 10×10",3,10,10,29,180,2.05,16223,78000,None,13.5,71.5,676.0,4,4,"geared; Lima 1911 listing and 1921 catalogue (36-2)"),
("Shay B, 42-ton",20,'M',"3× 10×12",3,10,12,29.5,180,2.05,19138,87000,None,15.3,77.7,766.4,4,4,"geared; Lima 1911 listing and 1921 catalogue (42-2)"),
("Bridgton & Saco River No. 7",21,'M',"12×16",2,12,16,35,180,None,10072,66500,38000,12.7,56,515,5,2,"passenger; grate from the 46½ × 39¼ in firebox; museum figures; 3,000 lb coal, 1,000 gal"),
("Sumpter Valley No. 18 (Baldwin 2-8-2)",22,'L',"17×22",2,17,22,42,180,None,23161,110400,95000,23.0,115,1365,6,4,"6.5 cords wood, 4,000 gal"),
("Tweetsie No. 12 (Baldwin 4-6-0)",23,'M',"16×22",2,16,22,45,180,None,19149,98800,80050,15.5,116,1187,5,3,"mixed-use; cylinders per Wikipedia"),
("Sumpter Valley No. 19 (Alco 2-8-2)",24,'L',"19×20",2,19,20,44,170,None,23711,128000,100000,25.0,122,1498,6,4,"100,000 lb on drivers sourced"),
("Shay B, 50-ton",25,'M',"3× 11×12",3,11,12,32,200,2.21,25571,105200,None,18.1,89.9,918.3,4,4,"geared; was the 48-ton row; Lima 1921 catalogue (50-2)"),
("D&RGW K-28 2-8-2",26,'L',"18×22",2,18,22,44,200,None,27540,140000,112000,30.2,102,1498,6,4,"passenger; 112,000 lb on drivers as built (1923 roster); 156,000 lb later"),
("Climax A, 15-ton",27,'S',"2× 7×7",2,7,7,26,160,7.5,13456,30000,None,5.5,35,260,4,4,"geared; Climax 1924 catalogue; low gear 7.5:1 (factory figure); adhesion-limited"),
("Climax A, 18-ton",27,'S',"2× 7¼×7",2,7.25,7,27,160,7.5,13900,36000,None,6.6,42,312,4,4,"geared; Climax 1924 catalogue; low gear 7.5:1; replaces the 20-ton row with the 22-ton"),
("Climax A, 22-ton",27,'S',"2× 7½×7",2,7.5,7,27,160,7.5,14875,44000,None,7.9,47.3,381.7,4,4,"geared; Climax 1924 catalogue; low gear 7.5:1"),
("Climax B, 35-ton",27,'M',"2× 11×12",2,11,12,30,200,2.33,19171,70000,None,12.2,65,600,4,4,"geared; Climax 1924 catalogue; gear ratio is an estimate"),
("Climax B, 40-ton",27,'M',"2× 11¾×12",2,11.75,12,30,200,2.33,21874,80000,None,13.8,72,698,4,4,"geared; Climax 1924 catalogue; gear ratio is an estimate"),
("Climax B, 45-ton",27,'M',"2× 12×14",2,12,14,33,200,2.25,23367,90000,None,15.2,78,787,4,4,"geared; Climax 1924 catalogue; gear ratio is an estimate"),
("D&RGW K-36 2-8-2",28,'XL',"20×24",2,20,24,44,195,None,36164,187100,143800,40.3,145,1973,6,4,""),
("Lima Shay 70-3 (West Side Lumber Nos. 8–10)",28,'XL',"3× 12×15",3,12,15,36,200,2.25,34397,158200,None,26.1,116.8,1379.1,6,6,"geared; Lima catalogue S-4 (c. 1925), class 70-3; was the Pacific Coast Shay row; 3,000 gal, 5 tons coal or 2½ cords"),
("Uintah Nos. 50/51 2-6-6-2T",29,'XL',"4× 15×22",4,15,22,42,210,None,42075,246000,194000,37,125,1975,8,6,""),
("D&RGW K-37 2-8-2",30,'XL',"20×24",2,20,24,44,200,None,37091,187250,148250,47.0,249,1853,6,4,"larger grate than the K-36 (rebuilt C-41 boiler)"),
]
assert len(E) == 59
def lb(x): return f"{x:,} lb ({x*0.00045359237:.1f} t)"
def fmt(x): return f"{x:g}"
def speeds(st, D, r): k = D/(56.02*st*(r or 1)); return round(1100*k), round(1600*k)

s = open(P, encoding='utf-8').read(); L = s.split('\n')
def find(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix): return i
    raise SystemExit('not found: '+prefix)
def table_end(i):
    while i < len(L) and L[i].startswith('|'): i += 1
    return i

# ---------- 1. main table ----------
h = find('| Engine | Size | Cylinders (in)'); e = table_end(h)
rows = ['| Engine | Level (year) | Size | Cylinders (in) | Drivers (in) | Boiler (psi) | Gear ratio | Tractive effort | Engine weight | Weight on drivers | Factor of adhesion | Grate (sq ft) | Practical / integrity speed | Notes |', '|'+'---|'*14]
for (n,lv,sz,cyl,nc,b,st,D,psi,r,te,W,Wd,gr,fb,tu,ax,dax,note) in E:
    p,i2 = speeds(st,D,r)
    rows.append(f"| {n} | {lv} ({YEAR[lv]}) | {sz} | {cyl} | {fmt(D)} | {psi} | {(fmt(r)+':1') if r else '–'} | {te:,} lbf ({te*0.0044482:.0f} kN) | {lb(W)} | {'= engine weight' if Wd is None else f'{Wd:,} lb'} | {(Wd or W)/te:.2f} | {fmt(gr)} | {p} / {i2} mph | {note} |")
L[h:e] = rows
i = find('All roster engines have stats.')
L[i] = ("**59 engines, all as built (decided 2026-12-02; written 2026-12-03).** Figures come from builders' catalogues and as-built records where they exist; the rest are estimates and are labelled so in the notes. The year on a row is the year of the source its values come from. Narrow gauge only: engines with no narrow-gauge example were dropped (Climax C 60 and 70-ton, Heisler 3-truck 55 / 60 / 70-ton, Lima Shay Class C GC&E No. 1). "
        "**Climax A uses the low gear, 7.5:1** (decided 2026-12-03; with the catalogue's 7 in stroke it reaches about 10 mph). **Heisler gear ratio 2.1:1** (decided 2026-12-03, estimate). "
        "**Speeds (decided 2026-12-03):** practical = 1,100 ft/min piston speed and integrity = 1,600 ft/min for every engine, rod or geared. "
        "A Factor of adhesion below 4 on a geared engine means the pull is limited by adhesion (25% of weight on drivers), not by the cylinders. Weight on drivers: Glenbrook's is an estimate.")
i = find('**Stats tracked per engine:**')
L[i] = L[i].replace("per the standard, multiply by 1.5 for three cylinders and by 2 for four (two-engine articulateds), and geared engines multiply by the gear ratio.",
    "per the standard, multiply by 1.5 for three cylinders and by 2 for four (two-engine articulateds), and geared engines multiply by the gear ratio. **Compound form (kept for future engines):** per cylinder pair, a Vauclain compound uses ⅔ × pressure on the high-pressure cylinders and ¼ × pressure on the low-pressure ones in place of 0.85 × pressure (Baldwin's printed rule); the K-27 as built is the only compound.")

# ---------- 2. geared speed table -> reference ----------
i = find('### Geared engine speed limits (user-sourced)')
L[i] = '### Geared engine working speeds (user-sourced; reference only)'
L[i+1] = ("Published or documented speeds. **Since 2026-12-03 these are no longer speed caps:** every engine's practical and integrity speeds come from the piston-speed rule (main table above). The figures stay as a record of how the real engines were worked; with a train on a grade the calculated speeds fall to about these values by themselves.")
t = find('| Model | Top speed', i); te_ = table_end(t)
new = []
for r_ in L[t:te_]:
    if r_.startswith('| Shay Class C (GC&E') or r_.startswith('| Heisler 3-truck'): continue
    r_ = r_.replace('| Pacific Coast Shay |', '| Lima Shay 70-3 (West Side Lumber) |').replace('factory-rated 17.8 mph on standard 36" wheels at 2.05:1', 'factory-rated 17.8 mph on 36" wheels')
    r_ = r_.replace('4.5:1 (published total reduction, kept); factory 3.125 / 7.5:1 figures are the transmission alone', 'low gear 7.5:1 modelled (decided 2026-12-03); Engineering News (1897) gives two gears, about 8:1 and 3:1')
    r_ = r_.replace('| Climax Class C | 15 mph | 8–12 mph | 2.25:1 baseline (2.15:1 heavy variants) kept; Climax also offered 2.19:1 and 2.56:1 (~12 mph) |', '| Climax Class C | 15 mph | 8–12 mph | 2.25:1 kept; Climax also offered 2.19:1 and 2.56:1 (~12 mph) |')
    r_ = r_.replace('source range 20–25 mph; single-stage bevel gearing', 'source range 20–25 mph; single-stage bevel gearing; trade articles of 1899–1908 give 8–12 mph working and about 15 mph running empty')
    new.append(r_)
L[t:te_] = new

# ---------- 3. boiler table ----------
t = find('| Engine | Firebox heating surface'); te_ = table_end(t)
def brow(n, fb, tu, tubes, src): return f"| {n} | {fb} sq ft | {tu} sq ft | {tubes} | {src} |"
RE = 'refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight'
rep = {
 '| D&RG K-27 (saturated)': brow('D&RG K-27 (as built)', 106, '2,027', '268 × 2" × 14\' 5½"', 'tube area checks out; assumed unchanged by the 1907–09 conversion (unconfirmed)'),
 '| Bell\'s Gap No. 1': brow("Bell's Gap No. 1", 40, 301, '–', RE+' (341 total)'),
 '| Brooks B-4F': brow('Brooks B-4F', 130, '1,159', '221 × 2" × 10\' 1⅛"', 'Brooks 1899 catalogue p. 111 (1,289 total); replaces the user-sourced 89 + 945'),
 '| Porter 8-ton 0-4-0ST': brow('Porter 0-4-0ST, 6-ton', 17.6, 114, '–', RE+' (132 total, was 165)'),
 '| DSP&P No. 51': brow('DSP&P No. 51', 73, 724, '–', RE+' (797 total)'),
 '| C&C *Candelaria* / *Belleville*': brow('C&C *Candelaria* / *Belleville*', 65, 565, '–', RE+' (630 total)'),
 '| H.K. Porter 0-4-2T': brow('H.K. Porter 0-4-2T', 30, 203, '–', RE+' (233 total, was 195)'),
 '| ET&WNC *Unaka*': brow('ET&WNC *Unaka*', 65, 634, '–', RE+' (699 total)'),
 '| *Eureka*': brow('*Eureka*', 49, 430, '–', RE+' (479 total)'),
 '| *General Vallejo*': brow('*General Vallejo*', 50, 427, '–', RE+' (477 total)'),
 '| Shay A 10 / 15 / 20-ton': brow('Shay A 10 / 13 / 18-ton', '27 / 32 / 46', '188 / 236 / 382', '56 × 1¾" × 7\' 4" / – / –', 'fitted estimate (10-ton, 215 total); 13 and 18-ton '+RE+' (268 / 428 total)'),
 '| Climax A 15 / 20-ton': brow('Climax A 15 / 18 / 22-ton', '35 / 42 / 47', '260 / 312 / 382', '74 × 1¾" × 7\' 8" / – / –', 'fitted estimate (15-ton, 295 total); 18 and 22-ton '+RE+' (354 / 429 total)'),
 '| SV Baldwin 10-26-E': brow('SV Baldwin 10-26-E', 80, 809, '–', RE+' (889 total)'),
 '| Shay B 36 / 42 / 48-ton': brow('Shay B 36 / 42 / 50-ton', '72 / 78 / 90', '676 / 766 / 918', '–', RE+' (748 / 844 / 1,008 total)'),
 '| Heisler 2-truck 36 / 42 / 48-ton': brow('Heisler 2-truck 36 / 42 / 50-ton', '66 / 74 / 84', '614 / 721 / 815', '142 × 1¾" × 9\' 5" / 157 × 1¾" × 10\' 0" / 173 × 2" × 9\' 0"', 'fitted estimate (36 and 42-ton, 680 / 795 total); 50-ton tubes from the real 52-ton of 1907 (firebox 49 × 59 in; firebox surface is an estimate)'),
 '| Climax C 55 / 60 / 70-ton': brow('Climax C, 50-ton three-truck', 82, 864, '–', RE+' (946 total; the old 55-ton grate was taken as 18.5 sq ft)'),
 '| Pacific Coast Shay': brow('Lima Shay 70-3 (West Side Lumber)', 117, '1,379', '–', RE+' (1,496 total); superheated in reality'),
}
drop = ('| Shay C (GC&E No. 1)', '| Heisler 3-truck 55 / 60 / 70-ton')
new = []; used = set()
for r_ in L[t:te_]:
    if r_.startswith(drop): continue
    k = next((k for k in rep if r_.startswith(k+' |') or r_.startswith(k+' ')), None)
    if k and k not in used: new.append(rep[k]); used.add(k)
    else: new.append(r_)
assert used == set(rep), set(rep)-used
L[t:te_] = new

# ---------- 4. derived values ----------
t = find('| Engine | Axles (total / driving)'); te_ = table_end(t)
new = L[t:t+2]
for (n,lv,sz,cyl,nc,b,st,D,psi,r,te,W,Wd,gr,fb,tu,ax,dax,note) in E:
    vol = nc*math.pi/4*b*b*st/1728
    if '13 & 22' in cyl:
        hp = 2*math.pi/4*13*13*22/1728; lp = 2*math.pi/4*22*22*22/1728; vol = hp+lp; turn = hp*2
    else: turn = vol*2*(r or 1)
    hs = fb+tu; t_ = W*0.00045359237; td = (Wd or W)*0.00045359237
    new.append(f"| {n} | {ax} / {dax} | {t_/ax:.1f} t | {td/dax:.1f} t | {vol:.2f} | {turn:.2f}{' (high-pressure pair only)' if '13 & 22' in cyl else ''} | {hs/gr:.0f} | {hs/vol:.0f} |")
L[t:te_] = new

# ---------- 5. brakes / length / onboard table ----------
t = find('| Engine | Engine / driver brake'); te_ = table_end(t)
def setc(row, name=None, length=None, onboard=None):
    c = row.split('|')
    if name: c[1] = ' '+name+' '
    if length: c[5] = ' '+length+' '
    if onboard: c[6] = ' '+onboard+' '
    return '|'.join(c)
new = []
for r_ in L[t:te_]:
    k = r_.split('|')[1].strip() if r_.count('|') > 3 else ''
    if k in ('Heisler 3-truck (55 / 60 / 70 ton)', 'Shay Class C (GC&E No. 1)'): continue
    if k == 'D&RG *Mountaineer*': r_ = setc(r_, onboard='about 960 US gal; ~0.91 t coal (1 short ton); auxiliary tender 650 gal, 1.25 t')
    elif k == 'Porter 8-ton 0-4-0ST': r_ = setc(r_, 'Porter 0-4-0ST, 6-ton', '~11\' 6" over bumpers (scaled to the 1874 weight; was 19\' 0")', '200 gal; 0.27 t coal (600 lb) or 20 cu ft wood (0.16 cord)')
    elif k == 'H.K. Porter 0-4-2T': r_ = setc(r_, None, '17\' 0" over bumpers (1908 catalogue)', '200 gal; 0.18 t coal (400 lb) or 25 cu ft wood (0.2 cord)')
    elif k == 'Shay A (10 / 15 / 20 ton)': r_ = setc(r_, 'Shay A (10 / 13 / 18 ton)', None, '300 gal & 0.45 t or 0.2 cord (fuel is an estimate) / 400 gal & 0.68 t (¾ ton) or ⅓ cord / 730 gal & 0.91 t (1 ton) or ¾ cord')
    elif k == 'Climax A (15 / 20 ton)': r_ = setc(r_, 'Climax A (15 / 18 / 22 ton)', '26\' 0" / 26\' 0" / 28\' 6½" (1924 catalogue)', '450 gal & 0.91 t (2,000 lb) or ¾ cord / 750 gal & 0.91 t or ¾ cord / 750 gal & 0.91 t or ¾ cord')
    elif k == 'Shay B (36 / 42 / 48 ton)': r_ = setc(r_, 'Shay B (36 / 42 / 50 ton)', None, '1,200 gal & 1.59 t (1¾ tons) or 1½ cords / 1,560 gal & 1.81 t (2 tons) or 1½ cords / 1,750 gal & 2.95 t (3¼ tons) or 2 cords')
    elif k == 'Climax B (35 / 40 / 45 ton)': r_ = setc(r_, None, '31\' 6" / 32\' 4" / 35\' 5" (1924 catalogue)', '1,000 gal & 1.54 t (3,400 lb) or 1½ cords / 1,200 gal & 1.68 t (3,700 lb) or 1½ cords / 1,400 gal & 1.81 t (4,000 lb) or 2 cords')
    elif k == 'Heisler 2-truck (36 / 42 / 48 ton)': r_ = setc(r_, 'Heisler 2-truck (36 / 42 / 50 ton)', None, '1,400 gal & 1.65 t or 0.73 cord / 1,650 gal & 1.92 t or 0.85 cord / 1,950 gal & 2.29 t or 1.0 cord (estimates: 39 gal and 101 lb of fuel per ton, from the real 22-ton)')
    elif k == 'Climax C (55 / 60 / 70 ton)': r_ = setc(r_, 'Climax C, 50-ton three-truck', '46\' 0" (the old 55-ton estimate; total wheelbase 42 ft is sourced)', '2,000 gal; 3.2 t coal (7,000 lb); coal only')
    elif k == 'Pacific Coast Shay': r_ = setc(r_, 'Lima Shay 70-3 (West Side Lumber)', None, '3,000 gal; 4.54 t coal (5 short tons) or 2½ cords (catalogue S-4)')
    new.append(r_)
L[t:te_] = new
i = find('- **Wood in tank and geared bunkers:**')
L[i] = L[i].replace('**Three-truck geared engines (Climax C, Heisler 3-truck, Shay C, Pacific Coast Shay) are excluded:**', '**Three-truck geared engines (Climax C 50-ton, Lima Shay 70-3) are excluded:**')

# ---------- 6. centre of gravity ----------
t = find('| Engine | CG height | Engine | CG height |'); te_ = table_end(t)
cg = '\n'.join(L[t:te_])
for a,b_ in (('| Porter 8-ton |','| Porter 0-4-0ST, 6-ton |'),('Shay A (10 / 15 / 20 t)','Shay A (10 / 13 / 18 t)'),('Climax A (15 / 20 t) | 39 / 42 in','Climax A (15 / 18 / 22 t) | 39 / 41 / 43 in (18 and 22-ton interpolated)'),
             ('Shay B (36 / 42 / 48 t)','Shay B (36 / 42 / 50 t)'),('Heisler 2-truck (36 / 42 / 48 t)','Heisler 2-truck (36 / 42 / 50 t)'),
             ('Climax C (55 / 60 / 70 t) | 55 / 57 / 60 in','Climax C, 50-ton three-truck | 55 in (the 55-ton figure)'),('Heisler 3-truck (55 / 60 / 70 t) | 54 / 56 / 58 in',' | '),
             ('Shay C (GC&E No. 1) | 61 in',' | '),('Pacific Coast Shay ⚠ | 65 in','Lima Shay 70-3 (West Side Lumber) ⚠ | 65 in')):
    assert a in cg, a; cg = cg.replace(a,b_)
L[t:te_] = cg.split('\n')

# ---------- 7. dimensions ----------
t = find('| Engine | Length (engine) | Height'); te_ = table_end(t)
HS = {}
for (n,lv,sz,cyl,nc,b,st,D,psi,r,te,W,Wd,gr,fb,tu,ax,dax,note) in E: HS[n] = fb+tu
def dimrow(name, length, height, width, rigid, total, hs, note): return f"| {name} | {length} | {height} | {width} | {rigid} | {total} | {hs} | {note} |"
new = []
for r_ in L[t:te_]:
    c = r_.split('|'); k = c[1].strip() if len(c) > 3 else ''
    if k in ('Climax C, 60-ton','Climax C, 70-ton','Heisler 3-truck, 55-ton','Heisler 3-truck, 60-ton','Heisler 3-truck, 70-ton','Shay Class C, GC&E No. 1'): continue
    def upd(name=None, length=None, height=None, width=None, rigid=None, total=None, hs=None, note=None):
        if name: c[1] = ' '+name+' '
        for idx,v in ((2,length),(3,height),(4,width),(5,rigid),(6,total),(7,hs),(8,note)):
            if v is not None: c[idx] = ' '+str(v)+' '
        return '|'.join(c)
    if k == "Bell's Gap No. 1": r_ = upd(hs='~341')
    elif k == 'Porter 8-ton 0-4-0ST': r_ = upd('Porter 0-4-0ST, 6-ton', '~11\' 6" (over bumpers)', hs='~132', note='length scaled to the 1874 weight; height and width are the old 8-ton estimates')
    elif k == 'DSP&P 51 (Baldwin 2-8-0)': r_ = upd(hs='~797')
    elif k in ('C&C *Candelaria*','C&C *Belleville*'): r_ = upd(hs='~630')
    elif k == 'Shay A, 15-ton': r_ = upd('Shay A, 13-ton', hs='~268', note='dimensions are the old 15-ton estimates')
    elif k == 'Shay A, 20-ton': r_ = upd('Shay A, 18-ton', hs='~428', note='dimensions are the old 20-ton estimates')
    elif k == 'Porter 0-4-2T': r_ = upd(None, '17\' 0" (over bumpers)', '9\' 8"', None, '4\' 0"', '10\' 7"', '~233', '1908 catalogue')
    elif k == '*Unaka*': r_ = upd(hs='~699')
    elif k == 'Shay B, 36-ton': r_ = upd(hs='~748')
    elif k == 'Shay B, 42-ton': r_ = upd(hs='~844')
    elif k == 'Shay B, 48-ton': r_ = upd('Shay B, 50-ton', hs='~1,008', note='dimensions are the old 48-ton estimates')
    elif k == 'Climax A, 15-ton': r_ = upd(None, '26\' 0"', '10\' 5½"', None, '3\' 6"', '19\' 3½"', None, '1924 catalogue')
    elif k == 'Climax A, 20-ton':
        new.append(dimrow('Climax A, 18-ton', '26\' 0"', '10\' 5½"', '~7\' 6"', '3\' 9¼"', '19\' 6¾"', '~354', '1924 catalogue; width is an estimate'))
        r_ = dimrow('Climax A, 22-ton', '28\' 6½"', '10\' 10½"', '~7\' 10"', '3\' 9¼"', '20\' 0¾"', '~429', '1924 catalogue; width is an estimate')
    elif k == 'SV Baldwin 10-26-E': r_ = upd(hs='~889')
    elif k == 'Heisler 2-truck, 48-ton': r_ = upd('Heisler 2-truck, 50-ton', hs='~899', note='dimensions are the old 48-ton estimates')
    elif k == 'Climax B, 35-ton': r_ = upd(None, '31\' 6"', '12\' 1"', None, '3\' 10½"', '23\' 9"', None, '1924 catalogue')
    elif k == 'Climax B, 40-ton': r_ = upd(None, '32\' 4"', '12\' 2½"', None, '3\' 10½"', '24\' 7"', None, '1924 catalogue')
    elif k == 'Climax B, 45-ton': r_ = upd(None, '35\' 5"', '12\' 5"', None, '4\' 3¼"', '27\' 4"', None, '1924 catalogue')
    elif k == 'Climax C, 55-ton': r_ = upd('Climax C, 50-ton three-truck', None, None, None, '3\' 8"', '42\' 0"', '~946', 'wheelbases sourced (Engineering News 1897); length, height and width are the old 55-ton estimates')
    elif k == 'Brooks B-4F (RGS 74)': r_ = upd(hs='1,289', note='Brooks 1899 catalogue')
    elif k == 'D&RG K-27': r_ = upd(note='as built 1903 (Vauclain compound); 106 firebox + 2,027 tubes, assumed unchanged by the 1907–09 conversion; 33\' 8" is the frame length')
    elif k == 'Pacific Coast Shay stand-in': r_ = upd('Lima Shay 70-3 (West Side Lumber)', None, '14\' 9"', '10\' 5"', None, '40\' 2"', '~1,496', 'catalogue S-4 height, width and wheelbase; +~310 superheater')
    elif k == '*Eureka*': r_ = upd(hs='~479')
    elif k == '*General Vallejo*': r_ = upd(hs='~477')
    new.append(r_)
L[t:te_] = new

out = '\n'.join(L)
for bad in ('GC&E', 'Heisler 3-truck', '48-ton', 'Climax C, 60', 'Climax C, 70', 'Shay A, 15-ton', 'Shay A, 20-ton', 'Climax A, 20-ton', 'Pacific Coast Shay'):
    for j, line in enumerate(out.split('\n')):
        if bad in line: print('LEFTOVER', bad, j+1, line[:140])
if '--dry' not in sys.argv: open(P, 'w', encoding='utf-8').write(out)
print('rows main', len(E), 'chars', len(s), '->', len(out))
