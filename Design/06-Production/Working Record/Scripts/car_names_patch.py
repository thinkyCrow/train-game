# 2026-12-05 (Freight cars chat): car display names, SV years, Box 5 prototype, 26 ft 9 in log cars dropped,
# gondola metal rule dropped, low-side / high-side gondolas, box-car door line for poured goods.
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a))
    return s.replace(a, b)
def line_starting(L, prefix):
    k = [i for i, l in enumerate(L) if l.startswith(prefix)]
    assert len(k) == 1, (prefix, len(k))
    return k[0]

# ---------------- Car Prototypes ----------------
p = '03-Content/Car Prototypes.md'
if 'Display names (decided 2026-12-05)' not in rd(p):
    p = '03-Content/Car Prototypes.md'
    L = rd(p).split('\n')
    # Box 5: new prototype; old Ewa row to the not-used table
    i = line_starting(L, '| Box 5 | 1 |')
    ewa = L[i]
    L[i] = ("| Box 5 | 1 | D&RG 1871 four-wheel box, Billmeyer & Small design (10 cars; 12 ft). Builder's record: capacity 9,500 lb, "
            "4,500 lb empty (Railroad Museum of Pennsylvania, Billmeyer & Small negatives). The D&RG rated its cars 10 tons, judged them "
            "too light and retired them by 1883 | 12' 0\" | ~7' 0\" (est.) | ~9' 0\" (est.) | 4,500 lb (builder's record) | "
            "5 tons (rounded to class from the builder's 9,500 lb) / ~420 cu ft (estimate: 11' 6\" × 6' 4\" × 5' 9\" inside) | 7' 0\" (est.) | "
            "7' 0\" (est.) | hand brake only (as built) | decided 2026-12-05: replaces the Ewa plantation car (c. 1920, out of period); "
            "farm goods only; poured goods fill only to the door line (⅔ of the inside height, about 280 cu ft) |")
    ewa_cols = ewa.split('|')
    ewa_nu = '|' + '|'.join([' Ewa Plantation box (not used; was Box 5 until 2026-12-05) '] + ewa_cols[3:])
    # 26 ft 9 in log cars: out of the main table into the not-used table
    moved = []
    for pre in ('| SV log 10 (26 ft 9 in, 12 t) | 16 |', '| SV log 15 (26 ft 9 in, 14 t) | 16 |'):
        i = line_starting(L, pre)
        c = L.pop(i).split('|')
        c[1] = c[1].rstrip() + ' (not used; dropped 2026-12-05) '
        moved.append('|' + '|'.join([c[1]] + c[3:]))
    # SV box 15 (29 ft 7 in): level 20 -> 23, placed after the last level-23 row
    i = line_starting(L, '| SV box 15 (29 ft 7 in) | 20 |')
    row = L.pop(i).replace('| SV box 15 (29 ft 7 in) | 20 |', '| SV box 15 (29 ft 7 in) | 23 |', 1)
    row = row.replace('| Sumpter Valley box, No. 1350 |', '| Sumpter Valley box, No. 1350 (home-built at South Baker, c. 1917; level 23 from 2026-12-05) |', 1)
    k = [j for j, l in enumerate(L) if re.match(r'^\| [^|]+ \| 23 \|', l)]
    L.insert(k[-1] + 1, row)
    # not-used table: append after its last row
    h = line_starting(L, '**Not used, deferred or candidates only**')
    j = h + 3
    while L[j + 1].startswith('| '): j += 1
    for r in [ewa_nu] + moved: j += 1; L.insert(j, r)
    s = '\n'.join(L)
    # small edits in rows
    s = rep(s, '(Bowers, Dure & Co., 1874, built for the AT&SF; to the DSP&P in 1880)',
            '(Bowers, Dure & Co., 1872, built for the AT&SF (Mid-Continent; ross-crain gives 1874); to the DSP&P in 1880)')
    s = rep(s, '(Bowers & Dure, 1879, ex-AT&SF; bought 1880)',
            '(Bowers, Dure & Co., 1872 (Mid-Continent; ross-crain\'s coach table gives 1879), ex-AT&SF; bought 1880)')
    s = rep(s, '| Caboose S | 6 | D&RG 4-wheel caboose, series 1–88 (1871–85) |',
            '| Caboose S | 6 | D&RG 4-wheel caboose, series 1–88 (1871–85; the first four by Jackson & Sharp, 1871, the rest D&RG shops) |')
    s = rep(s, '| Gondola low 5 | 1 | D&RG low-side gondola, Nos. 1–90 (1871)',
            '| Gondola low 5 | 1 | D&RG low-side gondola, Nos. 1–90 (1871; construction flats converted with plank sides, likely in the D&RG shops)')
    s = rep(s, '| Gondola medium 5 | 2 | D&RG gondola No. 501 (1871)',
            '| Gondola medium 5 | 2 | D&RG gondola No. 501 (1871; likely Billmeyer & Small: the builder\'s 1871 D&RG gondola photo, capacity 10,500 lb)')
    # secondary tables: mark the dropped cars
    for nm in ('SV log 10 (26 ft 9 in, 12 t)', 'SV log 15 (26 ft 9 in, 14 t)'):
        s = s.replace('| ' + nm + ' |', '| ' + nm + ' (not used; dropped 2026-12-05) |')
    L = s.split('\n')
    # Box 5: new length over couplers (12 ft + 2 ft 6 in) and its curve row (coupler limit 2.8 x length, advised x 1.25)
    k = [j for j, l in enumerate(L) if l == '| Box 5 | 17\' 0" |']; assert len(k) == 1
    L[k[0]] = '| Box 5 | 14\' 6" (12 ft car + 2 ft 6 in, 2026-12-05) |'
    k = line_starting(L, '| Box 5 | 17\' 0" | freight |')
    L[k] = '| Box 5 | 14\' 6" | freight | 33 / 27 ft | **51 / 41 ft** |'
    k = line_starting(L, '| Box 5 | 2 | – | 1.0 t | 3.3 t |')
    L[k] = '| Box 5 | 2 | – | 1.0 t | 3.3 t | 27.1 lb/ton (61 lb) | 9.3 lb/ton (67 lb) | ~3.7 ft |'
    s = '\n'.join(L)

    NAMES = [
     ('Flat 5 (and staked)', 1, '1871 Billmeyer & Small 5-ton Flat (staked version: "…, staked")'),
     ('Gondola low 5', 1, '1871 Burnham 5-ton Low-side Gondola'),
     ('East Broad Top high gondola 7', 1, '1873 7-ton High-side Gondola'),
     ('East Broad Top drop-bottom 7.5', 1, '1874 7.5-ton Drop-bottom'),
     ('Box 5', 1, '1871 Billmeyer & Small 5-ton Box'),
     ('Flat 8', 2, '1873 Billmeyer & Small 8-ton Flat'),
     ('Gondola low 8', 2, '1872 Burnham 8-ton Low-side Gondola'),
     ('Gondola medium 5', 2, '1871 Billmeyer & Small 5-ton Low-side Gondola'),
     ('Gondola low 10', 2, '1880 Burnham 10-ton Low-side Gondola'),
     ('Combination (#23/#25)', 2, '1872 BD&Co Coach-Baggage Car'),
     ('Gondola medium 10', 3, '1878 Burnham 10-ton Low-side Gondola'),
     ('Box 8', 3, '1872 Billmeyer & Small 8-ton Box'),
     ('Box 10', 3, '1878 Burnham 10-ton Box'),
     ('Flat 10', 3, '1878 Burnham 10-ton Flat'),
     ('Box 10 (St. Charles)', 4, '1879 St. Charles 10-ton Box'),
     ('Gondola high 10', 4, '1880 Burnham 10-ton High-side Gondola'),
     ('Coach (ex-AT&SF)', 4, '1872 BD&Co Coach'),
     ('Flat 15', 5, '1881 Burnham 15-ton Flat'),
     ('Stock 10 (DSP&P)', 5, '1881 DSP&P 10-ton Stock'),
     ('Coach (D&RG 280)', 5, '1880 Jackson & Sharp Coach, Rico'),
     ('Mail (D&RG 119)', 5, '1882 Billmeyer & Small Mail Car'),
     ('Gondola high 15', 6, '1881 Burnham 15-ton Low-side Gondola'),
     ('Drop-bottom 20 (DSP&P)', 6, '1884 Peninsular 20-ton Drop-bottom'),
     ('Caboose S', 6, '1871 Jackson & Sharp Bobber Caboose'),
     ('Reefer 10', 6, '1881 Burnham 10-ton Reefer'),
     ('Secure express', 7, '1881 Burnham Baggage-Express Car'),
     ('Mail (D&RG 53)', 7, '1885 Burnham Mail Car'),
     ('Flat 20', 8, '1887 Burnham 20-ton Flat'),
     ('Gondola medium 20', 8, '1887 Burnham 20-ton Low-side Gondola'),
     ('Combination (Auraria)', 8, '1874 Hallack Coach-Baggage Car, Auraria'),
     ('Caboose M', 8, '1886 Burnham Short Caboose'),
     ('SV box 10 (23 ft 8 in)', 9, '1878 U&N 10-ton Box'),
     ('SV box 10 (12 t)', 9, '1878 U&N 12-ton Box'),
     ('SV reefer 15', 9, '1889 U&N 15-ton Reefer'),
     ('SV log 10 (22 ft, 12 t)', 9, '1878 U&N 12-ton Log'),
     ('SV box 15 (23 ft 7 in, 14 t)', 10, '1878 U&N 14-ton Box'),
     ('SV log 15 (22 ft, 14 t)', 10, '1878 U&N 14-ton Log'),
     ('SV log 15 (22 ft, 15 t)', 10, '1878 U&N 15-ton Log'),
     ('Box 20', 11, '1895 Ohio Falls 20-ton Box'),
     ('SV stock 10', 11, '1878 U&N 10-ton Stock'),
     ('SV stock 10 (12 t)', 11, '1878 U&N 12-ton Stock'),
     ('SV log 10 (26 ft, 12 t)', 11, '1895 12-ton Log'),
     ('SV box 15 (26 ft 7 in)', 12, '1896 15-ton Box'),
     ('SV stock 15 (14 t)', 12, '1878 U&N 14-ton Stock'),
     ('SV log 15 (26 ft, 14 t)', 12, '1895 14-ton Log'),
     ('SV lumber 27 ft 12 t', 12, '1895 12-ton Lumber Flat'),
     ('SV gondola 20', 13, '1890 South Baker 20-ton Low-side Gondola'),
     ('SV log 15 (26 ft, 15 t)', 13, '1895 15-ton Log'),
     ('SV lumber 27 ft 15 t', 13, '1895 15-ton Lumber Flat'),
     ('Carter log 8', 14, '1899 Carter Brothers 8-ton Log'),
     ('Coach (Denver)', 14, '1874 Hallack Coach, Denver'),
     ('Caboose L', 15, '1900 Burnham Long Caboose'),
     ('Coach (Geneva)', 15, '1878 Barney & Smith Coach, Geneva'),
     ('Gondola high 25', 16, '1902 AC&F 25-ton High-side Gondola'),
     ('Parlor (Ouray)', 16, '1902 Pullman Parlor, Ouray'),
     ('Drop-bottom 25', 17, '1902 AC&F 25-ton Drop-bottom'),
     ('Box 25 (AC&F)', 17, '1904 AC&F 25-ton Box'),
     ('Parlor (Durango)', 17, '1904 Jackson & Sharp Parlor, Durango'),
     ('Reefer 20', 18, '1908 AC&F 20-ton Reefer (builder flagged: one source says Burnham)'),
     ('Stock 25', 18, '1904 AC&F 25-ton Stock'),
     ('SV wood flat (30 ft)', 19, '1897 14-ton Wood Flat'),
     ('SV lumber 30 ft 14 t', 19, '1897 14-ton Lumber Flat'),
     ('Coach (Como)', 20, '1879 DSP&P Coach, Como'),
     ('SV lumber 30 ft 15 t', 21, '1897 15-ton Lumber Flat'),
     ('Combination (#26)', 21, '1879 Ohio Falls Coach-Baggage Car'),
     ('Drop-bottom 25 with racks', 22, '1904 National 25-ton Drop-bottom, with racks'),
     ('Secure express L', 22, '1883 Burnham Large Baggage-Express Car'),
     ('SV lumber 30 ft 20 t', 23, '1897 20-ton Lumber Flat'),
     ('SV box 15 (29 ft 7 in)', 23, '1917 South Baker 15-ton Box'),
     ('Coach (Pullman)', 23, '1884 Pullman Coach'),
     ('Gondola high 32 ⚠', 26, '1923 Burnham 25-ton High-side Gondola'),
     ('Caboose L (rebuilt)', 26, '1923 Burnham Long Caboose'),
     ('Log 35 (East Broad Top)', 28, '1923 35-ton Log'),
     ('Open observation (Royal Gorge)', 30, '1904 Burnham Open Observation Car'),
    ]
    dn = [n for _, _, n in NAMES]
    base = [re.sub(r' \(.*\)$', '', n) for n in dn]
    assert len(set(base)) == len(base), [b for b in base if base.count(b) > 1]
    for nm, _, _ in NAMES:
        assert ('| ' + nm + ' |') in s, nm
    sec = ['', '## Display names (decided 2026-12-05)', '',
     'Format (Legal chat handoff, decided): **Year [Builder] N-ton Type[, descriptor]**. Rules applied in the Freight cars chat on 2026-12-05:',
     '- **Year** = build year; a series built over several years shows its **first** year; rebuilt or converted cars show the year they became that car (parlors, the 1923 cars).',
     '- **Builder slot:** the outside builder in period form where known (Billmeyer & Small, BD&Co for Bowers, Dure & Co., Jackson & Sharp, Barney & Smith, Ohio Falls, St. Charles, Peninsular, National, Carter Brothers, AC&F, Pullman, Hallack). Shop-built cars take the **shop**: **Burnham** for the D&RG\'s Denver shops (likely, where a source only says "D&RG-built"), **South Baker** for the SV\'s shops. Where no builder is known, the **original road** goes in the slot if its name is clear: **U&N** (Utah & Northern) for the SV\'s ex-U&N cars (stock cars confirmed; short boxes and 22 ft log flats likely; the reefer per the SV restoration group), **DSP&P** for South Park cars. Otherwise the slot is empty.',
     '- **Railroad and company names** may appear only if long gone and with no federal trademark filings (checked by the user): cleared U&N, DSP&P, Pullman, BD&Co, Carson & Colorado, West Side Lumber, Oregon Short Line, Oregon Lumber Co., Hallack Lumber Co., Ewa Plantation Co. **Not used:** D&RG / Rio Grande, Sumpter Valley, East Broad Top, Santa Fe (AT&SF), South Pacific Coast, *Royal Gorge*. Always "DSP&P", never the spelled-out "South Park".',
     '- **Rating** = the car\'s real rating (a 12-ton car shows 12); Box 5 is rounded to its 5-ton class.',
     '- **Type terms:** Flat, Box, Stock, Reefer, Log, Lumber Flat, Wood Flat, Drop-bottom, **Low-side Gondola** (sides under about 3½ ft) and **High-side Gondola** (3½ ft and up), Coach, **Coach-Baggage Car** (was Combination), Parlor, Open Observation Car, **Mail Car**, Baggage-Express Car, Large Baggage-Express Car, Bobber / Short / Long Caboose.',
     '- **Descriptors** only where a name would otherwise clash, or for a car\'s own name (*Rico*, *Auraria*, *Denver*, *Geneva*, *Ouray*, *Durango*, *Como*). Every name is unique.',
     '- The working names used in these notes (Box 10, Gondola medium 20 and so on) stay as internal labels. Tank cars are named in the Tank cars chat; engines and tenders in the Engines and tenders chat; cranes and loaders are deferred.',
     '', '| Internal name | Level | Display name |', '|---|---|---|']
    sec += ['| %s | %d | %s |' % (a, b, c) for a, b, c in NAMES]
    s = s.rstrip('\n') + '\n' + '\n'.join(sec) + '\n'
    wr(p, s)


# ---------------- Rolling Stock ----------------
p = '03-Content/Rolling Stock.md'
s = rd(p)
s = rep(s, '- **Cars are named by type and payload ton class** (5 / 8 / 10 / 15 / 20 / 25 / 35; decided 2026-12-02).',
        '- **Display names (decided 2026-12-05):** Year [Builder] N-ton Type[, descriptor]; the full list and rules are in [[Game Projects/Railroad Game/03-Content/Car Prototypes|Car Prototypes]], "Display names". The ton-class labels used in these notes (Box 10, Flat 20 …) remain internal working names (decided 2026-12-02).')
rows = [
 ('| SV lumber 27 ft 12 t / 15 t | 12 / 13 | 1896–1900 |', '| SV lumber 27 ft 12 t / 15 t | 12 / 13 | 1895 (on the SV by mid-1896, Poor\'s) |'),
 ('| SV wood flat 30 ft (14 t); SV lumber 30 ft 14 t | 19 | 1906–10 |', '| SV wood flat 30 ft (14 t); SV lumber 30 ft 14 t | 19 | 1897 (by March 1903; probably the June 1897 purchase) |'),
 ('| SV lumber 30 ft 15 t / 20 t | 21 / 23 | 1906–10 | 11,450 / 13,950 F | placed later than their range |', '| SV lumber 30 ft 15 t / 20 t | 21 / 23 | 1897 (as above) | 11,450 / 13,950 F | |'),
 ('| Box 5 | 1 | – | ~4,400 E | labelled estimate (the prototype is an out-of-period plantation car, 15 ft) |', '| Box 5 | 1 | 1871 | 4,500 R | D&RG / Billmeyer & Small four-wheel box, 12 ft; builder\'s record 9,500 lb, rated 5 tons (2026-12-05; was the Ewa plantation car) |'),
 ('| SV box 10 (23 ft 8 in) / SV box 10 (12 t, 23 ft 9 in) | 9 | 1890–95 |', '| SV box 10 (23 ft 8 in) / SV box 10 (12 t, 23 ft 9 in) | 9 | 1878 (likely ex-U&N) |'),
 ('| SV box 15 (23 ft 7 in, 14 t) | 10 | 1890–95 |', '| SV box 15 (23 ft 7 in, 14 t) | 10 | 1878 (likely ex-U&N) |'),
 ('| SV box 15 (26 ft 7 in) | 12 | 1896–1900 |', '| SV box 15 (26 ft 7 in) | 12 | 1896 (1896–1903, Poor\'s) |'),
 ('| SV box 15 (29 ft 7 in) | 20 | 1906–10 | 15,450 F | volume is an estimate (the register prints none); placed one year later than its range; about 30 ft 1 in outside, accepted |', '| SV box 15 (29 ft 7 in) | 23 | 1917 (home-built at South Baker) | 15,450 F | volume is an estimate (the register prints none); about 30 ft 1 in outside, accepted; level 23 from 2026-12-05 |'),
 ('| SV reefer 15 | 9 | 1890–95 |', '| SV reefer 15 | 9 | 1889 (estimate: ex-U&N per the SV restoration group, the U&N\'s last year) |'),
 ('| SV stock 10 / SV stock 10 (12 t) | 11 | 1896–1900 |', '| SV stock 10 / SV stock 10 (12 t) | 11 | 1878 (ex-U&N) |'),
 ('| SV stock 15 (14 t) | 12 | 1896–1900 |', '| SV stock 15 (14 t) | 12 | 1878 (ex-U&N) |'),
 ('| SV gondola 20 | 13 | 1896–1900 |', '| SV gondola 20 | 13 | 1890 (estimate; no record before 1917) |'),
 ('| SV log 10 (22 ft, 12 t) | 9 | 1890–95 |', '| SV log 10 (22 ft, 12 t) | 9 | 1878 (likely ex-U&N) |'),
 ('| SV log 15 (22 ft, 14 t) / (22 ft, 15 t) | 10 | 1890–95 |', '| SV log 15 (22 ft, 14 t) / (22 ft, 15 t) | 10 | 1878 (likely ex-U&N) |'),
 ('| SV log 10 (26 ft, 12 t) | 11 | 1896–1900 |', '| SV log 10 (26 ft, 12 t) | 11 | 1895 (by mid-1896) |'),
 ('| SV log 15 (26 ft, 14 t) / (26 ft, 15 t) | 12 / 13 | 1896–1900 |', '| SV log 15 (26 ft, 14 t) / (26 ft, 15 t) | 12 / 13 | 1895 (by mid-1896) |'),
 ('| SV log 10 (26 ft 9 in, 12 t) / SV log 15 (26 ft 9 in, 14 t) | 16 | 1901–05 | 9,700 / 10,700 F | |', '| ~~SV log 10 (26 ft 9 in, 12 t) / SV log 15 (26 ft 9 in, 14 t)~~ | – | – | 9,700 / 10,700 F | dropped 2026-12-05 (a small 9 in longer batch of the 26 ft cars; it caused the only name clash) |'),
 ('| Combination (#23/#25) | 2 | 1874 |', '| Combination (#23/#25) | 2 | 1872 |'),
 ('| Coach (ex-AT&SF) | 4 | 1879 |', '| Coach (ex-AT&SF) | 4 | 1872 |'),
]
for a, b in rows: s = rep(s, a, b)
s = rep(s, 'Gondola metal slots (Pig Iron, Steel Billet) are 90 / 70 / 40% of the rating for low / medium / high walls.',
        '~~Gondola metal slots (Pig Iron, Steel Billet) are 90 / 70 / 40% of the rating for low / medium / high walls.~~ Dropped 2026-12-05: gondolas carry metal up to their rating, like any load. **Box cars: poured goods (Grain and anything loaded loose) fill only to the door line, ⅔ of the inside height** (grain doors; recorded load lines sat between half and three-quarters of the height), decided 2026-12-05; packaged goods fill to the roof. At current ratings Grain still reaches the weight rating first in every box car.')
a = s[s.index('- **Gondolas (decided):** low, medium and high wall cars.'):]
a = a[:a.index('\n')]
s = rep(s, a, '- **Gondolas (revised 2026-12-05):** named **low-side** (sides under about 3½ ft) or **high-side** (3½ ft and up), the period terms; the working labels low / medium / high stay in these notes. Taller walls hold more loose bulk through their volume. ~~Metal slots of 90 / 70 / 40% of the rating by wall class~~ (dropped 2026-12-05): only rating and volume limit a gondola.')
s = rep(s, '| Steel Billet in gondolas | Loose, same slots as Pig Iron | Same as Pig Iron |', '| Steel Billet in gondolas | Loose, by weight (2026-12-05: no wall-class cap) | Same as Pig Iron |')
a = s[s.index('| Copper Ingots (gondolas) |'):]; a = a[:a.index('\n')]
s = rep(s, a, '| Copper Ingots (gondolas) | Stacked bars are a square load: the Pig Iron count rounded down to an even number | low 5 4; medium 5 4; East Broad Top high 7 6; low 8 6; low 10 8; medium 10 8; high 10 8; high 15 12; medium 20 18; SV gondola 20 18; high 25 22 (recalculated 2026-12-05 without the wall-class cap) |')
pig = {'Gondola low 5': 4, 'Gondola medium 5': 4, 'East Broad Top high gondola 7': 6, 'Gondola low 8': 7, 'Gondola low 10': 9, 'Gondola medium 10': 9, 'Gondola high 10': 9, 'Gondola high 15': 13, 'Gondola medium 20': 18, 'SV gondola 20': 18, 'Gondola high 25': 22, 'Gondola high (1923, 875 cu ft) ⚠': 22}
L = s.split('\n')
g0 = line_starting(L, '| Car | Iron Ore | Coal | Pig Iron |')
for nm, v in pig.items():
    kk = [j for j, l in enumerate(L) if j > g0 and j < g0 + 20 and l.startswith('| ' + nm + ' |')]
    assert len(kk) == 1, nm
    k = kk[0]
    c = L[k].split('|'); assert len(c) == 6, L[k]; c[4] = ' %d ' % v; L[k] = '|'.join(c)
k = line_starting(L, '| Car | Iron Ore | Coal | Pig Iron |')
L.insert(k - 1, '*Pig Iron (and Steel Billet) recalculated 2026-12-05 without the wall-class cap: rating × 0.9072 t, rounded down. Under the by-weight loading these are the rated loads; overload rules are in Mechanics E2b.*')
L.insert(k - 1, '')
s = '\n'.join(L)
s = rep(s, '| Box 5 | – | – | 4 | 4 | 4 | 4 | 6 |', '| Box 5 | – | – | 4 | 4 | 2 | 2 | 6 |')
s = rep(s, '- Level 26 high gondola: capacity 25 tons decided; its name waits for the naming discussion (2026-12-05).',
        '- Car display names decided 2026-12-05 (Car Prototypes, "Display names"); the level 26 gondola is "1923 Burnham 25-ton High-side Gondola".')
s = rep(s, 'and the passenger car names wait for the loading and naming discussions.', 'wait for the loading discussion (names decided 2026-12-05).')
wr(p, s)

# ---------------- Unlocks by Level ----------------
p = '03-Content/Unlocks by Level.md'
s = rd(p)
s = rep(s, '| 16 | 1903 | K-27 (as built, compound) | SV log 10 (26 ft 9 in), SV log 15 (26 ft 9 in), Gondola high 25, Parlor (Ouray) |', '| 16 | 1903 | K-27 (as built, compound) | Gondola high 25, Parlor (Ouray) |')
s = rep(s, '| SV box 15 (29 ft 7 in), Coach (Como) |', '| Coach (Como) |')
s = rep(s, '| 23 | 1917 | Tweetsie No. 12 | SV lumber 30 ft 20 t, Coach (Pullman) |', '| 23 | 1917 | Tweetsie No. 12 | SV lumber 30 ft 20 t, Coach (Pullman), SV box 15 (29 ft 7 in) |')
s = rep(s, '- ⚠ **SV box 15 (29 ft 7 in)** at level 20 (1911) is one year past its 1906–10 range.', '- **SV cars re-dated 2026-12-05** from the Poor\'s Manual fleet counts and the U&N origin (Rolling Stock); box No. 1350 (home-built c. 1917) moved from level 20 to 23; the two 26 ft 9 in log cars dropped. Display names: Car Prototypes, "Display names".')
wr(p, s)

# ---------------- Mechanics (E2b) ----------------
p = '02-Design/Mechanics.md'
s = rd(p)
a = s[s.index('- **Bulk overage (decided 2026-12-05):**'):]; a = a[:a.index('\n')]
s = rep(s, a, a + '\n- **Overload refined (decided 2026-12-05, Freight cars chat, user):** where **weight** is the limit, players may keep loading past the rating until the car\'s **volume** is full; weight over the rating takes overload wear. **Open-top cars** (gondolas, drop-bottoms) also get the heap allowance over their volume (the 10% above). **Box cars: poured goods** (Grain and other loose loads) fill only to the **door line, ⅔ of the inside height** (grain doors); packaged goods fill to the roof. Raised for the Loading equipment chat to fold into the rule above.')
wr(p, s)
print('content notes patched')
