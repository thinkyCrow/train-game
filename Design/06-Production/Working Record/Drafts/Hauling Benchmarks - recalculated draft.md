---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/data]
created: 2026-12-03
---

> **Superseded 2026-12-03** by `03-Content/Hauling Benchmarks.md`, which now holds the table with the Heislers at 2.1:1 and calculated speeds for every engine. The Heisler rows and the geared speeds below are out of date.

# Hauling and Speed Benchmarks – recalculated draft (2026-12-03)

**Draft for the fold-in.** Recalculated for all 59 engines from the as-built figures in the Pending Decisions Log. It replaces the table in `03-Content/Hauling Benchmarks.md` at the fold-in. Scripts: `Scripts/bench.py`, `Scripts/b2.py`, `Scripts/new.py`, `Scripts/make_draft.py`.

## Method

- **Moving figure:** tonnes behind the engine kept moving at 5 mph on the grade (all engines, rod and geared).
- Pull = the least of: rated tractive effort × Cole's speed factor at 5 mph; 25% of weight on drivers (dry, unsanded rail); the boiler limit, 375 × horsepower ÷ mph.
- **Boiler basis (decided 2026-12-03): the full Cole output**, as Mechanics states for performance. The 2026-11-29 table had used half of it (50% for coal and dual-fuel engines, about 42% for wood-only), which held back 19 engines, nearly all geared. On full output no engine is boiler-limited at 5 mph.
- Drawbar pull = pull − 25 lb per short ton of weight on drivers (machine friction) − Davis rolling resistance of undriven engine wheels and the fully loaded tender − 20 lb per short ton per 1% of grade on engine and loaded tender.
- Tonnage = drawbar pull ÷ (20 × grade % + 8.89 lb per short ton). The 8.89 is the standard rolling resistance (Davis, plain bearings, 5 mph, a loaded four-axle car of about 14 t). **Capacity is stated in tonnes; no car count is involved.**
- **Start figure (flat, hidden):** (lesser of tractive effort and 25% of weight on drivers − 20 lb per short ton on engine and tender) ÷ 20 lb per short ton.
- **Loading yardstick:** yardstick train = 70% of the 2% figure; goods = 62% of that.
- **Speeds, rod engines:** practical = 1,100 ft/min piston speed, integrity = 1,600 ft/min. Geared engines: practical = the published cap, integrity = cap × 1.45. **Climax A (low gear 7.5:1, decided 2026-12-03):** 10 mph practical and 14 mph integrity from the piston-speed rule, which matches the sourced 8–12 mph working and 14 mph top. **Heislers:** sourced top speed about 15 mph (was 22).
- The method reproduces the 2026-11-29 table to within 1–3 t on the 36 old rows tested (on that table's half-output basis).

| Level | Engine | Type | 1% | 2% | 4% | 6% | Start (hidden) | Limited by | Yardstick train | 2% in the old table | Practical / integrity mph |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Porter starter (1874) | Rod | 70 | 39 | 19 | 11 | 108 | cylinders | 27 t | 45 | 39 / 57 |
| 1 | Bell's Gap No. 1 | Rod | 147 | 77 | 32 | 15 | 236 | cylinders | 54 t | 77 | 44 / 64 |
| 1 | Eureka | Rod | 138 | 69 | 24 | 7 | 223 | cylinders | 48 t | 91 | 52 / 75 |
| 1 | Bully Boy | Rod | 231 | 128 | 61 | 36 | 360 | cylinders | 90 t | 127 | 45 / 66 |
| 1 | San Juan | Rod | 221 | 122 | 58 | 34 | 346 | cylinders | 85 t | 134 | 42 / 61 |
| 1 | Glenbrook | Rod | 182 | 93 | 35 | 13 | 294 | cylinders | 65 t | 96 | 50 / 73 |
| 1 | Mountaineer | Rod | 301 | 166 | 79 | 46 | 470 | cylinders | 116 t | 166 | 43 / 62 |
| 2 | DSP&P No. 51 | Rod | 320 | 170 | 73 | 36 | 498 | adhesion | 119 t | 195 | 40 / 59 |
| 2 | Candelaria | Rod | 205 | 105 | 40 | 15 | 323 | adhesion | 74 t | 83 | 46 / 67 |
| 2 | Watauga | Rod | 273 | 145 | 62 | 31 | 426 | cylinders | 102 t | 144 | 41 / 60 |
| 3 | C-19 | Rod | 406 | 218 | 97 | 51 | 628 | adhesion | 153 t | 229 | 36 / 53 |
| 3 | Brooks U&N | Rod | 256 | 136 | 59 | 29 | 400 | adhesion | 95 t | 135 | 45 / 65 |
| 4 | C-16 | Rod | 350 | 188 | 82 | 42 | 543 | adhesion | 132 t | 182 | 36 / 53 |
| 4 | Unaka | Rod | 295 | 158 | 69 | 35 | 459 | adhesion | 111 t | 172 | 40 / 59 |
| 4 | Dunkirk 15-ton | Geared | 214 | 121 | 60 | 37 | 327 | adhesion | 85 t | 110 | 12 / 17 |
| 4 | Dunkirk 20-ton | Geared | 286 | 161 | 81 | 50 | 435 | adhesion | 113 t | 141 | 12 / 17 |
| 4 | Dunkirk 25-ton | Geared | 357 | 202 | 101 | 62 | 544 | adhesion | 141 t | 169 | 12 / 17 |
| 5 | T-12 | Rod | 262 | 137 | 56 | 25 | 410 | adhesion | 96 t | 151 | 44 / 64 |
| 5 | Shay A 10-ton | Geared | 98 | 54 | 26 | 15 | 169 | cylinders | 38 t | 48 | 14 / 20 |
| 5 | Shay A 18-ton | Geared | 227 | 127 | 61 | 36 | 410 | cylinders | 89 t | 148 | 14 / 20 |
| 5 | Belleville | Rod | 205 | 105 | 40 | 15 | 323 | adhesion | 74 t | 83 | 46 / 67 |
| 6 | Cooke 2-6-0 | Rod | 282 | 147 | 59 | 25 | 444 | cylinders | 103 t | 160 | 44 / 63 |
| 7 | BRB&L No. 5 | Rod | 174 | 94 | 41 | 21 | 275 | cylinders | 66 t | 93 | 60 / 87 |
| 8 | SV 10-26-E | Rod | 407 | 220 | 99 | 53 | 631 | adhesion | 154 t | 217 | 36 / 53 |
| 9 | Gilbert 15-ton | Geared | 214 | 121 | 60 | 37 | 327 | adhesion | 85 t | 110 | 12 / 17 |
| 9 | Gilbert 20-ton | Geared | 286 | 161 | 81 | 50 | 435 | adhesion | 113 t | 141 | 12 / 17 |
| 9 | Gilbert 25-ton | Geared | 357 | 202 | 101 | 62 | 544 | adhesion | 141 t | 169 | 12 / 17 |
| 9 | General Vallejo | Rod | 145 | 73 | 27 | 9 | 234 | cylinders | 51 t | 68 | 52 / 75 |
| 10 | Maine Forney | Rod | 151 | 82 | 37 | 20 | 234 | cylinders | 57 t | 81 | 46 / 67 |
| 11 | C-18 | Rod | 431 | 230 | 100 | 51 | 667 | adhesion | 161 t | 224 | 36 / 53 |
| 12 | Climax three-truck 50-ton | Geared | 715 | 404 | 202 | 125 | 1,089 | adhesion | 283 t | 317 | 15 / 22 |
| 13 | Brooks B-4F | Rod | 574 | 309 | 137 | 72 | 887 | cylinders | 216 t | 298 | 36 / 53 |
| 14 | RGS 20 | Rod | 463 | 248 | 108 | 54 | 719 | adhesion | 174 t | 241 | 41 / 60 |
| 16 | K-27 (compound, as built) | Rod | 675 | 361 | 157 | 80 | 1,042 | adhesion | 253 t | 372 | 36 / 52 |
| 18 | White Pass No. 69 | Rod | 850 | 462 | 209 | 114 | 1,307 | adhesion | 323 t | 454 | 37 / 55 |
| 18 | Heisler 36-ton | Geared | 422 | 236 | 115 | 69 | 651 | cylinders | 165 t | 187 | 15 / 22 |
| 18 | Heisler 42-ton | Geared | 500 | 280 | 137 | 83 | 770 | cylinders | 196 t | 211 | 15 / 22 |
| 18 | Heisler 50-ton | Geared | 628 | 353 | 174 | 106 | 964 | cylinders | 247 t | 233 | 15 / 22 |
| 18 | Porter 0-4-2T (1908) | Rod | 90 | 49 | 23 | 13 | 141 | cylinders | 34 t | 39 | 39 / 57 |
| 20 | EBT No. 12 | Rod | 593 | 318 | 139 | 71 | 918 | adhesion | 223 t | 316 | 39 / 57 |
| 20 | Shay A 13-ton | Geared | 167 | 94 | 46 | 28 | 298 | cylinders | 66 t | 78 | 14 / 20 |
| 20 | Shay B 36-ton | Geared | 454 | 254 | 124 | 74 | 700 | cylinders | 178 t | 189 | 16 / 23 |
| 20 | Shay B 42-ton | Geared | 540 | 303 | 149 | 90 | 829 | cylinders | 212 t | 216 | 16 / 23 |
| 21 | B&SR No. 7 | Rod | 259 | 141 | 64 | 35 | 401 | adhesion | 99 t | 140 | 43 / 62 |
| 22 | SV No. 18 | Rod | 621 | 331 | 142 | 71 | 962 | cylinders | 232 t | 332 | 37 / 55 |
| 23 | Tweetsie No. 12 | Rod | 511 | 271 | 116 | 57 | 794 | cylinders | 190 t | 270 | 40 / 58 |
| 24 | SV No. 19 | Rod | 631 | 334 | 141 | 67 | 980 | cylinders | 234 t | 336 | 43 / 63 |
| 25 | Shay B 50-ton | Geared | 729 | 411 | 205 | 126 | 1,112 | cylinders | 288 t | 237 | 16 / 23 |
| 26 | K-28 | Rod | 738 | 392 | 167 | 81 | 1,141 | cylinders | 274 t | 391 | 39 / 57 |
| 27 | Climax A 15-ton | Geared | 214 | 121 | 60 | 37 | 327 | adhesion | 85 t | 92 | 10 / 14 |
| 27 | Climax A 18-ton | Geared | 257 | 145 | 73 | 45 | 392 | adhesion | 102 t | – | 10 / 14 |
| 27 | Climax A 22-ton | Geared | 311 | 176 | 88 | 54 | 479 | cylinders | 123 t | 118 | 10 / 14 |
| 27 | Climax B 35-ton | Geared | 500 | 283 | 141 | 87 | 762 | adhesion | 198 t | 184 | 14 / 20 |
| 27 | Climax B 40-ton | Geared | 572 | 323 | 161 | 100 | 871 | adhesion | 226 t | 207 | 14 / 20 |
| 27 | Climax B 45-ton | Geared | 643 | 363 | 181 | 112 | 980 | adhesion | 254 t | 226 | 14 / 20 |
| 28 | K-36 | Rod | 974 | 522 | 228 | 117 | 1,500 | adhesion | 365 t | 520 | 36 / 52 |
| 28 | West Side Lumber Shay 70-3 | Geared | 955 | 535 | 262 | 158 | 1,488 | cylinders | 374 t | 352 | 18 / 26 |
| 29 | Uintah Nos. 50/51 | Rod | 1,165 | 643 | 303 | 175 | 1,797 | cylinders | 450 t | 496 | 37 / 55 |
| 30 | K-37 | Rod | 1,002 | 536 | 233 | 119 | 1,544 | adhesion | 375 t | 535 | 36 / 52 |

## Inputs that are estimates

Tender loaded weights use the tender table in the log (empty weight by record or by 9,500 lb + 6 lb per gallon, full water, full fuel; a cord of wood taken as 1.2 t). Coal loads for C-16, C-19, C-18, T-12 and the K-27 slope-back tender are estimates. Boilers for re-weighted engines are scaled from the old rows by weight. The Mountaineer is figured without its auxiliary tender, as before.
