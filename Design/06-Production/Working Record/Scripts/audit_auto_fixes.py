"""Audit AUTO fixes that wait on no decision (2026-12-09).
Each edit is an exact replacement that must match the stated number of times, or the script stops before writing anything.
Usage: python3 audit_auto_fixes.py <vault root>"""
import os, re, sys
root = sys.argv[1]
files = {}
def get(p):
    if p not in files: files[p] = open(os.path.join(root, p), encoding='utf-8').read()
    return files[p]
def rep(p, old, new, n=1):
    s = get(p); c = s.count(old)
    if c != n: sys.exit(f'STOP: {p}: expected {n}, found {c}: {old[:90]!r}')
    files[p] = s.replace(old, new)

RS='03-Content/Rolling Stock.md'; CP='03-Content/Car Prototypes.md'; BN='02-Design/Balance Notes.md'
PE='02-Design/Progression and Economy.md'; ME='02-Design/Mechanics.md'; CL='03-Content/Content Lists.md'
CVLINK='[[03-Content/Cargo Values#Prices from inputs (decided 2026-12-07; values for playtesting)|Cargo Values, "Prices from inputs"]]'

# C-01, C-02, V-02: Rolling Stock
rep(RS, '**big parlors** (46–48 seats, Ouray) ×2, **small parlors** (24 seats, Durango) ×3.',
    '**all parlors ×2.5** (Ouray 48 seats, Durango 24; changed 2026-12-07 from big parlors ×2 and small parlors ×3; base fare $20: Cargo Values, "Passengers and mail").')
rep(RS, '(zones: Map and world design; mileage rate: Economy model)', '(zones: Map and world design; mileage rate: Economy and growth)')
rep(RS, '| Passengers: big parlors (46–48 seats) fare ×2, small parlors (24 seats) ×3 |', '| Passengers: all parlors fare ×2.5 (2026-12-07; was big parlors ×2, small parlors ×3) |')
# C-04: Rolling Stock "Goods, units and prices"
rep(RS, 'Unit price = tier price per tonne × lot weight, except goods counted by the item and tier 0 ([[03-Content/Cargo Values|Cargo Values]]; prices as of 2026-12-02). Units per car are in "Cars by ton class" above; a full car is worth the unit price × its count.',
    'Prices come from inputs (decided 2026-12-07; ' + CVLINK + ') and are quoted per tonne: a lot pays the price × its weight, and bulk goods, logs, rails, beams and pipes are paid by the ton. Stagecoach and Automobile are priced each, passengers by the head and mail by the sack. Units per car are in "Cars by ton class" above.')
rep(RS, '| Good | Car | Unit | Price per unit |', '| Good | Car | Unit | Price ($ a tonne; 2026-12-07) |')
price = {'Logs':'$10','Cordwood':'$10','Lumber':'$17','Timber':'$17','Paper':'$30','Books':'$63','Iron Ore':'$11','Copper Ore':'$11',
 'Gold Ore':'$77','Coal':'$21','Pig Iron':'$61','Copper Ingots':'$154','Raw Copper':'$61','Copper Sheets':'$183','Steel Billet':'$103',
 'Steel Beams':'$103','Rails':'$131','Iron Pipes':'$80','Minecarts':'$97','Tools':'$125','Water':'$10','Crude Oil':'$28','Kerosene':'$57',
 'Stagecoach':'about $1,170 each','Automobile':'about $2,880 each','Seeds':'$10','Grain':'$22','Hay Bales':'$21','Hops':'$37','Fruit':'$32',
 'Eggs':'$163','Canned Meat':'$120','Cattle':'$107','Chickens':'$102','Milk':'$63','Beer':'$31','Cheese':'$269','Raw Gold':'$303',
 'Gold Ingots':'$910','Passengers':'$20 base fare a passenger (2026-12-07); one multiplier per car (Cargo Values, "Passengers and mail")',
 'Mail':'$6 a sack (2026-12-07)'}
s = get(RS); a = s.index('## Goods, units and prices'); b = s.index('## Car types and what they carry')
sec = s[a:b].split('\n'); done = set()
for i, l in enumerate(sec):
    m = re.match(r'^\| ([^|]+?) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$', l)
    if m and m.group(1) in price:
        sec[i] = f'| {m.group(1)} | {m.group(2)} | {m.group(3)} | {price[m.group(1)]} |'; done.add(m.group(1))
if done != set(price): sys.exit(f'STOP: price rows missing {set(price)-done}')
files[RS] = s[:a] + '\n'.join(sec) + s[b:]
rep(RS, 'Changed by the price moves of 2026-12-02: Books $110 → $85; Fruit $38 → $50; Hops $53 → $41; Rails $170 → $131; Cattle $113 → $87; Milk $87 → $113; Cheese $65 → $110.',
    'Until 2026-12-07 this table held tier prices per unit; they are superseded (Cargo Values).')
# C-01: Car Prototypes parlors; C-21
rep(CP, 'big parlor (fare ×2)', 'big parlor (fare ×2.5, 2026-12-07)')
rep(CP, 'small parlor (fare ×3)', 'small parlor (fare ×2.5, 2026-12-07)')
rep(CP, 'outside dimensions and wheelbases for them are not sourced.', 'their outside dimensions and wheelbases were added 2026-12-05 from rules measured on the 1917 register (estimates where only inside sizes exist).')
rep(CP, '**Box cars top out at 30 ft (no XL box; decided 2026-11-28; the general 30 ft limit was dropped 2026-12-05, so longer cars may be reconsidered).**',
    "**The 30 ft limit on box cars (2026-11-28) was dropped 2026-12-05: curve limits and each car's figures decide.**")
rep(CP, 'at 31 ft 6 in this car breaks the 30 ft rule (of the candidates only NCNG No. 181, 28 ft, fits);', 'its 31 ft 6 in length no longer rules it out (the 30 ft rule was dropped 2026-12-05);')
# C-02, C-04, C-05, C-22: Balance Notes
rep(BN, 'Prices climb gently through the tiers, so early goods stay cheap.', 'Prices climb gently along the chains, so early goods stay cheap.')
rep(BN, """payment          = units delivered × price per unit × (1 − penalties)
                   (weather 20% + spoilage 20%, added; no distance term)
full-car value   = units per car × price per unit
price per unit   = tier price per tonne × lot weight
                   (goods counted by the item and tier 0 goods: tier price per unit)
units per car    = car capacity ÷ lot weight (whichever of weight or volume fills first)
score            = chain depth + log2(raw units) + type bonus − 0.25 × uses (uses capped at 4)
price tier       = goods placed by score, at most 4 per tier; overflow moves up a tier""",
"""payment          = tonnes delivered × price per tonne × (1 − penalties)
                   (Stagecoach and Automobile each, passengers by the head, mail by the sack)
                   (weather 20% + spoilage 20%, added; no distance term)
full-car value   = tonnes per car × price per tonne
price per tonne  = 10 × (cost × group factor ÷ 10)^0.7, then the bulk, freshness,
                   precious and craft factors
cost             = 1.25 × value of the inputs (materials, fuel, supplies),
                   split between co-products by value share
                   (raw anchors $10 a tonne; ground goods $10 + supplies ÷ 10)
units per car    = car capacity ÷ lot weight (whichever of weight or volume fills first)""")
rep(BN, 'Scoring terms are defined in [[03-Content/Cargo Values|Cargo Values]].', 'Every term and factor is defined in ' + CVLINK + ' (decided 2026-12-07).')
rep(BN, '| Tier prices | [[03-Content/Cargo Values\\|Cargo Values]] | Value of each good |', '| Group factors and the value curve | [[03-Content/Cargo Values\\|Cargo Values]] | Value of each good from its inputs |')
rep(BN, '| Fixed prices | [[03-Content/Cargo Values\\|Cargo Values]] | Stagecoach, Automobile, gold goods |', '| Raw anchors; bulk, freshness, precious and craft factors | [[03-Content/Cargo Values\\|Cargo Values]] | Raw goods; light or bulky goods; Milk, Eggs, Fruit; gold and silver; Stagecoach and Automobile |')
rep(BN, '| How much hauling each output needs |', '| How much hauling each output needs, and its price |')
rep(BN, '| Coal supply | Every 2 Coal needs 1 Lumber + 1 Cattle + 1 Minecarts (~5 raw units per Coal), yet Coal is the most-used fuel and input |',
    '| Coal supply | Coal Mine supplies by size (2026-12-07): props at Small, Tools from Medium, Minecarts at Large; Coal is the most-used fuel and input |')
rep(BN, 'a Tank 5 of Water $30;', 'a Water tank 1,000 gal of Water about $38 (3.8 t at $10 a tonne);')
rep(BN, '| Passenger value | Single $10 value for now; meant to vary later | Passenger design pass |',
    '| Passenger fares | $20 base fare and one multiplier per car (2026-12-07, Cargo Values); check coach and parlor earnings per trip against freight | First economy playtest |')
rep(BN, 'against the ~10 min per round trip the level curve assumed;', 'against the 15–20 min one-way starter trips the level curve assumes;')
s = get(BN); i = s.index('| Small high-wall gondolas (East Broad Top 7) |'); j = s.index('\n', i); files[BN] = s[:i] + s[j+1:]
rep(BN, "| 2026-11-28 | Tiers placed by recipe score; prices per tonne; hand-truck lots capped at 1 t | Historical values made easy goods (Books, Tools, Cheese, Hops) too valuable | Top non-gold L car is Copper Sheets ($4,500); Books $2,646, Tools $2,034 |",
    "| 2026-11-28 | Tiers placed by recipe score; prices per tonne; hand-truck lots capped at 1 t | Historical values made easy goods (Books, Tools, Cheese, Hops) too valuable | Top non-gold L car is Copper Sheets ($4,500); Books $2,646, Tools $2,034 |\n| 2026-12-09 | Formulas, levers and watch list brought onto prices from inputs (decided 2026-12-07); stale rows dropped | Vault audit (C-02, C-04, C-05, C-22) | – |")
# C-04, C-11: Progression and Economy
rep(PE, """payment = units delivered × cargo value per unit
```
- **Value per unit:** set per price tier (see [[03-Content/Cargo Values|Cargo Values]]). A unit is defined per good: 1 log (2 t), 1 t of ore, a 0.75 t case lot, 1 coach, and so on. How many units fit on each car is in the loading table.""",
"""payment = amount delivered × price × (1 − penalties)
```
- **Price (decided 2026-12-07):** set from the good's inputs (""" + CVLINK + """) and quoted per tonne; a lot pays the price × its weight, and bulk goods, logs, rails, beams and pipes are paid by the ton (2026-12-05). Stagecoach and Automobile are priced each, passengers by the head ($20 base fare) and mail by the sack ($6). Replaces the price tiers of 2026-11-28. How much fits on each car is in Rolling Stock.""")
rep(PE, 'a large coach at 44–52 passengers, 132–156,', 'a large coach at 46–48 passengers, 138–144,')
# C-04, C-07: Content Lists
rep(CL, 'How goods are priced: pricing rules, the recipe scores table and price tiers.', 'How goods are priced: prices from inputs (2026-12-07), the price table, passenger fares and mail.')
rep(CL, 'The 59 engines as built', 'The 55 engines as built')
# C-07
rep('03-Content/Hauling Benchmarks.md', 'The table covers the 59-engine as-built roster;', 'The table covers the 55-engine as-built roster;')
rep('03-Content/Locomotive Roster.md', 'Per-engine figures (59 engines,', 'Per-engine figures (55 engines,')
# C-10
rep('03-Content/Unlocks by Level.md', 'expected at about levels 3, 12 and 18 (see', 'expected at about levels 3, 12, 18 and 29 (H2 to H5; see')
RP='06-Production/Road to Playtest.md'
rep(RP, 'the crane tier thresholds (30 / 1,000 / 2,400 points)', 'the crane tier thresholds (30 / 1,000 / 2,400 / about 6,500 points, H2 to H5)')
# C-18
rep(RP, '- [ ] Town growth from passengers\n', '- [x] Town growth from passengers: decided 2026-12-06 (passenger slots in settlement growth; Progression and Economy)\n')
rep(ME, '- Possible: transferring some number of passengers causes a **town to grow** (effect undecided).',
    '- **Town growth from passengers (decided 2026-12-06):** settlements grow through delivery slots, passengers among them (Village → Town: 2 regular + 1 premium; Town → City: 4 regular + 2 premium + 1 luxury): [[02-Design/Progression and Economy#Industry and settlement growth (Economy and growth chat, 2026-12-06)|Progression and Economy]].')
rep(ME, '| Town growth from transferring passengers: what effect would it have? | idea |', '| Town growth from transferring passengers: decided 2026-12-06 (passenger slots in settlement growth; Progression and Economy) | decided |')
# C-08
rep(ME, '- **Idea (deferred):** cargo can spoil if loaded on the wrong type of car (e.g. open to the weather) and not delivered before bad weather hits. Not for now.',
    '- **Idea (deferred):** spoilage timed to bad weather (cargo spoiling only if bad weather hits before delivery). Not for now. The flat penalties are decided: 20% off for roofed goods in open cars and 20% off for perishables outside a reefer, added (2026-12-06; E2c and Progression and Economy, "Payment").')
# C-20
rep(ME, 'An **industry speed slider** lets players run industries faster or slower.',
    'An **industry speed slider** lets players run industries faster or slower. **Superseded 2026-12-07 (Production and prices): production pace is now set in tonnes on 15-ton car loads ([[03-Content/Goods and Production#Basis|Goods and Production, "Basis"]]); the L-car figures above are history.**')
# V-02
rep(ME, '(both penalties: Economy model chat)', '(both penalties 20%, decided 2026-12-06 by the Economy and growth chat: Progression and Economy, "Payment")')
# C-23: "Status: idea" -> "partly decided" in sections that hold dated decisions or directions
L = get(ME).split('\n'); heads = [i for i, l in enumerate(L) if l.startswith('#')] + [len(L)]; changed = []
for k in range(len(heads) - 1):
    i, j = heads[k], heads[k + 1]
    body = '\n'.join(L[i:j])
    if re.search(r'(decided|direction)[^\n]{0,40}2026-1\d-\d\d', body):
        for n in range(i, j):
            if L[n] == '- **Status:** idea':
                L[n] = '- **Status:** partly decided'; changed.append(L[i][:40])
files[ME] = '\n'.join(L); print('C-23 sections:', len(changed), changed)
# C-12
rep('01-Concept/One-Pager.md', '- **No loans, no debt, no stock market, no in-game clock.** The day/night cycle is just for immersion.',
    '- **No loans, no debt, no stock market, no time pressure or deadlines.** The in-game calendar (Mechanics C1b) and the day/night cycle are there for atmosphere only.')
# C-25
rep('03-Content/Engine Data.md', '### Brakes (direction decided; per-engine research pending)', '### Brakes (decided; per-engine values in the table)')
# V-06
NW='05-Technical/Networking.md'
rep(NW, '- **The host simulates every moving train**', '- **The server simulates every moving train**')
rep(NW, 'Physics runs at its own rate on the host regardless.', 'Physics runs at its own rate on the server regardless.')
rep(NW, 'The host still simulates everything that moves.', 'The server still simulates everything that moves.')
# V-07
rep('06-Production/Scope and Roadmap.md', '(wear units, derailments, repairs)', '(Durability Units, derailments, repairs)')
# W-03, W-04 (vault copy)
rep('06-Production/Working Record/Folder Guide.md', '(sections 1–25)', '(sections 1–29)')
rep('06-Production/Working Record/Brainstorm Record - Ideas Only.md', 'or when your Working Record row points here.', 'or when your topic note\'s "Start reading" list points here.')
# L-04
HM='00-Index/00 Home.md'
rep(HM, '- 🔹 [[01-Concept/Competitive Analysis|Competitive Analysis]]\n',
    '- 🔹 [[01-Concept/Competitive Analysis|Competitive Analysis]]\n- 🔹 [[01-Concept/Feature Comparison|Feature Comparison]]: rivals against our plan, system by system\n- 🔹 [[01-Concept/Century of Steam Profile|Century of Steam Profile]]: the closest rival, how it is meant to play\n- 🔹 [[01-Concept/Payment and Track Laying Research|Payment and Track Laying Research]]: how rivals pay by distance and lay track\n')
rep(HM, '- ⭐ [[06-Production/Road to Playtest|Road to Playtest]]: everything left before the first playtest\n',
    '- ⭐ [[06-Production/Road to Playtest|Road to Playtest]]: everything left before the first playtest\n- ⭐ [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]: what the first build tests and leaves out\n- ⭐ [[06-Production/Working Record/Start Here|Working Record: Start Here]]: the topic claim table every chat starts from; [[06-Production/Working Record/Folder Guide|Folder Guide]] and [[06-Production/Working Record/Working Rules|Working Rules]] explain the rest of the Working Record\n')
# V-09: frontmatter for Version History (created = its first snapshot row)
VH='06-Production/Version History/Version History.md'
s = get(VH)
if not s.startswith('---'):
    files[VH] = '---\ntype: production\nstatus: active\ntags: [gdd/production, gdd/version-history]\ncreated: 2026-12-03\n---\n\n' + s
for p, s in files.items():
    open(os.path.join(root, p), 'w', encoding='utf-8', newline='').write(s)
print('wrote', len(files), 'notes:', sorted(files))
