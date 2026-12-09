# Consistency pass, 2026-12-03: Rolling Stock – old S / M / L sections replaced.
# Run on the device from the Railroad Game folder.
import sys
P = '03-Content/Rolling Stock.md'
s = open(P, encoding='utf-8').read()
def rp(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rp('(20 short tons, own boiler, rides its own trucks; level 12) |', '(20 short tons, own boiler, rides its own trucks). Train cranes are on pause (2026-12-02) and have no unlock level for now |')
rp('- **Car sizes S / M / L** (shorthand; they still map onto the era tiers). **L+** exists only for the drop-bottom ore car (~22.7–27.2 t).',
   '- **Cars are named by type and payload ton class** (5 / 8 / 10 / 15 / 20 / 25 / 35; decided 2026-12-02). The S / M / L car sizes are retired; see "Cars by ton class" below.')
rp('Grain stays at S 5 / M 12 / L 18.', 'Grain counts by car are in the load tables below.')
rp('Tank counts follow tank volume, the same for every liquid: **S water 4, S oil 7, M 10, L 17**.', 'Tank counts follow tank volume, the same for every liquid: **Tank 5 (water) 4, Tank 10 (oil) 7, Tank M 10, Tank L 17** units, until the tank-car redesign resets them (a water tank and an oil tank built on our own flats; decided 2026-12-02).')
rp('so **2 fit on an M flat** (~24\'3" on a 26 ft deck; Abbot-Downing shipped coaches two to a flat car). The **Automobile** is a Model T-size car (~11\'2" × 5\'6", ~1,200 lb): S 1, M 2, L 2.',
   'so two end to end need about 24 ft 2 in (Abbot-Downing shipped coaches two to a flat car). **Decided 2026-12-02: two ride the 26 ft 9 in flat (Flat 10 and Flat 15) and the 27 and 30 ft flats; one rides anything shorter.** The **Automobile** is a Model T-size car (~11\'2" × 5\'6", ~1,200 lb): **at most 2 per flat, whatever the deck length**, and 1 on the 17 ft Flat 5.')
rp('Loaded heights above rail: **Log S** 3 logs, 1 row, ~4 ft 10 in; **Log M** 6 logs, 2 rows, ~7 ft 6 in; **Log L** 7 logs, 3 rows (3 + 3 + 1), ~9 ft 4 in.',
   'Loaded heights above rail: 3 logs, 1 row, ~4 ft 10 in; 4 to 6 logs, 2 rows, ~7 ft 6 in; 7 logs, 3 rows (3 + 3 + 1), ~9 ft 4 in.')
rp('so a box car carries **S 6 / M 16 / L 24**.', 'so it loads like Fruit (see the load tables below).')
rp('- **Logs:** counts are reduced to match the 2 t weight, rounded up: an S car carries **3 logs** (slightly over 4.5 t is accepted). **S cars keep logs** (logs are meant as a starter route, with seeds and water as an alternative).',
   '- **Logs:** count = rating ÷ 2 t, rounded, capped at 7. The 5-ton flat carries **3 logs** (slightly over 4.5 t is accepted) and **keeps logs** (logs are meant as a starter route, with seeds and water as an alternative).')
rp('- **Passenger coaches:** M 28–36, L 44–52 passengers (no S coach, decided).', '- **Passenger coaches:** Coach M (*Señorita*) 28–36 passengers, Coach L (*Geneva*) 44–52. The small 4-wheel passenger-line cars are deferred.')
rp('- **Mail cars:** M is a combination car (passengers and mail); only L is a dedicated mail car. **Mail units are sacks** (about 30–40 kg each): M 16, L 30. The **M combination carries ~20 passengers + 16 sacks**; L is the dedicated mail car (30 sacks).',
   '- **Mail:** the **Combination** carries passengers and mail (~20 passengers + 16 sacks); the **Mail car** is mail only (30 sacks). **Mail units are sacks** (about 30–40 kg each).')
rp('Seed pallets are **their own size**: S 4 / M 8 / L 14 per car, so the starter route', 'Seed pallets are **their own size** (2.9 m³; counts by car are in the load tables below), so the starter route')
rp('- **Rails on 4-wheel (S) cars show half-length rails**', '- **Rails on the 4-wheel Flat 5 show half-length rails**')
rp('A car holds **slightly more chickens than cattle** (S 6 / M 12 / L 14 vs cattle 5 / 11 / 14).', 'A car holds **slightly more chickens than cattle** on the smaller cars (see "Other loads" below).')
rp('- Goods not listed above (Stagecoach, Automobile, Chickens, Copper Ingots, passengers and mail, liquids) keep the rules of the sections below until rewritten; liquids wait for the tank-car redesign.\n', '- Liquids wait for the tank-car redesign.\n- Settle the two flags under "Other loads" (Chickens in the Sumpter Valley stock cars; a Stagecoach on the Flat 5).\n')
rp('- Rewrite the per-car rows of Car Prototypes and the S / M / L tables below by car name and ton class.\n', '')
rp('The S / M / L sections further down are the 2026-12-01 state, kept for the unit rules, the goods-to-car mapping and the per-car detail that has not been rewritten yet.', 'The old S / M / L tables were removed on 2026-12-03 (they are in the Version History snapshots).')
OTHER = '''### Other loads

Worked out on 2026-12-03 from the rules already decided, so that every good has a count under the new car names.

| Good | Rule | Counts |
|---|---|---|
| Timber | Same method as Lumber (1.6 m³ lots against 1.75 m³) | Comes out equal to Lumber on every flat |
| Copper Ore, Gold Ore | 1 t loose, like Iron Ore | Same as Iron Ore |
| Fuel Coal | Like Coal | Same as Coal |
| Steel Billet in gondolas | Loose, same slots as Pig Iron | Same as Pig Iron |
| Copper Ingots (gondolas) | Stacked bars are a square load: the Pig Iron count rounded down to an even number | low 5 4; medium 5 2; East Broad Top high 7 2; low 8 6; low 10 8; medium 10 6; high 10 4; high 15 4; medium 20 12; SV gondola 20 6; high 25 8 |
| Books, Canned Meat | 0.75 t lots, like Fruit | Same as Fruit |
| Raw Copper, boxed Copper Sheets | 1 t lots, like Tools | Same as Tools |
| Chickens (coop racks, stock cars) | Slightly more than cattle on the smaller cars | Stock 10 (DSP&P) 12; Stock 25 14; Sumpter Valley stock cars 13 ⚠ (estimate: one more than their 12 cattle) |
| Stagecoach | Two on the 26 ft 9 in flat and on 27 and 30 ft flats; one on anything shorter | Flat 8 1; Flat 10, Flat 15, Flat 20 and the Sumpter Valley flats 2; Flat 5 none ⚠ (as before; the 2026-12-02 rule would allow one) |
| Automobile | At most 2 per flat | Flat 5 1; every other flat 2 |
| Water, Crude Oil, Kerosene | 1,000 L units by tank volume | Tank 5 (water) 4; Tank 10 (oil) 7; Tank M 10; Tank L 17 (to be reset by the tank-car redesign) |
| Raw Gold, Gold Ingots | 1 t units, room left for the guards | Secure express 8; Secure express L 12 |
| Passengers | 1 passenger | Coach M 28–36; Coach L 44–52; Combination about 20 |
| Mail | 1 sack | Combination 16; Mail car 30 |

'''
rp('### Still to do in the Freight cars chat', OTHER + '### Still to do in the Freight cars chat')
a = s.index('## Rolling stock tiers (decided: narrow-gauge S / M / L)')
TAIL = '''## Car rules carried over

- **Gondolas (decided):** low, medium and high wall cars. **Taller walls hold more loose bulk** (ore, coal) before it overflows, but the heavier car carries **less of dense refined metal** (Pig Iron, Steel Billet, Copper Ingots): metal slots are 90 / 70 / 40% of the rating for low / medium / high walls.
- **Car weight (decided):** a car's own (empty) weight counts toward the train's total weight along with its payload, for what an engine can pull. A slider can reduce this effect or turn it off, like other options.
- **4-wheel cars:** Flat 5 (and staked), Box 5, Gondola low 5, Gondola medium 5, the two East Broad Top cars, Tank 5 (water) and Caboose S. **Box 5 carries farm goods only:** Seeds, Grain, Hay Bales, Hops, Fruit. Not Cattle or Chickens (stock cars) or Eggs (need cooling, so they ride in reefers).
- **Staked flat:** the flat with stakes fitted, at the same cost. Cordwood rides only on staked flats.
- **Prototypes, dimensions and weights for every car:** [[Game Projects/Railroad Game/03-Content/Car Prototypes|Car Prototypes]].

## Goods, units and prices

Unit price = tier price per tonne × lot weight, except goods counted by the item and tier 0 ([[Game Projects/Railroad Game/03-Content/Cargo Values|Cargo Values]]; prices as of 2026-12-02). Units per car are in "Cars by ton class" above; a full car is worth the unit price × its count.

| Good | Car | Unit | Price per unit |
|---|---|---|---|
| Logs | Log car / flat | 1 log (2 t) | $10 |
| Cordwood | Staked flat | 1 t | $10 |
| Lumber | Flat | 1 t | $30 |
| Timber | Flat | 1 t | $30 |
| Paper | Box | 0.75 t roll | $38 |
| Books | Box | 0.75 t pallet of crates | $85 |
| Iron Ore | Gondola, drop-bottom | 1 t | $30 |
| Copper Ore | Gondola, drop-bottom | 1 t | $39 |
| Gold Ore | Gondola, drop-bottom | 1 t | $820 |
| Coal | Gondola, drop-bottom | 1 t | $30 |
| Fuel Coal | Gondola, drop-bottom | 1 t | $10 (coaling stations and steam depots only) |
| Pig Iron | Gondola | 1 t, loose | $51 |
| Copper Ingots | Gondola | 1 t, stacked bars | $192 |
| Raw Copper | Box | 1 t barrels | $147 |
| Copper Sheets | Box | 1 t lot of smaller sheets (crane, through the door) | $250 |
| Copper Sheets | Flat | 2.25 t chain-wrapped bundle of heavy plate (crane) | $562.50 |
| Steel Billet | Flat (stacked, square) or gondola (loose) | 1 t | $66 |
| Steel Beams | Flat | 2 t bundle | $132 |
| Rails | Flat | 1.5 t bundle (~10 narrow-gauge rails, 30 ft) | $131 |
| Iron Pipes | Flat | 1 t bundle | $51 |
| Minecarts | Flat | 1 cart | $87 |
| Tools | Box | 1 t crate lot | $113 |
| Water | Tank | 1,000 L (1 t) | $10 |
| Crude Oil | Tank | 1,000 L (~0.85 t) | $33 |
| Kerosene | Tank | 1,000 L (~0.80 t) | $118 |
| Stagecoach | Flat | 1 coach | $1,200 |
| Automobile | Flat | 1 car | $2,800 |
| Seeds | Box | 1 pallet (own size) | $10 |
| Grain | Box | 1 t, loose (poured) | $39 |
| Hay Bales | Box | 0.65 t lot (~24 small bales) | $25 |
| Hops | Box | 0.8 t lot (~9 hop bales) | $41 |
| Fruit | Box | 0.75 t crates | $50 |
| Eggs | Reefer | 1 t cases (3.0 m³) | $87 |
| Canned Meat | Box | 0.75 t cases | $110 |
| Cattle | Stock | 1 head | $87 |
| Chickens | Stock | 1 coop rack | $66 |
| Milk | Reefer | 1 t skid of cans (~20, two high) | $113 |
| Beer | Reefer | 1 t barrels | $113 |
| Cheese | Reefer | 0.75 t crate (boxed wheels) | $110 |
| Raw Gold | Secure express | 1 t (room left for armed guards) | $3,900 |
| Gold Ingots | Secure express | 1 t (room left for armed guards) | $8,200 |
| Passengers | Coach, Combination | 1 passenger | $10 |
| Mail | Combination, Mail car | 1 sack (~30–40 kg) | $10 |

Changed by the price moves of 2026-12-02: Books $110 → $85; Fruit $38 → $50; Hops $53 → $41; Rails $170 → $131; Cattle $113 → $87; Milk $87 → $113; Cheese $65 → $110.

## Car types and what they carry
Each product is confined to a few car types (decided). Period notes are research.

| Car | Period notes | Carries |
|---|---|---|
| **Flat** | Throughout | Lumber, Timber, Steel Billet, Steel Beams, Rails, Iron Pipes, Copper Sheets (crane), Minecarts, Stagecoaches, Automobiles |
| **Staked flat** (the flat with stakes) | Throughout | Cordwood |
| **Log car / flat** | Logging railroads from the 1870s | Logs |
| **Gondola** (low / medium / high wall) | Throughout | Iron, Copper and Gold Ore; Coal and Fuel Coal; Pig Iron; Steel Billet; Copper Ingots |
| **Drop-bottom gondola** | Narrow-gauge lines used these in the hopper's role | Iron, Copper and Gold Ore; Coal and Fuel Coal |
| **Box** | Throughout | Paper, Books, Raw Copper, Copper Sheets (1 t lots), Tools, Seeds, Grain (loose), Hay Bales, Hops, Fruit, Canned Meat |
| **Stock** (generic) | Cattle by rail from 1867; live poultry cars patented 1884 | Cattle, Chickens |
| **Reefer** | Brewery reefers 1876; meat reefers 1878 | Milk, Cheese, Beer, Eggs |
| **Tank** | Wooden tubs on flatcars 1865; horizontal iron tanks ~1868–69 | Water, Crude Oil, Kerosene (after the redesign: a water tank, and an oil tank for Crude Oil and Kerosene) |
| **Secure express** | Gold usually rode in baggage or express cars | Raw Gold, Gold Ingots |
| **Coach** | 1871 Jackson & Sharp built the first U.S. narrow-gauge car (D&RG) | Passengers |
| **Combination** | Common on mixed and branch trains | Passengers + Mail |
| **Mail car** | Railway Post Office cars from 1864 | Mail |
| **Caboose** | From the 1840s | Crew car, no cargo |
'''
s = s[:a] + TAIL
if '--dry' not in sys.argv: open(P, 'w', encoding='utf-8').write(s)
print('ok', len(s))
