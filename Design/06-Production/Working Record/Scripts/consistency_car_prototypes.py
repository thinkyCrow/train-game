# Consistency pass, 2026-12-03: Car Prototypes rewritten by car name and ton class.
# Run on the device from the Railroad Game folder.
import sys, re
P = '03-Content/Car Prototypes.md'
s = open(P, encoding='utf-8').read(); L = s.split('\n')
def find(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix): return i
    raise SystemExit('not found: '+prefix)
def tend(i):
    while i < len(L) and L[i].startswith('|'): i += 1
    return i
# old slot -> (new name, level, weight text or None, capacity text or None, extra flag text)
M = {
 'Box M variant: St. Charles 10-ton': ('Box 10 (St. Charles)', 4, '11,400 lb (formula)', None, None),
 'Box L': ('Box 20', 11, '17,500 lb (sourced, No. 4332, 1899)', '20 tons / 1,193 cu ft (1917 register)', None),
 'Reefer L': ('Reefer 20', 18, '24,400 lb (1923 roster)', '20 tons / 1,031 cu ft (1917 register)', None),
 'Flat S': ('Flat 5 (and staked)', 1, '4,000 lb (sourced)', None, None),
 'Flat M': ('Flat 8', 2, '7,650 lb (formula)', None, None),
 'Flat L': ('Flat 20', 8, '13,950 lb (formula)', '20 tons / 224 sq ft (1917 register)', None),
 'Log M': ('Carter log 8', 14, '7,450 lb (formula)', '8 tons (estimate)', None),
 'Log L': ('Log 35 (East Broad Top)', 28, '20,500 lb (sourced)', None, None),
 'Gondola low S': ('Gondola low 5', 1, '5,050 lb (formula)', None, None),
 'Gondola low M': ('Gondola low 8', 2, '7,550 lb (formula)', None, 'side height unconfirmed'),
 'Gondola med S': ('Gondola medium 5', 2, '5,450 lb (formula)', None, None),
 'Gondola med M': ('Gondola medium 10', 3, '9,650 lb (formula)', None, None),
 'Gondola med L': ('Gondola medium 20', 8, '16,050 lb (formula)', '20 tons / 486 cu ft (1917 register)', None),
 'Gondola high S': ('East Broad Top high gondola 7', 1, '7,700 lb (formula; 40 in sides assumed)', None, None),
 'Gondola high M': ('Gondola high 10', 4, '10,650 lb (formula)', None, None),
 'Gondola high L': ('Gondola high 25', 16, '20,700 lb (1923 roster)', '25 tons / 710 cu ft (1917 register)', None),
 'Drop-bottom S': ('East Broad Top drop-bottom 7.5', 1, '7,300 lb (formula)', None, None),
 'Drop-bottom M (candidate)': ('Drop-bottom 20 (DSP&P)', 6, '15,700 lb (formula)', None, None),
 'Drop-bottom L': ('Drop-bottom 25', 17, '20,700 lb (1923 roster)', '25 tons / 710 cu ft (1917 register)', None),
 'Drop-bottom L+': ('Drop-bottom 25 with racks', 22, '24,000 lb (sourced)', '25 tons / 789 cu ft body (1917 register); ~890 cu ft with racks', None),
 'Stock L': ('Stock 25', 18, '21,700 lb (1923 roster)', '25 tons / 1,310 cu ft (1917 register); 14 cattle', None),
 'Tank S (oil)': ('Tank 10 (oil)', 4, None, None, 'tank cars are being redesigned'),
 'Tank S (water)': ('Tank 5 (water)', 1, None, None, 'out-of-period stand-in; tank cars are being redesigned'),
 'Tank M (candidate)': ('Tank M (placeholder)', 24, None, None, 'placeholder until the tank-car redesign'),
 'Tank L': ('Tank L (placeholder)', 29, None, None, 'placeholder until the tank-car redesign'),
 'Combo M (candidate)': ('Combination', 2, None, None, None),
 'Coach L': ('Coach L (*Geneva*)', 4, '~26,000 lb (as-built estimate)', None, None),
 'Coach M': ('Coach M (*Señorita*)', 5, '~23,000 lb (as-built estimate)', None, None),
 'Mail L': ('Mail', 5, '~23,500 lb (as-built estimate)', None, None),
 'Caboose S': ('Caboose S', 6, None, None, None),
 'Box S': ('Box 5', 1, None, None, None),
 'Box M variant: D&RG 8-ton': ('Box 8', 3, '10,000 lb (formula)', None, None),
 'Box L variant': ('Box 25 (AC&F)', 17, '21,800 lb (sourced, as built 1904)', '25 tons / 1,267 cu ft (1917 register)', None),
 'Reefer M': ('Reefer 10', 6, '14,000 lb (formula)', None, None),
 'Secure express M': ('Secure express', 7, '~25,000 lb (as-built estimate)', None, None),
 'Secure express L': ('Secure express L', 30, '~26,500 lb (as-built estimate)', None, None),
 'Caboose M': ('Caboose M', 15, '~10,500 lb (derived from the 1923 roster average)', None, 'No. 0578 is stencilled 20,700 lb, a later weight'),
 'Caboose L': ('Caboose L', 15, '~16,000 lb (derived from the 1923 roster average)', None, None),
 'Gondola high L variant (candidate)': ('Gondola high 32 ⚠', 26, None, '25 short tons (decided) / 875 cu ft level; the data sheet says 32 tons', 'name and class to settle (25 or 32)'),
 'Crane, heavy': ('Crane, heavy', None, None, None, 'train cranes are on pause'), 'Crane, light': ('Crane, light', None, None, None, 'train cranes are on pause'),
 'Loader, car-top': ('Loader, car-top', None, None, None, None), 'Loader, pass-through': ('Loader, pass-through', None, None, None, None),
}
SPECIAL = {'Gondola low L': "| Gondola high 15 | 6 | D&RG gondola, Nos. 8168–8760 (1881–85) | 27' 0\" over sills (25' 10\" inside) | 6' 10\" inside | 3' 0\" sides | 13,300 lb (formula; 15,400 lb in 1923) | 15 tons / 550 cu ft (1917 register) | – | – | hand brake only (as built); air later | was the \"Gondola low L\" row; the register shows 3 ft sides, so it is a high-side, coal-sized car |"}
UNUSED = {'Reefer S': 'no prototype; no 5-ton reefer in the game', 'Log S': 'disconnect log trucks are not used (decided 2026-12-02)', 'Stock S': 'not in the car list',
          'Stock M': 'replaced by the DSP&P 10-ton stock car, which has sourced figures', 'Tank L alt: NCNG No. 181': 'candidate for the tank-car redesign',
          'Express S': 'deferred: one of the three small passenger-line cars', 'Coach S': 'deferred: one of the three small passenger-line cars', 'Secure express S': 'deferred: one of the three small passenger-line cars',
          'Drop-bottom L+ (candidate)': 'candidate only (35-ton steel hopper)', 'Tank (candidate)': 'candidate for the tank-car redesign'}
NEW = [  # name, level, prototype, length, width, height, weight, capacity, flags
 ('Box 10', 3, 'D&RG shop-built 24-ft 10-ton box (1878–83, 2,500+ cars)', "24' 0\"", "7' 0\"", "9' 8\"", '11,400 lb (formula)', '10 tons / 923 cu ft (1917 register, surviving 24 ft cars)', 'same class as the St. Charles car'),
 ('Flat 10', 3, 'D&RG 26 ft 9 in flat, Nos. 6534–7457 (year 1878 is a placeholder)', "26' 9\"", "7' 5½\"", '–', '8,700 lb (formula)', '10 tons / 199 sq ft (1917 register)', 'two Stagecoaches fit end to end'),
 ('Flat 15', 5, 'D&RG 26 ft 9 in flat, Nos. 6400–6495 (year 1881 is a placeholder)', "26' 9\"", "7' 5½\"", '–', '11,200 lb (formula; 13,600 lb in 1923)', '15 tons / 199 sq ft (1917 register)', 'same body as Flat 10'),
 ('Gondola low 10', 2, 'D&RG gondola, Nos. 300–500 (1880)', "22' 0\"", '~7\' 0" (estimate)', '~16" sides (estimate)', '8,550 lb (formula)', '10 tons / ~185 cu ft (estimate)', 'width, side height and volume are estimates; low-side status unconfirmed'),
 ('Stock 10 (DSP&P)', 5, 'DSP&P 26-ft stock car (1881; seven rated 10 tons, two rated 12)', "26' 0\"", '–', '–', '11,600 lb (formula)', '10 tons; 11 cattle', 'sourced; replaces the unrecorded D&RG 12-ton car'),
 ('SV box 10 (23 ft 8 in)', 9, 'Sumpter Valley box, Nos. 1006–1009', "23' 8\" inside", "6' 9\" inside", "5' 10\" inside", '11,350 lb (formula)', '10 tons / 932 cu ft', ''),
 ('SV box 10 (12 t)', 9, 'Sumpter Valley box, Nos. 1012–1019', "23' 9\" inside", "6' 8\" inside", "5' 10\" inside", '12,700 lb (formula)', '12 tons / 928 cu ft', ''),
 ('SV box 15 (23 ft 7 in, 14 t)', 10, 'Sumpter Valley box, No. 1020', "23' 7\" inside", "6' 9\" inside", "5' 10\" inside", '14,000 lb (formula)', '14 tons / 928 cu ft', ''),
 ('SV box 15 (26 ft 7 in)', 12, 'Sumpter Valley box, Nos. 1050–1159', "26' 7\" inside", "7' 0\" inside", "5' 10\" inside", '15,000 lb (formula)', '15 tons / 1,085 cu ft', ''),
 ('SV box 15 (29 ft 7 in)', 20, 'Sumpter Valley box, No. 1350', "29' 7\" inside", "7' 6\" inside", "6' 6\" inside", '15,350 lb (formula)', '15 tons / ~1,440 cu ft (from the inside dimensions; not printed)', 'volume is an estimate'),
 ('SV reefer 15', 9, 'Sumpter Valley refrigerator, Nos. 1–3', "22' 10\" inside", "6' 9\" inside", "5' 9\" inside", '17,950 lb (formula)', '15 tons / 886 cu ft', ''),
 ('SV stock 10', 11, 'Sumpter Valley stock, No. 2007', "26' 5\" inside", "6' 10\" inside", "6' 4\" inside", '11,650 lb (formula)', '10 tons / 1,143 cu ft; 12 cattle', ''),
 ('SV stock 10 (12 t)', 11, 'Sumpter Valley stock, Nos. 2013, 2014', "26' 4\" inside", "6' 10\" inside", "6' 2\" inside", '13,000 lb (formula)', '12 tons / 1,109 cu ft; 12 cattle', ''),
 ('SV stock 15 (14 t)', 12, 'Sumpter Valley stock, Nos. 2020–2027', "26' 4\" inside", "6' 10\" inside", "6' 2\" inside", '14,300 lb (formula)', '14 tons / 1,109 cu ft; 12 cattle', ''),
 ('SV gondola 20', 13, 'Sumpter Valley gondola, Nos. 4370, 4371', "27' 6\" inside", "7' 3\" inside", "3' 0\" sides", '16,200 lb (formula)', '20 tons / 598 cu ft', ''),
 ('SV log 10 (22 ft, 12 t)', 9, 'Sumpter Valley log flat, Nos. 6210–6219, 62200–62204', "22' 0\"", "6' 9\"", '–', '9,300 lb (formula)', '12 tons; 5 logs', ''),
 ('SV log 15 (22 ft, 14 t)', 10, 'Sumpter Valley log flat, Nos. 6220–6239', "22' 0\"", "6' 9\"", '–', '10,300 lb (formula)', '14 tons; 6 logs', ''),
 ('SV log 15 (22 ft, 15 t)', 10, 'Sumpter Valley log flat, Nos. 6250–6269', "22' 0\"", "6' 9\"", '–', '10,750 lb (formula)', '15 tons; 7 logs', ''),
 ('SV log 10 (26 ft, 12 t)', 11, 'Sumpter Valley log flat, Nos. 6010–6017', "26' 0\"", "6' 9\"", '–', '9,650 lb (formula)', '12 tons; 5 logs', ''),
 ('SV log 15 (26 ft, 14 t)', 12, 'Sumpter Valley log flat, Nos. 6020–6049', "26' 0\"", "6' 9\"", '–', '10,600 lb (formula)', '14 tons; 6 logs', ''),
 ('SV log 15 (26 ft, 15 t)', 13, 'Sumpter Valley log flat, Nos. 6050–6069', "26' 0\"", "6' 9\"", '–', '11,100 lb (formula)', '15 tons; 7 logs', ''),
 ('SV log 10 (26 ft 9 in, 12 t)', 16, 'Sumpter Valley log flat, Nos. 6110–6114', "26' 9\"", "6' 9\"", '–', '9,700 lb (formula)', '12 tons; 5 logs', ''),
 ('SV log 15 (26 ft 9 in, 14 t)', 16, 'Sumpter Valley log flat, Nos. 6120–6126', "26' 9\"", "6' 9\"", '–', '10,700 lb (formula)', '14 tons; 6 logs', ''),
 ('SV lumber 27 ft 12 t', 12, 'Sumpter Valley lumber flat, No. 7010', "27' 0\"", "6' 9\"", '–', '9,700 lb (formula)', '12 tons', ''),
 ('SV lumber 27 ft 15 t', 13, 'Sumpter Valley lumber flat, Nos. 7050–7061', "27' 0\"", "7' 0\"", '–', '11,200 lb (formula)', '15 tons', 'loads like Flat 15'),
 ('SV wood flat (30 ft)', 19, 'Sumpter Valley wood flat, Nos. 5320–5351', "30' 0\"", "6' 9\"", '–', '10,950 lb (formula)', '14 tons', ''),
 ('SV lumber 30 ft 14 t', 19, 'Sumpter Valley lumber flat, Nos. 7320–7338', "30' 0\"", "7' 0\"", '–', '10,950 lb (formula)', '14 tons', ''),
 ('SV lumber 30 ft 15 t', 21, 'Sumpter Valley lumber flat, Nos. 7350–7352', "30' 0\"", "7' 0\"", '–', '11,450 lb (formula)', '15 tons', 'loads like Flat 15'),
 ('SV lumber 30 ft 20 t', 23, 'Sumpter Valley lumber flat, Nos. 7371–7399', "30' 0\"", "7' 6\"", '–', '13,950 lb (formula)', '20 tons', 'loads like Flat 20'),
]
t = find('| Slot | Prototype | Length'); e = tend(t)
rows = []; unused = []; seen = set()
for r in L[t+2:e]:
    c = r.split('|'); k = c[1].strip()
    if k in SPECIAL: rows.append((6, SPECIAL[k])); seen.add(k); continue
    if k in UNUSED: c[1] = ' '+k+' '; c[11] = ' '+UNUSED[k]+' '; unused.append('|'.join(c)); seen.add(k); continue
    if k not in M: print('UNMAPPED', k); rows.append((99, r)); continue
    name, lv, w, cap, fl = M[k]; seen.add(k)
    c[1] = ' '+name+' '
    if w: c[6] = ' '+w+' '
    if cap: c[7] = ' '+cap+' '
    if fl: c[11] = ' '+(fl + ('; ' + c[11].strip() if c[11].strip() else ''))+' '
    c.insert(2, ' '+(str(lv) if lv else '–')+' ')
    rows.append((lv if lv else 90, '|'.join(c)))
for (n, lv, proto, ln, wd, ht, wt, cap, fl) in NEW:
    rows.append((lv, f"| {n} | {lv} | {proto} | {ln} | {wd} | {ht} | {wt} | {cap} | – | – | hand brake only (as built); air later | {('1917 register; year range inferred' + ('; ' + fl if fl else '')) if n.startswith('SV') else fl} |"))
miss = (set(M) | set(SPECIAL) | set(UNUSED)) - seen
assert not miss, miss
rows.sort(key=lambda x: x[0])
head = ['| Car | Level | Prototype | Length | Width | Height | Empty weight | Capacity | Total wheelbase | Rigid wheelbase | Brakes | Flags |', '|'+'---|'*12]
block = head + [r for _, r in rows] + ['', '**Not used, deferred or candidates only** (rows kept for their figures):', '', L[t], L[t+1]] + unused
L[t:e] = block
# intro
i = find('> ⚠ **Partly superseded 2026-12-03.**')
L[i] = ('> **Rewritten 2026-12-03 by car name and ton class.** Car sizes S / M / L are retired. The table is in unlock order and matches the car list in [[Game Projects/Railroad Game/03-Content/Rolling Stock|Rolling Stock]] ("Cars by ton class"), which is the authority for load counts. Weights follow the two-step rule: a record where one exists, otherwise the capacity-and-length formula. Sumpter Valley (SV) rows are from the 1917 Official Railway Equipment Register (inside dimensions; build years inferred); outside dimensions and wheelbases for them are not sourced. Transcriptions: `06-Production/Working Record/Sources/`.')
out = '\n'.join(L)
out = out.replace('**Staked flats (decided 2026-11-28):** the staked flat is a **same-cost variant of the flat** (the same prototype with stakes fitted) at each size. Cordwood still rides only on the staked variant.',
                  '**Staked flats (decided 2026-11-28):** the staked flat is the same flat with stakes fitted, at the same cost. Cordwood still rides only on staked flats.')
# rename in the other tables
ren = {k: v[0] for k, v in M.items()}
ren.update({'Gondola low L': 'Gondola high 15', 'Combo M (Halls Valley)': 'Combination (*Halls Valley*)', 'Coach L (Geneva)': 'Coach L (*Geneva*)', 'Coach M (Señorita)': 'Coach M (*Señorita*)'})
L = out.split('\n')
for hdr in ('| Car | Length over couplers', '| Car | Axles | Truck centers'):
    t = find(hdr); e = tend(t)
    for j in range(t+2, e):
        c = L[j].split('|'); k = c[1].strip()
        if k in ren: c[1] = ' '+ren[k]+' '
        elif k in UNUSED: c[1] = ' '+k+' (not used) '
        L[j] = '|'.join(c)
t = find('| Car | Length over couplers')
L.insert(t, '*Old names replaced 2026-12-03. Cars added on 2026-12-02 (the Sumpter Valley cars, Flat 10 and 15, Box 10, Gondola low 10, Stock 10) have no over-coupler length yet; add about 2 ft 6 in to the body length as a working figure.*')
L.insert(t+1, '')
# derived values: recompute axle loads and rolling resistance from the new weights and ratings
W = {}
for _, r in rows:
    c = [x.strip() for x in r.strip('|').split('|')]
    m = re.search(r'([\d,]+) lb', c[6]); cap = re.search(r'([\d.]+) (?:short )?tons', c[7])
    if m: W[c[0]] = (int(m.group(1).replace(',', '')), float(cap.group(1)) if cap else None)
t = find('| Car | Axles | Truck centers'); e = tend(t)
def rr(lb, ax):
    st = lb/2000.0; R = 1.3 + 29.0/(st/ax); return f"{R:.1f} lb/ton ({R*st:.0f} lb)"
done = set()
for j in range(t+2, e):
    c = L[j].split('|'); k = c[1].strip()
    if k in W and c[2].strip().isdigit():
        ax = int(c[2]); lb, cap = W[k]; done.add(k)
        c[4] = f" {lb*0.00045359237/ax:.1f} t "; c[6] = ' '+rr(lb, ax)+' '
        if cap: c[5] = f" {(lb+cap*2000)*0.00045359237/ax:.1f} t "; c[7] = ' '+rr(lb+cap*2000, ax)+' '
        L[j] = '|'.join(c)
extra = []
for n, (lb, cap) in W.items():
    if n in done or cap is None or n.startswith(('Crane', 'Loader', 'Tank', 'Coach', 'Mail', 'Secure', 'Caboose', 'Combination')): continue
    ax = 4
    extra.append(f"| {n} | {ax} | – | {lb*0.00045359237/ax:.1f} t | {(lb+cap*2000)*0.00045359237/ax:.1f} t | {rr(lb, ax)} | {rr(lb+cap*2000, ax)} | – |")
L[e:e] = extra
L.insert(t, '*Axle loads and rolling resistance recalculated 2026-12-03 from the current weights and ratings; truck centers and centers of gravity are the earlier figures (none yet for the cars added on 2026-12-02).*'); L.insert(t+1, '')
out = '\n'.join(L)
for bad in (' S |', ' M |', ' L |', 'variant', 'L+'):
    for j, line in enumerate(out.split('\n')):
        if line.startswith('|') and bad in line.split('|')[1]+' |': print('NAME CHECK', bad, j+1, line[:80])
if '--dry' not in sys.argv: open(P, 'w', encoding='utf-8').write(out)
print('rows', len(rows), 'unused', len(unused), 'derived updated', len(done), 'added', len(extra))
