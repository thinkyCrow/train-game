# Passenger and express car lineup (2026-12-05). Usage: python3 passenger_patch.py <Railroad Game folder>
import sys, re
B = sys.argv[1]
def F(f, i=0): return f + i / 12
def fmt(x):
    f = int(x + 1e-9); i = round((x - f) * 12, 2)
    if abs(i - 12) < 1e-6: f += 1; i = 0
    s = f"{i:g}".replace('.5', '½').replace('.25', '¼').replace('.75', '¾')
    if s.startswith('0½') or s.startswith('0¼') or s.startswith('0¾'): s = s[1:]
    return f"{f}' {s}\""
def rr(w, ax): return 1.3 + 29 / (w / 2000 / ax)
def edit(p, reps):
    t = open(p, encoding='utf-8').read()
    for a, b in reps:
        n = t.count(a); assert n == 1, (p, a[:70], n); t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)

BR_OLD = 'straight air + hand (later automatic air)'
BR_AIR = 'automatic air + hand'
E = '(est., −10 ft rule)'
# name, level, prototype, length, width, height, weight, capacity, total wb, rigid wb, brakes, flags,
# derived: (axles, truck centres ft, weight lb, load short tons or None, floor ft, top ft), over couplers
cars = [
 ('Combination (#23/#25)', 2, 'DSP&P combines #23 and #25 (Bowers, Dure & Co., 1874, built for the AT&SF; to the DSP&P in 1880)',
  "35' 0\" (40' 0\" over buffers)", "8' 0\"", "9' 0\" body, 34\" above rails", '32,000 lb (DSP&P folio, about 1906)',
  '24 seats (6 rows of 2+2) and a baggage end; game load waits for the loading discussion', "30' 3\"", "5' 0\"", BR_OLD,
  'replaces Halls Valley (2026-12-05); figures from the DSP&P combination table (ross-crain.com, folios about 1906); truck centres 25\' 3" printed; one page dates the pair 1879',
  (4, F(25, 3), 32000, None, F(2, 10), F(2, 10) + 9), "40' 0\" (over buffers)"),
 ('Coach (ex-AT&SF)', 4, 'DSP&P coaches #16, 17, 22 and 24 (Bowers & Dure, 1879, ex-AT&SF; bought 1880)',
  "35' 0\" (42' 6\" over buffers)", "8' 0\"", "8' 11\" body, 36\" above rails", '34,000 lb (17 tons, DSP&P class table)',
  'seats not printed; game load waits for the loading discussion', "30' 0\"", "5' 0\"", BR_OLD,
  'the small coach; replaces Coach L at level 4 so the smaller coach comes first (2026-12-05); 26 in wheels; truck centres 25\' 0" printed',
  (4, 25.0, 34000, None, 3.0, 3.0 + F(8, 11)), "42' 6\" (over buffers)"),
 ('Coach (D&RG 280)', 5, 'D&RG coach 280 (Jackson & Sharp 1880, built as No. 56 Rico; preserved at the Colorado Railroad Museum)',
  "38' 4\"", "7' 11½\"", "12' 1½\" overall", '33,700 lb (1923 roster)', '44 seats (1923); game load waits for the loading discussion',
  "33' 4\" " + E, "5' 0\" (est.)", BR_AIR,
  'the large coach; replaces Señorita (2026-12-05), which came from the same Jackson & Sharp order of 1880–82; sisters 284 (1880), 291, 292 and 307 (1881) in the 1923 roster',
  (4, F(28, 4), 33700, None, 3.1, F(12, 1.5)), "44' 4\" (est.)"),
 ('Mail (D&RG 119)', 5, 'D&RG mail and baggage car 119 (Billmeyer & Small 1882, built as D&RG 20)',
  "45' 11½\"", "8' 0\"", "12' 5\" overall", '42,300 lb (1923 roster)', 'game load waits for the loading discussion',
  "40' 11½\" " + E, "5' 0\" (est.)", BR_AIR,
  'the real car behind the earlier "Billmeyer & Small mail car, 1882" estimate (2026-12-05); its 1923 length may include rebuilding',
  (4, F(35, 11.5), 42300, 12, 3.1, F(12, 5)), "51' 11½\" (est.)"),
 ('Mail (D&RG 53)', 7, 'D&RG mail and baggage car 53 (D&RG 1885; later a cook car)',
  "38' 6\"", "8' 0½\"", "12' 1½\" overall", '34,800 lb (1923 roster)', 'game load waits for the loading discussion',
  "33' 6\" " + E, "5' 0\" (est.)", BR_AIR, 'second mail car (2026-12-05)',
  (4, F(28, 6), 34800, 12, 3.1, F(12, 1.5)), "44' 6\" (est.)"),
 ('Combination (Auraria)', 8, 'DSP&P combine #1 Auraria (Hallack Lumber Co., Denver, 1874)',
  "34' 9\" (39' 8\" over buffers)", "7' 7\"", "8' 11\" body, 37\" above rails", '26,600 lb (DSP&P folio, about 1906)',
  'about 15 seats (5 rows of 2+1) and a baggage end; game load waits for the loading discussion', "29' 3\"", "5' 0\"", BR_OLD,
  'small combination (2026-12-05); truck centres 24\' 3" printed',
  (4, F(24, 3), 26600, None, F(3, 1), F(3, 1) + F(8, 11)), "39' 8\" (over buffers)"),
 ('Coach (Denver)', 14, 'DSP&P coach #2 Denver (Hallack Lumber Co., Denver, 1874; burned 1880)',
  "34' 9\" (39' 8\" over buffers)", "7' 7\"", "8' 11\" body, 37\" above rails", '26,000 lb (13 tons, DSP&P class table)',
  'seats not printed; game load waits for the loading discussion', "29' 3\"", "5' 0\"", BR_OLD,
  'small coach variant (2026-12-05); truck centres 24\' 3" printed',
  (4, F(24, 3), 26000, None, F(3, 1), F(3, 1) + F(8, 11)), "39' 8\" (over buffers)"),
 ('Coach (Geneva)', 15, 'DSP&P coach #3 Geneva (Barney & Smith; delivered 29 June 1878)',
  "40' 5\" (48' 0\" over buffers)", "8' 0\"", "9' 0\" body, 37\" above rails", '30,000 lb (15 tons, DSP&P class table; 17 tons in 1912, 35,320 lb in 1916)',
  '21 seats in 1885, probably double benches (about 42 passengers); game load waits for the loading discussion', "35' 6\"", "5' 0\"", BR_OLD,
  'large coach variant (moved from level 4, 2026-12-05); truck centres 30\' 6" printed; 24 in wheels (1885)',
  (4, F(30, 6), 30000, None, F(3, 1), F(3, 1) + 9), "48' 0\" (over buffers)"),
 ('Parlor (Ouray)', 16, 'D&RG parlor car Ouray (one of six Pullman 10-section buffet sleepers, plan 178, ordered 1883; a parlor car from 1902)',
  "48' 0\"", "8' 2\"", "12' 6½\" overall", '41,500 lb (1923 roster)', '48 seats (1923); role and load wait for the loading discussion',
  "43' 0\" " + E, "5' 0\" (est.)", BR_AIR,
  'dated 1902, the year it became a parlor (rebuilt cars take the year they became that type; 2026-12-05); D&RG Folio 6 (1904), sheet 63',
  (4, 38.0, 41500, None, 3.1, F(12, 6.5)), "54' 0\" (est.)"),
 ('Parlor (Durango)', 17, 'D&RG parlor car Durango (built by Jackson & Sharp in 1880 as Coach 31 Señorita; a parlor by 1904)',
  "42' 0\"", "8' 1\"", "12' 5½\" overall", '47,400 lb (1923 roster)', '24 seats (1923); role and load wait for the loading discussion',
  "37' 0\" " + E, "5' 0\" (est.)", BR_AIR,
  'dated 1904: in D&RG Folio 6 (1904), sheet 64, so no later than 1904 (2026-12-05); keeps Señorita in the game as a parlor',
  (4, 32.0, 47400, None, 3.1, F(12, 5.5)), "48' 0\" (est.)"),
 ('Coach (Como)', 20, 'DSP&P coach #7 Como (South Park shops, September 1879)',
  "40' 4\" (45' 7\" over buffers)", "8' 0\"", "9' 2\" body, 37\" above rails", '34,000 lb (17 tons, DSP&P class table)',
  '23 seats in 1885; game load waits for the loading discussion', "35' 2\"", "5' 0\"", BR_OLD,
  'large coach variant (2026-12-05); truck centres 30\' 2" printed',
  (4, F(30, 2), 34000, None, F(3, 1), F(3, 1) + F(9, 2)), "45' 7\" (over buffers)"),
 ('Combination (#26)', 21, 'DSP&P combine #26 (Ohio Falls Car Co., 1879)',
  "40' 0\" (45' 1\" over buffers)", "8' 0\"", "9' 1\" body, 36\" above rails", '34,000 lb (DSP&P folio, about 1906)',
  '28 seats (7 rows of 2+2) and a baggage end (door 3\' 8½" × 5\' 5"); game load waits for the loading discussion', "35' 0\"", "5' 0\"", BR_OLD,
  'large combination (2026-12-05); truck centres 30\' 0" printed',
  (4, 30.0, 34000, None, 3.0, 3.0 + F(9, 1)), "45' 1\" (over buffers)"),
 ('Coach (Pullman)', 23, 'DSP&P coaches #27 and #28 (Pullman, 1884)',
  "42' 0\" (49' 6\" over buffers)", "8' 2\"", "9' 0\" body, 39\" above rails", '40,000 lb (20 tons, DSP&P class table)',
  'seats not printed; game load waits for the loading discussion', "32' 10\"", "5' 6\"", BR_OLD,
  'largest coach (2026-12-05); truck centres 27\' 4" printed',
  (4, F(27, 4), 40000, None, F(3, 3), F(3, 3) + 9), "49' 6\" (over buffers)"),
 ('Open observation (Royal Gorge)', 30, 'D&RG open observation car Royal Gorge (No. 500, originally No. 100; D&RG Folio 6 (1904), sheet 58)',
  "35' 11\"", "8' 0⅝\"", "5' 11½\" overall (open car, no full roof)", '34,300 lb (1923 roster)', '48 seats (1923); role and load wait for the loading discussion',
  "30' 11\" " + E, "5' 0\" (est.)", BR_AIR,
  'dated 1904 (in the 1904 folio, so no later than; 2026-12-05); takes the level 30 slot that Secure express L held',
  (4, F(25, 11), 34300, None, 3.1, F(5, 11.5)), "41' 11\" (est.)"),
]
replace_in_place = {
 'Secure express': ['Secure express', 7, 'D&RG baggage car No. 123 (1881; D&RG Folio 6, sheet 9)', "36' 0\" (1923 roster; the earlier 40' 0\" was over the platforms)", "8' 1\"", "12' 8\" overall", '32,400 lb (1923 roster)', '12 tons / ~1,850 cu ft + safe and guard', "31' 0\" " + E, "5' 0\" (est.)", BR_AIR, 'decided: guarded baggage-express; figures from the 1923 roster (2026-12-05); the 1881 date is from the earlier record, not confirmed; the preserved car shown as 123 was found to be 118'],
 'Secure express L': ['Secure express L', 22, 'D&RG baggage car 165 (D&RG 1883, built as the third No. 17)', "38' 6\"", "8' 1\"", "12' 7\" overall", '33,300 lb (1923 roster)', '15 tons / room for guards', "33' 6\" " + E, "5' 0\" (est.)", BR_AIR, 'decided: guarded baggage-express; replaces No. 164, which has no build year, and moves from level 30 to level 22 (2026-12-05); sister car 168 (ex-20, 1883)'],
}
retire = ['Combination', 'Coach L (*Geneva*)', 'Coach M (*Señorita*)', 'Mail']
retire_note = {'Combination': 'Halls Valley combination (not used; replaced by Combination (#23/#25) 2026-12-05: its layout as a combine is unknown)',
               'Coach L (*Geneva*)': 'Coach L Geneva, earlier figures (not used; Geneva now has sourced figures as Coach (Geneva), 2026-12-05)',
               'Coach M (*Señorita*)': 'Señorita coach (not used; no sourced figures; the car itself appears as Parlor (Durango), 2026-12-05)',
               'Mail': 'Billmeyer & Small mail car estimate (not used; the real car is Mail (D&RG 119), 2026-12-05)'}
# ---------------- Car Prototypes
p = B + '/03-Content/Car Prototypes.md'; t = open(p, encoding='utf-8').read()
lines = t.split('\n')
# main table = first table after the intro (before first '## ' heading); not-used table follows "**Not used"
first_h = next(i for i, l in enumerate(lines) if l.startswith('## '))
main_rows = [i for i in range(first_h) if lines[i].startswith('| ') and lines[i].count('|') == 13]
retired_rows = []
newlines = list(lines)
for i in main_rows:
    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
    if cells[0] in replace_in_place:
        newlines[i] = '| ' + ' | '.join(str(x) for x in replace_in_place[cells[0]]) + ' |'
    elif cells[0] in retire:
        retired_rows.append(cells); newlines[i] = None
lines = [l for l in newlines if l is not None]
assert len(retired_rows) == 4, retired_rows
first_h = next(i for i, l in enumerate(lines) if l.startswith('## '))
main_rows = [i for i in range(first_h) if lines[i].startswith('| ') and lines[i].count('|') == 13]
def lvl(i):
    c = [x.strip() for x in lines[i].strip().strip('|').split('|')]
    try: return int(c[1])
    except: return None
for c in sorted(cars, key=lambda x: x[1], reverse=True):
    rows = [i for i in range(first_h) if lines[i].startswith('| ') and lines[i].count('|') == 13 and lvl(i) is not None]
    after = max([i for i in rows if lvl(i) <= c[1]])
    lines.insert(after + 1, '| ' + ' | '.join(str(x) for x in c[:12]) + ' |')
    first_h += 1
# retired rows into the not-used table (11 columns: slot + no level)
nu = next(i for i, l in enumerate(lines) if l.startswith('**Not used, deferred or candidates only**'))
hdr = next(i for i in range(nu, len(lines)) if lines[i].startswith('|---'))
end = hdr + 1
while end < len(lines) and lines[end].startswith('|'): end += 1
for cells in retired_rows:
    row = [retire_note[cells[0]]] + cells[2:]
    lines.insert(end, '| ' + ' | '.join(row) + ' |'); end += 1
t = '\n'.join(lines)
# over couplers
oc_reps = [("| Secure express | 45' 6\" |", "| Secure express | 42' 0\" (est.: over sills + 6 ft) |"),
           ("| Secure express L | 48' 0\" |", "| Secure express L | 44' 6\" (est.: over sills + 6 ft) |"),
           ("| Combination (*Halls Valley*) | 45' 6\" |", "| Halls Valley combination (not used) | 45' 6\" |"),
           ("| Coach L (*Geneva*) | 45' 6\" |", "| Coach L Geneva, earlier figures (not used) | 45' 6\" |"),
           ("| Coach M (*Señorita*) | 40' 6\" |", "| Señorita coach (not used) | 40' 6\" |"),
           ("| Mail | 45' 6\" |", "| Billmeyer & Small mail car estimate (not used) | 45' 6\" |")]
for a, b in oc_reps:
    assert t.count(a) == 1, a; t = t.replace(a, b)
anchor = "| Crane, heavy (Derrick OZ) | 30' 8\" (car body; boom overhangs) |"
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + '\n' + '\n'.join(f"| {c[0]} | {c[13]} |" for c in cars) +
              "\n| *Note (2026-12-05)* | DSP&P cars: length over buffers taken as length over couplers; D&RG cars: over sills + 6 ft (estimate, from the DSP&P cars' 4 ft 11 in – 7 ft 7 in margins) |")
# derived values
def drow(name, d, passenger=True):
    ax, tc, w, load, floor, top = d
    ale = w / ax / 2204.6; e = rr(w, ax)
    if load:
        wl = w + load * 2000; all_ = f"{wl / ax / 2204.6:.1f} t"; l = rr(wl, ax); ls = f"{l:.1f} lb/ton ({l * wl / 2000:.0f} lb)"
    else:
        all_ = '–'; ls = '–'
    cog = 0.35 * 1.0 + 0.65 * (floor + (top - floor) / 3)
    return f"| {name} | {ax} | {tc:.1f} ft | {ale:.1f} t | {all_} | {e:.1f} lb/ton ({e * w / 2000:.0f} lb) | {ls} | ~{cog:.1f} ft |"
lines = t.split('\n'); out = []; sec = None; inserted = False
for l in lines:
    if l.startswith('## '): sec = l
    if sec and sec.startswith('## Derived') and l.startswith('| '):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if c[0] == 'Combination': l = l.replace('| Combination |', '| Halls Valley combination (not used) |', 1)
        elif c[0] == 'Coach L (*Geneva*)': l = l.replace('| Coach L (*Geneva*) |', '| Coach L Geneva, earlier figures (not used) |', 1)
        elif c[0] == 'Coach M (*Señorita*)': l = l.replace('| Coach M (*Señorita*) |', '| Señorita coach (not used) |', 1)
        elif c[0] == 'Mail': l = l.replace('| Mail |', '| Billmeyer & Small mail car estimate (not used) |', 1)
        elif c[0] == 'Secure express': l = drow('Secure express', (4, 26.0, 32400, 12, 3.1, F(12, 8)))
        elif c[0] == 'Secure express L': l = drow('Secure express L', (4, 28.5, 33300, 15, 3.1, F(12, 7)))
    out.append(l)
t = '\n'.join(out)
anchor = [l for l in t.split('\n') if l.startswith('| SV lumber 30 ft 20 t | 4 |')]
assert len(anchor) == 1
t = t.replace(anchor[0], anchor[0] + '\n' + '\n'.join(drow(c[0], c[12]) for c in cars))
note_old = "the two East Broad Top cars corrected to 2 axles (4-wheel cars)."
assert t.count(note_old) == 1
t = t.replace(note_old, note_old + " Passenger and express cars added or refigured the same day from the DSP&P folios and class table and the 1923 roster; their centre of gravity uses the body from the floor (body above rails) to the body top or overall height.")
open(p, 'w', encoding='utf-8').write(t); print('Car Prototypes ok')

# ---------------- Rolling Stock
edit(B + '/03-Content/Rolling Stock.md', [
 ("| Combination | 2 | – | unchanged | Passengers and Mail |",
  "| Combination (#23/#25) | 2 | 1874 | 32,000 D | DSP&P; Passengers and Mail |\n| Combination (Auraria) | 8 | 1874 | 26,600 D | DSP&P |\n| Combination (#26) | 21 | 1879 | 34,000 D | DSP&P |"),
 ("| Coach L (*Geneva*) / Coach M (*Señorita*) | 4 / 5 | – | ~26,000 / ~23,000 E | as-built estimates |",
  "| Coach (ex-AT&SF) | 4 | 1879 | 34,000 D | small coach; DSP&P |\n| Coach (D&RG 280) | 5 | 1880 | 33,700 R | large coach; Jackson & Sharp |\n| Coach (Denver) | 14 | 1874 | 26,000 D | small coach; DSP&P |\n| Coach (Geneva) | 15 | 1878 | 30,000 D | large coach; DSP&P |\n| Coach (Como) | 20 | 1879 | 34,000 D | large coach; DSP&P |\n| Coach (Pullman) | 23 | 1884 | 40,000 D | large coach; DSP&P |\n| Parlor (Ouray) | 16 | 1902 | 41,500 R | dated by conversion |\n| Parlor (Durango) | 17 | 1904 | 47,400 R | ex-Coach 31 Señorita; dated by the 1904 folio |\n| Open observation (Royal Gorge) | 30 | 1904 | 34,300 R | dated by the 1904 folio |"),
 ("| Mail | 5 | 1882 | ~23,500 E | |", "| Mail (D&RG 119) | 5 | 1882 | 42,300 R | Billmeyer & Small |\n| Mail (D&RG 53) | 7 | 1885 | 34,800 R | |"),
 ("| Secure express / Secure express L | 7 / 30 | – | ~25,000 / ~26,500 E | |", "| Secure express (D&RG 123) / Secure express L (D&RG 165) | 7 / 22 | 1881 / 1883 | 32,400 / 33,300 R | |"),
 ("Weights: **S** = sourced as built, **R** = 1923 roster record, **F** = formula (estimate), **E** = other estimate.",
  "Weights: **S** = sourced as built, **R** = 1923 roster record, **D** = DSP&P folio or class-table record, **F** = formula (estimate), **E** = other estimate."),
 ("- **Passenger coaches:** Coach M (*Señorita*) 28–36 passengers, Coach L (*Geneva*) 44–52. The small 4-wheel passenger-line cars are deferred.",
  "- **Passenger coaches:** small coaches (ex-AT&SF, Denver) 28–36 passengers, large coaches (D&RG 280, Geneva, Como, Pullman) 44–52, until the loading discussion sets loads (passenger lineup revised 2026-12-05; seats on record are in Car Prototypes). Parlors and the open observation car: role and load wait for the loading discussion. The small 4-wheel passenger-line cars are deferred."),
 ("- **Mail:** the **Combination** carries passengers and mail (~20 passengers + 16 sacks); the **Mail car** is mail only (30 sacks).",
  "- **Mail:** the **combinations** carry passengers and mail (~20 passengers + 16 sacks, in the baggage end); the **mail cars** (D&RG 119 and 53) are mail only (30 sacks)."),
 ("| Passengers | 1 passenger | Coach M 28–36; Coach L 44–52; Combination about 20 |",
  "| Passengers | 1 passenger | Small coaches 28–36; large coaches 44–52; combinations about 20; parlors and the open observation car wait for the loading discussion |"),
 ("| Mail | 1 sack | Combination 16; Mail car 30 |", "| Mail | 1 sack | Combinations 16; mail cars 30 |"),
 ("| **Combination** | Common on mixed and branch trains | Passengers + Mail |",
  "| **Combination** | Common on mixed and branch trains | Passengers + Mail |\n| **Parlor** | Extra-fare first-class cars with armchairs, often a buffet and an open observation platform | Passengers (role waits for the loading discussion) |\n| **Open observation** | Open-sided sightseeing cars for the canyons | Passengers (role waits for the loading discussion) |"),
])
p = B + '/03-Content/Rolling Stock.md'; t = open(p, encoding='utf-8').read()
m = re.search(r"- \*\*Year rule:\*\*[^\n]*\n", t); assert m
t = t[:m.end()] + "- **Passenger and express cars (decided 2026-12-05):** dated by **build year**; a rebuilt car takes the year it became that type (parlors); a listing in a dated folio counts as a no-later-than date. Sourced figures are used even when recorded after building (DSP&P folios and class table, about 1885–1916; D&RG 1923 roster), replacing the earlier as-built estimates. Truck centres = length over sills − 10 ft where none is printed (the DSP&P cars that print both: −9 ft 9 in to −10 ft 6 in).\n" + t[m.end():]
a = "- What cabooses are for beyond looks. Passenger cars and their loads (coach order, capacities) are now part of this branch (2026-12-05)."
assert t.count(a) == 1
t = t.replace(a, "- What cabooses are for beyond looks. Passenger lineup decided 2026-12-05 (Car Prototypes); seats, mail sacks, parlor and observation roles and the passenger car names wait for the loading and naming discussions.")
open(p, 'w', encoding='utf-8').write(t); print('Rolling Stock ok')

# ---------------- Unlocks by Level
edit(B + '/03-Content/Unlocks by Level.md', [
 ("| Combination (Passengers, Mail), Gondola medium 5,", "| Combination (#23/#25; Passengers, Mail), Gondola medium 5,"),
 ("| Oil tank 2,000 gal, Coach L (*Geneva*), Box 10 (St. Charles), Gondola high 10 |", "| Oil tank 2,000 gal, Coach (ex-AT&SF), Box 10 (St. Charles), Gondola high 10 |"),
 ("| Stock 10 (DSP&P), Coach M (*Señorita*), Flat 15, Mail |", "| Stock 10 (DSP&P), Coach (D&RG 280), Flat 15, Mail (D&RG 119) |"),
 ("| Secure express, Water tank 2,000 gal |", "| Secure express, Water tank 2,000 gal, Mail (D&RG 53) |"),
 ("| Flat 20, Gondola medium 20 |", "| Flat 20, Gondola medium 20, Combination (Auraria) |"),
 ("| Carter log 8, Oil tank 4,000 gal |", "| Carter log 8, Oil tank 4,000 gal, Coach (Denver) |"),
 ("| Caboose M, Caboose L |", "| Caboose M, Caboose L, Coach (Geneva) |"),
 ("| SV log 10 (26 ft 9 in), SV log 15 (26 ft 9 in), Gondola high 25 |", "| SV log 10 (26 ft 9 in), SV log 15 (26 ft 9 in), Gondola high 25, Parlor (Ouray) |"),
 ("| Drop-bottom 25, Box 25 (AC&F), Water tank 4,000 gal |", "| Drop-bottom 25, Box 25 (AC&F), Water tank 4,000 gal, Parlor (Durango) |"),
 ("| SV box 15 (29 ft 7 in) |", "| SV box 15 (29 ft 7 in), Coach (Como) |"),
 ("| SV lumber 30 ft 15 t |", "| SV lumber 30 ft 15 t, Combination (#26) |"),
 ("| Drop-bottom 25 with racks |", "| Drop-bottom 25 with racks, Secure express L (D&RG 165) |"),
 ("| SV lumber 30 ft 20 t |", "| SV lumber 30 ft 20 t, Coach (Pullman) |"),
 ("| 30 | 1928 | K-37 | Secure express L |", "| 30 | 1928 | K-37 | Open observation (Royal Gorge) |"),
 ("- ⚠ **Coach L (level 4) unlocks before Coach M (level 5)**, as decided in the car distribution, although smaller cars normally come first.",
  "- **Passenger and express cars revised 2026-12-05:** sourced prototypes dated by build year (parlors by conversion year, the 1904 folio as a no-later-than date); the small coach now comes first (level 4) and the large coach at level 5; variants of each type spread over the later levels; Parlor (Ouray) at 16, Parlor (Durango) at 17, Secure express L moved from 30 to 22, Open observation (Royal Gorge) at 30. Car names wait for the naming discussion."),
])
print('Unlocks ok')

# ---------------- Purchase Prices
edit(B + '/03-Content/Purchase Prices.md', [
 ("| Coach, M / L | $2,000 / $3,000 | |", "| Coach, small / large | $2,000 / $3,000 | small: ex-AT&SF, Denver; large: D&RG 280, Geneva, Como, Pullman (lineup 2026-12-05) |\n| Parlor / Open observation | not set | added 2026-12-05; price waits for passenger pacing and the loading discussion |"),
 ("| Combination (M) / Mail car (L) | $1,800 / $2,500 | |", "| Combination / Mail car | $1,800 / $2,500 | every combination; both mail cars (lineup 2026-12-05) |"),
])
print('Purchase Prices ok')
edit(B + '/02-Design/Progression and Economy.md', [("(e.g. Coach L 132–156 against", "(e.g. a large coach at 44–52 passengers, 132–156, against")])
print('Progression ok')
