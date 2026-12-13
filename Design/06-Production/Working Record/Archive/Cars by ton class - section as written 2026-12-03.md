---
type: archive
status: superseded
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/archive]
created: 2026-12-03
---

## Cars by ton class (decided 2026-12-02; written 2026-12-03)

**This section is the authority for car classes, unlock levels, weights, load counts and prices.** The S / M / L sections further down are the 2026-12-01 state, kept for the unit rules, the goods-to-car mapping and the per-car detail that has not been rewritten yet. Source log: `06-Production/Working Record/Pending Decisions Log.md` and `Load Counts Draft.md`; register and roster transcriptions are in `Working Record/Sources/`.

### Rules (decided)
- **Car sizes S / M / L are retired.** Every car is a named car of a type at a **payload ton class: 5 / 8 / 10 / 15 / 20 / 25 / 35** (short tons, the real rating). A 12-ton car shows 12 and counts as 10; 14 counts as 15; 7 and 7.5 sit in the 8 class; 32 counts as 35. The word "variant" is dropped: several cars may share a type and class. Engines keep S / M / L / XL.
- **No car is longer than 30 ft.** Narrow gauge only. Where two candidate cars exist, the one with sourced values is used.
- **Year rule:** the year on a car is the year of the source its values come from. Sumpter Valley (SV) cars come from the 1917 Official Railway Equipment Register and carry inferred year ranges (estimates): 22–24 ft 1890–95; 26–27½ ft 1896–1900; 26 ft 9 in 1901–05; 29½–30 ft 1906–10.
- **Unlocks:** [[Game Projects/Railroad Game/03-Content/Unlocks by Level|Unlocks by Level]] (a car never unlocks before its year).
- **Weights, two steps:** (1) a record where one exists: a sourced as-built weight, or the 1923 roster weight for cars built 1900 or later; (2) otherwise **weight = type factor × (1,630 lb + 570 lb per ton of rating + 100 lb per ft of length)**, with type factors gondola and drop-bottom 1.00, flat 0.87, box and stock 1.17, reefer 1.44. **Gondola walls:** 70 lb per inch of side relative to 30 in sides, no gain above 40 in. The formula never changes a recorded weight; formula weights are estimates.
- **Load counts:** weight limit = the real rating (short tons × 0.9072); volume = the real cubic feet (register or prototype); flats = deck area × 1.2 m load height; stock = floor area ÷ 1.36 m² per head. Loading stops at the first limit; square lots take the largest even count. Ore fills at 0.91 t/m³ and coal at 0.69 t/m³. Gondola metal slots (Pig Iron, Steel Billet) are 90 / 70 / 40% of the rating for low / medium / high walls. Logs = rating ÷ 2 t, capped at 7. How units themselves are calculated is unchanged.
- **Prices:** rating in tonnes × the type's old price per tonne; see [[Game Projects/Railroad Game/03-Content/Purchase Prices|Purchase Prices]].
- **At most 2 Automobiles per flat**, whatever the deck length. **Stagecoaches:** two on the 26 ft 9 in flat and on 30 ft flats, one on anything shorter.
- **Accepted outliers:** Reefer 20 carries about 20% more than the old L reefer; Box 20 carries less of the bulky goods; Flat 20 carries fewer Billets and Beams; the small gondolas carry one more ore. The two East Broad Top cars at level 1 carry about three times the old level 1 ore load (accepted: ore and coal are not starter routes).
- **Identical Sumpter Valley cars are kept for variety** for now (SV 27 ft 15 t and SV 30 ft 15 t load like Flat 15; SV 30 ft 20 t like Flat 20; SV box 10 like Box 10; the three SV stock cars alike).

### Car list

Weights: **S** = sourced as built, **R** = 1923 roster record, **F** = formula (estimate), **E** = other estimate. Where no weight is given, the car's length is only in [[Game Projects/Railroad Game/03-Content/Car Prototypes|Car Prototypes]] and its formula weight has still to be worked out.

| Car | Level | Year | Empty weight (lb) | Notes |
|---|---|---|---|---|
| Flat 5 (and staked) | 1 | 1871 | 4,000 S | D&RG 1–90 |
| Flat 8 | 2 | 1873 | F, to work out | D&RG 1576–1665 |
| Flat 10 | 3 | 1878 | 8,700 F | D&RG 26 ft 9 in flat (199 sq ft); year is a placeholder |
| Flat 15 | 5 | 1881 | 11,200 F | same 26 ft 9 in body rated 30,000 lb (6400–6495); year is a placeholder |
| Flat 20 | 8 | 1887 | 13,950 F | D&RG 6000–6099, 30 ft |
| SV lumber 27 ft 12 t / 15 t | 12 / 13 | 1896–1900 | 9,700 / 11,200 F | |
| SV wood flat 30 ft (14 t); SV lumber 30 ft 14 t | 19 | 1906–10 | 10,950 F | |
| SV lumber 30 ft 15 t / 20 t | 21 / 23 | 1906–10 | 11,450 / 13,950 F | placed later than their range |
| Box 5 | 1 | – | E | labelled estimate (the prototype is an out-of-period plantation car) |
| Box 8 | 3 | 1872–74 | F, to work out | D&RG class 2 |
| Box 10 | 3 | 1878–83 | F, to work out | D&RG |
| Box 10 (St. Charles) | 4 | 1878–83 | F, to work out | |
| SV box 10 (23 ft 8 in) / SV box 10 (12 t, 23 ft 9 in) | 9 | 1890–95 | 11,350 / 12,700 F | |
| SV box 15 (23 ft 7 in, 14 t) | 10 | 1890–95 | 14,000 F | |
| Box 20 | 11 | 1895–1902 | 17,500 S | No. 4332 (1899) |
| SV box 15 (26 ft 7 in) | 12 | 1896–1900 | 15,000 F | |
| Box 25 (AC&F) | 17 | 1904 | 21,800 S | 3000 series, 1,267 cu ft |
| SV box 15 (29 ft 7 in) | 20 | 1906–10 | 15,350 F | volume is an estimate |
| Reefer 10 | 6 | 1881 | 14,000 F | D&RG 24 ft; about 760 cu ft (estimate) |
| SV reefer 15 | 9 | 1890–95 | 17,950 F | 22 ft 10 in, 886 cu ft |
| Reefer 20 | 18 | 1908 | 24,400 R | D&RGW 28 ft 10 in, 1,031 cu ft |
| Stock 10 (DSP&P) | 5 | 1881 | 11,600 F | 26 ft; the two 12-ton cars are the same body |
| SV stock 10 / SV stock 10 (12 t) | 11 | 1896–1900 | 11,650 / 13,000 F | 26 ft 5 in / 26 ft 4 in |
| SV stock 15 (14 t) | 12 | 1896–1900 | 14,300 F | 26 ft 4 in |
| Stock 25 | 18 | 1904 | 21,700 R | |
| Gondola low 5 / medium 5 | 1 / 2 | 1871 | 5,050 / 5,450 F | |
| East Broad Top high gondola 7 | 1 | 1873–74 | 7,700 F | 40 in sides assumed |
| Gondola low 8 | 2 | 1872 | 7,550 F | D&RG 1501–1575; side height unconfirmed |
| Gondola low 10 | 2 | 1880 | 8,550 F | D&RG 300–500, 22 ft; 16 in sides, width and volume (about 185 cu ft) are estimates |
| Gondola medium 10 / high 10 | 3 / 4 | 1878 / 1880 | 9,650 / 10,650 F | |
| Gondola high 15 | 6 | 1881–85 | 13,300 F | D&RG 8168–8760: 3 ft sides, 550 cu ft; was called "low 15" |
| Gondola medium 20 | 8 | 1887 | 16,050 F | |
| SV gondola 20 | 13 | 1896–1900 | 16,200 F | 27 ft 6 in |
| Gondola high 25 | 16 | 1902 | 20,700 R | |
| Gondola high 32 ⚠ | 26 | 1923 | – | capacity decided as the historical 25 short tons, 875 cu ft; name and class to settle |
| East Broad Top drop-bottom 7.5 | 1 | 1874 | 7,300 F | |
| Drop-bottom 20 (DSP&P) | 6 | 1884 | ~14,500 E | no later record |
| Drop-bottom 25 | 17 | 1902 | 20,700 R | |
| Drop-bottom 25 with racks | 22 | 1904 | 24,000 S | National; placed later than its year |
| SV log 10 (22 ft, 12 t) | 9 | 1890–95 | 9,300 F | |
| SV log 15 (22 ft, 14 t) / (22 ft, 15 t) | 10 | 1890–95 | 10,300 / 10,750 F | |
| SV log 10 (26 ft, 12 t) | 11 | 1896–1900 | 9,650 F | |
| SV log 15 (26 ft, 14 t) / (26 ft, 15 t) | 12 / 13 | 1896–1900 | 10,600 / 11,100 F | |
| Carter log 8 | 14 | 1899 | 7,450 F | 24 ft flat with bunks; capacity is an estimate |
| SV log 10 (26 ft 9 in, 12 t) / SV log 15 (26 ft 9 in, 14 t) | 16 | 1901–05 | 9,700 / 10,700 F | |
| Log 35 (East Broad Top) | 28 | 1923–25 | 20,500 S | East Broad Top flat |
| Tank 5 (water) | 1 | – | E | labelled estimate; tank cars are being redesigned |
| Tank 10 (oil) | 4 | 1880–83 | E | estimate |
| Tank M / Tank L | 24 / 29 | – | – | placeholders until the tank-car redesign (water tanks and oil tanks on our own flats; liquids stay counted by volume) |
| Combination | 2 | – | unchanged | Passengers and Mail |
| Coach L (*Geneva*) / Coach M (*Señorita*) | 4 / 5 | – | ~26,000 / ~23,000 E | as-built estimates |
| Mail | 5 | 1882 | ~23,500 E | |
| Secure express / Secure express L | 7 / 30 | – | ~25,000 / ~26,500 E | |
| Caboose S (4-wheel) | 6 | 1871–85 | ~9,500 E | |
| Caboose M (short 8-wheel) / Caboose L (long) | 15 | 1900 | ~10,500 / ~16,000 | derived from the 1923 roster average of 11,800 lb for 26 cabooses, split by body length |

**Removed:** the five Sumpter Valley cars longer than 30 ft (lumber flats 34 ft 12 t, 35 ft 14 t, 35 ft 15 t, 36 ft 20 t; box 20 of 35 ft 8 in). **Not used:** disconnect log trucks; the D&RG 34 ft 25-ton flat. **Deferred:** the horse car, the 25-ton reefer (C&S 1120–1125), the three small passenger-line cars.

### Load counts (units per car)

**Box cars**

| Car | Paper | Tools | Grain | Seeds | Hay | Hops | Fruit |
|---|---|---|---|---|---|---|---|
| Box 5 | – | – | 5 | 4 | 4 | 4 | 6 |
| Box 8 | 9 | 6 | 7 | 8 | 6 | 6 | 8 |
| Box 10; SV box 10 | 12 | 8 | 9 | 8 | 8 | 8 | 12 |
| Box 10 (St. Charles) | 12 | 8 | 9 | 8 | 6 | 6 | 12 |
| SV box 10 (12 t) | 14 | 10 | 11 | 8 | 8 | 8 | 14 |
| SV box 15 (14 t) | 16 | 12 | 13 | 8 | 8 | 8 | 16 |
| SV box 15 (26 ft 7 in) | 18 | 12 | 14 | 10 | 8 | 8 | 18 |
| SV box 15 (29 ft 7 in) | 18 | 12 | 14 | 14 | 12 | 12 | 18 |
| Box 20 | 24 | 18 | 18 | 10 | 10 | 10 | 24 |
| Box 25 | 30 | 22 | 23 | 12 | 10 | 10 | 30 |

Books and Canned Meat load like Fruit; Raw Copper and boxed Copper Sheets like Tools (an odd count of Raw Copper is allowed).

**Reefers**

| Car | Eggs | Milk | Beer | Cheese |
|---|---|---|---|---|
| Reefer 10 | 6 | 8 | 9 | 12 |
| SV reefer 15 | 8 | 10 | 13 | 18 |
| Reefer 20 | 10 | 12 | 18 | 24 |

**Flats**

| Car | Lumber | Cordwood | Steel Billet | Steel Beams | Rails | Iron Pipes | Minecarts | Copper Sheets | Logs |
|---|---|---|---|---|---|---|---|---|---|
| Flat 5 | 4 | 4 | 4 | 2 | 2 | 4 | 4 | 2 | 3 |
| Flat 8 | 6 | 6 | 6 | 2 | 4 | 6 | 6 | 2 | 4 |
| Flat 10 | 8 | 8 | 8 | 4 | 6 | 8 | 8 | 4 | 5 |
| SV lumber 27 ft 12 t | 10 | 10 | 10 | 4 | 6 | 10 | 8 | 4 | 5 |
| SV wood flat and SV lumber 30 ft 14 t | 12 | 10 | 12 | 6 | 8 | 12 | 10 | 4 | 6 |
| Flat 15; SV lumber 27 ft 15 t; SV lumber 30 ft 15 t | 12 | 10 | 12 | 6 | 8 | 12 | 12 | 6 | 7 |
| Flat 20; SV lumber 30 ft 20 t | 14 | 12 | 18 | 8 | 12 | 14 | 14 | 8 | 7 |

**Gondolas and drop-bottoms**

| Car | Iron Ore | Coal | Pig Iron |
|---|---|---|---|
| Gondola low 5 | 3 | 3 | 4 |
| Gondola medium 5 | 4 | 3 | 3 |
| East Broad Top high gondola 7 | 6 | 5 | 3 |
| Gondola low 8 | 5 | 4 | 7 |
| Gondola low 10 | 4 | 4 | 8 |
| Gondola medium 10 | 9 | 7 | 6 |
| Gondola high 10 | 9 | 9 | 4 |
| Gondola high 15 | 13 | 11 | 5 |
| Gondola medium 20 | 12 | 9 | 13 |
| SV gondola 20 | 15 | 12 | 7 |
| Gondola high 25 | 18 | 14 | 9 |
| Gondola high (1923, 875 cu ft) ⚠ | 22 | 17 | 9 |
| East Broad Top drop-bottom 7.5 | 6 | 5 | – |
| Drop-bottom 20 (DSP&P) | 13 | 11 | – |
| Drop-bottom 25 | 18 | 14 | – |
| Drop-bottom 25 with racks | 22 | 17 | – |

Fuel Coal loads like Coal.

**Stock and log cars**

| Car | Cattle | | Car | Logs |
|---|---|---|---|---|
| Stock 10 (DSP&P) | 11 | | Carter log 8 | 4 |
| SV stock cars (10, 12 and 14 t; same floor) | 12 | | SV log cars rated 12 t | 5 |
| Stock 25 | 14 | | SV log cars rated 14 t | 6 |
| | | | SV log cars rated 15 t | 7 |
| | | | Log 35 (East Broad Top) | 7 |

### Still to do in the Freight cars chat
- Rewrite the per-car rows of Car Prototypes and the S / M / L tables below by car name and ton class; work out the formula weights marked "to work out".
- Settle the level 26 high gondola (25 tons or 32).
- Goods not listed above (Stagecoach, Automobile, Chickens, Copper Ingots, passengers and mail, liquids) keep the rules of the sections below until rewritten; liquids wait for the tank-car redesign.
- Estimates for the D&RG 10-ton low gondola; whether the identical Sumpter Valley cars stay; what cabooses are for beyond looks.

