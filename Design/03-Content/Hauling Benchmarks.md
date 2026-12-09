---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Hauling Benchmarks

Part of [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Hauling and speed benchmarks (shop; decided 2026-11-29; recalculated 2026-12-03)
Tonnes behind the engine that it can keep moving at a constant **5 mph** (all engines) on each grade. **Start (flat)** is a hidden value: kept for physics, not shown in the shop. The table covers the 59-engine as-built roster; rows are in unlock order.

**How the figures are worked out (recalculated 2026-12-03):**
- **Geared engines rated at 75% of boiler pressure (decided 2026-12-05; recalculated the same day, Scripts/geared75.py):** Lima's rule, which accounts for gear losses; rod engines stay at 85%. Shays fell 13–14% (cylinder-limited), Climax B 5–11%, the Climax C three-truck 9%, the Climax A 22-ton 14%; the Heislers, Climax A 15-ton and Dunkirk / Gilbert 15-ton are limited by adhesion and did not change.
- **Pull** is the least of the rated tractive effort × Cole's speed factor at 5 mph, 25% of weight on drivers (dry, unsanded rail) and the boiler limit (375 × horsepower ÷ mph). The boiler limit uses the **full Cole output** (decided 2026-12-03); the 2026-11-29 table had used half of it, which held back 19 engines, nearly all geared. On full output no engine is boiler-limited at 5 mph.
- **Drawbar pull** = pull − 25 lb per short ton of weight on drivers (machine friction) − Davis rolling resistance of the engine's undriven wheels and its fully loaded tender − 20 lb per short ton per 1% of grade on engine and loaded tender.
- **Tonnage** = drawbar pull ÷ (20 × grade % + 8.89 lb per short ton). The 8.89 is the standard rolling resistance (Davis, plain bearings, 5 mph). **Capacity is measured in tonnes; no average car is assumed** (decided 2026-12-03).
- **Start figure** = (lesser of tractive effort and 25% of weight on drivers − 20 lb per short ton on engine and loaded tender) ÷ 20 lb per short ton.
- **Loading yardstick (decided 2026-12-02):** an engine's yardstick train is **70% of its 2% figure**, and its goods are 62% of that. Crane tiers are placed against the strongest engine available at each level.
- **Air drag (decided 2026-12-03)** is left out of the benchmarks: at 5 mph it adds only a few pounds (about 6 lb for a leading engine, under 1 lb per car), so the figures stand.
- **Gearing options (decided 2026-12-05):** the Shay A rows are on the standard gear and the Climax A and Gilbert Class A rows on low gear (7.5:1, Climax's 1926 archive specs). Shay A special gear and Climax A / Gilbert Class A high gear benchmarks and speeds are in Engine Data, "Gearing options" (shown in the store alongside these).
- **Speeds (decided 2026-12-03):** practical top speed = the speed at **1,100 ft/min** piston speed; integrity speed = **1,600 ft/min**, a reference point on the overspeed-wear curve. This is the rod-engine rule. **Geared engines (decided 2026-12-03, evening):** practical = the builder's speed limit, from Lima's per-class Shay figures as an engine-shaft speed (about 280–380 rpm; other geared builders by size, S 283 / M 340 / L 371 rpm; Climax A on its published 6 mph), integrity = practical × 1.45 (placeholder); see Mechanics. These are mechanical limits, the same light or loaded; with a train on a grade an engine runs out of power well before it reaches them. Running above the practical speed multiplies drivetrain wear, more steeply the faster it goes and without limit (see Mechanics, Durability Units).
- **Heisler gearing (decided 2026-12-05):** set by grip, the ratio at which the geared rating equals 25% of the weight: 36-ton 2.03, 42-ton 2.00, 50-ton 1.91 (replaces the 2.1:1 estimate). Pull is now balanced between cylinders and adhesion (benchmarks change by 0–1 t). Speeds from the geared shaft-speed rule: 16 / 24, 17 / 24 and 21 / 30 mph. The 1899–1908 trade articles' 8–12 mph are working speeds with a train, not top speeds (Engine Data).
- Tender weights are the as-built empty weight plus full water and fuel; a cord of wood is taken as **1.36 t**, as in Mechanics (aligned 2026-12-06; was 1.2 t here, a change of under 1 t on any benchmark). The Mountaineer is figured without its auxiliary tender. Tender coal loads for the C-16, C-19, C-18, T-12 and K-27 are estimates.

| Engine | Size | Type | 1% | 2% | 4% | 6% | Start (flat, hidden) | Practical speed | Integrity speed |
|---|---|---|---|---|---|---|---|---|---|
| Porter 0-4-0ST, 6-ton (1874 line) | S | Rod | 70 | 39 | 19 | 11 | 108 | 39 mph | 57 mph |
| Bell's Gap No. 1 (Baldwin 0-6-0) | S | Rod | 147 | 77 | 32 | 15 | 236 | 44 mph | 64 mph |
| *Eureka* (E&P No. 4, Baldwin 4-4-0) | S | Rod | 138 | 69 | 24 | 7 | 223 | 52 mph | 75 mph |
| NPC *Bully Boy* (Mason Bogie 0-6-6T) | S | Rod | 231 | 128 | 61 | 36 | 360 | 45 mph | 66 mph |
| Mason Bogie 2-6-6T, DSP&P No. 4 *San Juan* | S | Rod | 221 | 122 | 58 | 34 | 346 | 42 mph | 61 mph |
| Baldwin 8-20 D *Glenbrook* 2-6-0 | S | Rod | 182 | 92 | 34 | 12 | 294 | 50 mph | 73 mph |
| D&RG *Mountaineer* (No. 13, Vulcan double Fairlie) | S | Rod | 301 | 166 | 79 | 46 | 470 | 43 mph | 62 mph |
| DSP&P No. 51 (Baldwin 2-8-0, C&S 191, B-4a) | S | Rod | 320 | 170 | 73 | 36 | 498 | 40 mph | 59 mph |
| C&C *Candelaria* class 4-4-0 | S | Rod | 204 | 104 | 39 | 15 | 323 | 46 mph | 67 mph |
| ET&WNC *Watauga* 2-6-0 | S | Rod | 273 | 145 | 62 | 31 | 426 | 41 mph | 60 mph |
| D&RG C-19 2-8-0 | M | Rod | 406 | 219 | 97 | 51 | 629 | 36 mph | 53 mph |
| Brooks 2-6-0, Utah & Northern | S | Rod | 256 | 136 | 59 | 29 | 400 | 45 mph | 65 mph |
| D&RG C-16 2-8-0 | S | Rod | 350 | 188 | 82 | 42 | 543 | 36 mph | 53 mph |
| ET&WNC *Unaka* 2-8-0 | S | Rod | 295 | 158 | 68 | 35 | 459 | 40 mph | 59 mph |
| Dunkirk, 7-ton | S | Geared | 95 | 53 | 26 | 16 | 152 | 6.2 mph | 9.0 mph |
| D&RG T-12 4-6-0 (Class 47) | S | Rod | 262 | 137 | 56 | 25 | 410 | 44 mph | 64 mph |
| Shay A, 10-ton | S | Geared | 85 | 47 | 22 | 12 | 148 | 5.4 mph | 7.9 mph |
| Shay A, 18-ton | S | Geared | 197 | 109 | 51 | 30 | 359 | 7.2 mph | 10 mph |
| C&C *Belleville* class 4-4-0 | S | Rod | 204 | 104 | 39 | 15 | 323 | 46 mph | 67 mph |
| DSP&P Cooke 2-6-0 | S | Rod | 282 | 147 | 59 | 25 | 444 | 44 mph | 63 mph |
| Mason Bogie 2-4-4T, BRB&L No. 5 | S | Rod | 174 | 94 | 41 | 21 | 275 | 60 mph | 87 mph |
| *General Vallejo* 4-4-0 | S | Rod | 145 | 73 | 26 | 9 | 234 | 52 mph | 75 mph |
| Baldwin 10-26-E, Sumpter Valley | M | Rod | 407 | 220 | 98 | 52 | 630 | 36 mph | 53 mph |
| Gilbert Class A, 12-ton | S | Geared | 171 | 97 | 48 | 30 | 261 | 6.0 mph | 8.7 mph |
| Gilbert Class A, 15-ton | S | Geared | 214 | 121 | 60 | 37 | 327 | 6.0 mph | 8.7 mph |
| Maine 2-ft Forney 0-4-4T (SR No. 5 / WW&F No. 9) | S | Rod | 151 | 82 | 37 | 20 | 234 | 46 mph | 67 mph |
| D&RG C-18 2-8-0 | M | Rod | 431 | 230 | 100 | 51 | 667 | 36 mph | 53 mph |
| Climax C, 50-ton three-truck (White Pass & Yukon No. 8) | L | Geared | 653 | 367 | 182 | 111 | 1,035 | 15 mph | 22 mph |
| Brooks B-4F 2-8-0 (RGS 74) | M | Rod | 574 | 309 | 137 | 72 | 887 | 36 mph | 53 mph |
| RGS 20 4-6-0 (T-19) | M | Rod | 463 | 248 | 108 | 54 | 719 | 41 mph | 60 mph |
| D&RG K-27 2-8-2 (as built 1903, Vauclain compound) | L | Rod | 675 | 361 | 157 | 80 | 1,042 | 36 mph | 52 mph |
| White Pass No. 69 2-8-0 | L | Rod | 850 | 462 | 209 | 114 | 1,307 | 37 mph | 55 mph |
| Heisler 2-truck, 36-ton | M | Geared | 514 | 290 | 145 | 90 | 783 | 16 mph | 24 mph |
| Heisler 2-truck, 42-ton | M | Geared | 599 | 338 | 169 | 105 | 913 | 17 mph | 24 mph |
| Heisler 2-truck, 50-ton | L | Geared | 715 | 404 | 202 | 125 | 1,089 | 21 mph | 30 mph |
| H.K. Porter 0-4-2T (1908 line) | S | Rod | 90 | 49 | 23 | 13 | 141 | 39 mph | 57 mph |
| EBT Mikado No. 12 | L | Rod | 593 | 318 | 139 | 71 | 918 | 39 mph | 57 mph |
| Shay A, 13-ton | S | Geared | 145 | 81 | 39 | 23 | 262 | 6.0 mph | 8.7 mph |
| Shay B, 36-ton | M | Geared | 394 | 219 | 104 | 61 | 614 | 14 mph | 20 mph |
| Shay B, 42-ton | M | Geared | 469 | 261 | 126 | 74 | 726 | 15 mph | 22 mph |
| Bridgton & Saco River No. 7 | M | Rod | 259 | 141 | 64 | 35 | 401 | 43 mph | 62 mph |
| Sumpter Valley No. 18 (Baldwin 2-8-2) | L | Rod | 619 | 328 | 139 | 68 | 959 | 37 mph | 55 mph |
| Tweetsie No. 12 (Baldwin 4-6-0) | M | Rod | 511 | 271 | 115 | 56 | 794 | 40 mph | 58 mph |
| Sumpter Valley No. 19 (Alco 2-8-2) | L | Rod | 630 | 333 | 140 | 66 | 979 | 43 mph | 63 mph |
| Shay B, 50-ton | L | Geared | 634 | 355 | 174 | 105 | 976 | 16 mph | 23 mph |
| D&RGW K-28 2-8-2 | L | Rod | 738 | 392 | 167 | 81 | 1,141 | 39 mph | 57 mph |
| Climax A, 18-ton | S | Geared | 257 | 145 | 72 | 45 | 392 | 6.0 mph | 8.7 mph |
| Climax A, 22-ton | S | Geared | 271 | 152 | 74 | 45 | 479 | 6.0 mph | 8.7 mph |
| Climax B, 35-ton | M | Geared | 476 | 268 | 133 | 82 | 736 | 13 mph | 19 mph |
| Climax B, 40-ton | M | Geared | 543 | 306 | 152 | 94 | 839 | 13 mph | 19 mph |
| Climax B, 45-ton | M | Geared | 573 | 322 | 159 | 97 | 894 | 15 mph | 22 mph |
| D&RGW K-36 2-8-2 | XL | Rod | 974 | 522 | 228 | 117 | 1,500 | 36 mph | 52 mph |
| Lima Shay 70-3 (West Side Lumber Nos. 8–10) | XL | Geared | 830 | 461 | 221 | 130 | 1,305 | 18 mph | 26 mph |
| Uintah Nos. 50/51 2-6-6-2T | XL | Rod | 1,165 | 643 | 303 | 175 | 1,797 | 37 mph | 55 mph |
| D&RGW K-37 2-8-2 | XL | Rod | 1,002 | 536 | 233 | 119 | 1,544 | 36 mph | 52 mph |
