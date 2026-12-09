---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Purchase Prices

Part of [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Purchase prices
**Decided:**
- **Engines** are priced **per engine by formula** (base from weight, plus modifiers for tractive effort and coal; see Engine prices below). Replaces the five price classes. Era handling is pending.
- **Cars** use the prices below. The **secure express car** is the most expensive ordinary car; only the cranes and loaders cost more.
- Early cars take several loads to pay back; later cars pay back in about one load. That's intended: by then, engines are the cost-prohibitive purchases.
- **Starting kit:** the player starts with a **free engine and $2,000 starter cash**, and **no free cars** (decided 2026-11-29), so they pick their own path. **Starter choice (decided 2026-12-02):** any level 1 engine priced from 25% below the level 1 median up to the median ($4,988–6,650): **Bell's Gap No. 1** ($5,000, coal), ***Eureka*** ($5,250, wood), ***Bully Boy*** ($6,650, wood) or ***San Juan*** ($6,650, coal). The Porter 0-4-0ST, *Glenbrook* and *Mountaineer* are buyable from level 1; *Mountaineer* is the premium model of the period. If engine prices change, recheck the band edges (Bell's Gap is $12 inside; *Bully Boy* and *San Juan* sit on the median). Replaces the two-starter choice of 2026-11-28 (Porter 8-ton or Bell's Gap No. 1).
- **Tenders:** engines that aren't self-contained (tank engines) need a **tender** attached to run.
  - **Engine prices include the paired tender** (tenders are paired with their matching engines, decided 2026-12-02; they can still be swapped at purchase or bought as spares). At purchase it can be swapped for an **equivalent tender** (same fuel and water capacity) at no change in price. Picking a **larger or smaller** tender raises or lowers the purchase price accordingly. An engine can be bought **without a tender**. Tenders are also sold separately. **Any tender engine can couple any unlocked tender** (decided 2026-11-28): if it can haul it, it can use it, so a small engine can run with a large tender. **A tender only becomes available to buy or swap once its matching engine is unlocked**, which keeps starter engines away from oversized tenders early on.
  - Tenders are **wood tenders** (bigger **flat bunkers**) or **coal tenders** (smaller **sloped bunkers**); the fuel type is **locked**. A **paid conversion** switches an **engine** to the other fuel, where the model offers it (flat fee by engine size: **S $300, M $500, L $800, XL $1,200**; tank engines pay just the fee). **Tenders can't be converted**; buy a tender of the new fuel type. **Same price for the same size**, wood or coal. With physics, coal in a sloped bunker **slides forward** as it's used.
  - **No fuel-only tenders** for tank engines (a more modern concept).
  - Tender capacities are measured **by weight** (fuel and water) and start from **real narrow-gauge tender capacities**. Sizes decided (by water capacity); prices below (Tender prices).

**Tender capacities:** each named tender keeps its real capacity (table below); tender life follows each engine's own consumption (Cole's method with the pace model), and tenders display fuel by weight (see [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]]).

**Named tenders (decided direction):** each tender engine's historical tender is offered as a named version, and stays swappable. No auxiliary tenders or extra water cars, **except the *Mountaineer*'s auxiliary tender** (below). All others ride on 4 axles (two 4-wheel trucks); brakes are in the engine brakes table. **Fuel variants (decided):** a named tender comes only in its engine's historical fuel: wood-only engines get a wood tender, coal-only engines a coal tender, and wood-or-coal engines one of each. **Size (decided): by the tender's own water capacity**: S up to 1,400 gal, M 1,500–1,800 gal, L 2,500–4,000 gal, XL 5,000 gal and up (bands redrawn 2026-12-02 for the as-built tenders). An engine may come with a tender a size above its own (e.g. 2-8-0s); see Tender prices below. Water and fuel are as built, from the builders' catalogues and records where they exist (Baldwin 1885 and c. 1872, Brooks 1899); the rest are estimates. **Empty weight where there is no source (decided 2026-12-02): 9,500 lb + 6 lb per gallon**; the 1870s Baldwin tenders are anchored on *Glenbrook* (12,900 lb at 1,200 gal). **Length where the tank changed:** 13.3 ft + 1.6 ft per 1,000 gal over couplers, total wheelbase 0.71 × length (fitted to the earlier table). ~ = estimate.

**Mountaineer auxiliary tender (decided 2026-11-30; midpoints of user-sourced reconstructed estimates):** a **2-axle** auxiliary tender (the one exception to the 4-axle rule), added by D&RG shops ~1873–75; water at one end, coal at the other, feeding the engine's side tanks by hose. **650 gal water, 1.25 t coal** (wood version ~1.0 cord, suggested); **~7,250 lb empty**; **13' 0" over couplers**, 6' 9" wide × 7' 3" high; 2 rigid axles, ~6' 6" wheelbase, 26" wheels; hand brake, with air brakes following the *Mountaineer*'s own rules and unlock. **Comes with the engine** (included in its purchase), counts as an **S tender**, and can be mixed and matched with other engines.

| Engine | Historical fuel | Size | Length over couplers | Width | Height | Empty weight | Total wheelbase | Rigid wheelbase | Water | Fuel | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bell's Gap No. 1 | C | S | 14' 6" | 6' 8" | 7' 2" | ~8,050 lb (3.7 t) | 10' 0" | 4' 0" | 750 gal (2.8 t) | 1.35 t coal (estimate) | 750 gal from Baldwin's c. 1872 catalogue (same 11×16 six-coupled class); weight by the Glenbrook ratio |
| *Glenbrook* | W | S | 16' 0" | 7' 0" | 7' 8" | 12,900 lb (5.85 t) | 11' 0" | 4' 0" | 1,200 gal (4.5 t) | 2.0 cords / 2.2 t coal | weight and water sourced |
| DSP&P No. 51 | C | M | 15' 10" | 7' 4" | 8' 4" | ~22,600 lb (10.3 t) | 11' 3" | 4' 4" | 1,600 gal (6.1 t) | 4.54 t coal (5 short tons) | 1,600 gal from the 1885 catalogue; weight derived from a later record (C&S 191) |
| C&C *Candelaria* | W | M | 15' 6" | 7' 0" | 7' 10" | ~19,100 lb (8.7 t) | 11' 0" | 4' 2" | 1,600 gal (6.1 t) | 2.5 cords / 3.2 t coal | 1,600 gal confirmed by the 1885 catalogue |
| ET&WNC *Watauga* | W | M | 15' 8" | 7' 0" | 8' 0" | ~18,500 lb (8.4 t) | 11' 1" | 4' 2" | 1,500 gal (5.7 t) | 2.0 cords | 1885 catalogue (was 1,800 gal) |
| D&RG C-19 | C | M | 16' 2" | 7' 6" | 8' 10" | ~20,300 lb (9.2 t) | 11' 6" | 4' 6" | 1,800 gal (6.8 t) | 5.0 t coal (estimate) | 1885 catalogue, as built (the later 2,500 gal tender is not modelled) |
| Brooks U&N 2-6-0 | C | S | 15' 6" | 7' 2" | 8' 0" | ~17,650 lb (8.0 t) | 11' 0" | 4' 2" | 1,358 gal (5.1 t) | 2.7 t coal (3 short tons) | sourced; now a coal engine |
| D&RG C-16 | C | M | 15' 10" | 7' 6" | 8' 8" | ~19,100 lb (8.7 t) | 11' 3" | 4' 6" | 1,600 gal (6.1 t) | 4.54 t coal (estimate) | 1885 catalogue, as built (the later 2,500 gal tender is not modelled) |
| C&C *Belleville* | W | M | 15' 6" | 7' 0" | 7' 10" | ~19,100 lb (8.7 t) | 11' 0" | 4' 2" | 1,600 gal (6.1 t) | 2.5 cords / 3.2 t coal |  |
| ET&WNC *Unaka* | W | M | 15' 8" | 7' 2" | 8' 4" | ~18,500 lb (8.4 t) | 11' 1" | 4' 4" | 1,500 gal (5.7 t) | 2.0 cords | 1885 catalogue (was 2,200 gal) |
| SV Baldwin 10-26-E | W | M | 16' 2" | 7' 6" | 8' 10" | ~20,300 lb (9.2 t) | 11' 6" | 4' 6" | 1,800 gal (6.8 t) | 2.5 cords / 5.0 t coal | 1885 catalogue (was 2,800 gal) |
| D&RG C-18 | C | L | 17' 4" | 7' 8" | 9' 0" | ~24,500 lb (11.1 t) | 12' 4" | 4' 6" | 2,500 gal (9.5 t) | 5.4 t coal | estimate |
| Brooks B-4F | C | L | 18' 3" | 7' 10" | 9' 4" | ~27,200 lb (12.3 t) | 13' 0" | 4' 8" | 3,100 gal (11.7 t) | 6.35 t coal (7 short tons) | Brooks 1899 catalogue p. 111; 67,000 lb loaded |
| D&RG K-27 | C | L | 18' 11" | 8' 2" | 9' 10" | ~30,500 lb (13.8 t) | 13' 5" | 4' 8" | 3,500 gal (13.2 t) | 7.71 t coal (estimate) | slope-back tender as built 1903; the later 4,100 gal rectangular tender is not modelled |
| White Pass No. 69 | C | L | 20' 0" | 8' 2" | 9' 8" | ~33,500 lb (15.2 t) | 14' 4" | 4' 8" | 4,000 gal (15.1 t) | 7.5 t coal | coal sourced |
| EBT No. 12 | C | L | 18' 6" | 8' 0" | 9' 6" | ~27,500 lb (12.5 t) | 13' 4" | 4' 8" | 3,000 gal (11.4 t) | 5.44 t coal (6 short tons) | sourced water and coal |
| SV No. 18 | W | L | 19' 6" | 8' 0" | 9' 10" (wood racks) | ~23,150 lb (10.5 t) | 14' 0" | 4' 8" | 4,000 gal (15.1 t) | 6.5 cords / 6.8 t coal | empty weight worked back from the 76,000 lb loaded tender in Baldwin's specification (via Locobase 12507) less 4,000 gal and 6.5 cords at 1.36 t (revised 2026-12-05; was the 33,500 lb rule estimate; ~25,400 lb at the old 1.2 t cord, refigured 2026-12-06) |
| SV No. 19 | W | L | 19' 8" | 8' 0" | 9' 8" | ~33,500 lb (15.2 t) | 14' 0" | 4' 8" | 4,000 gal (15.1 t) | 6.0 cords / 6.4 t coal | water is an estimate (was 3,500 gal) |
| D&RGW K-36 | C | XL | 22' 4" | 8' 8" | 10' 8" (13' 0" doghouse) | 39,800 lb (18.1 t) | 15' 10" | 5' 0" | 5,000 gal (18.9 t) | 8.16 t coal | ~100,000 lb loaded |
| D&RGW K-37 | C | XL | 22' 10" | 9' 0" | 13' 6" (doghouse) | 46,000 lb (20.9 t) | 16' 2" | 5' 0" | 6,000 gal (22.7 t) | 8.16 t coal | ex-C-41 tender; ~114,000 lb loaded |
| D&RG T-12 | C | M | 15' 10" | 7' 6" | 8' 8" | ~19,100 lb (8.7 t) | 11' 3" | 4' 6" | 1,600 gal (6.1 t) | 4.54 t coal (estimate) | 1885 catalogue (was 2,500 gal) |
| D&RGW K-28 | C | XL | 21' 6" | 8' 6" | 10' 6" | 40,850 lb (18.5 t) | 15' 4" | 4' 10" | 5,000 gal (18.9 t) | 7.26 t coal | 98,500 lb loaded |
| *Eureka* | W | S | 15' 3" | 7' 2" | 8' 2" | ~12,900 lb (5.85 t) | 10' 10" | 4' 2" | 1,200 gal (4.5 t) | 2.0 cords | 1885 catalogue tank; weight as *Glenbrook* (same builder, year and tank) |
| *General Vallejo* | W/C | S | 15' 3" | 7' 0" | 7' 10" | ~12,900 lb (5.85 t) | 10' 10" | 4' 0" | 1,200 gal (4.5 t) | 2.0 cords / 2.5 t coal | estimate, figured as a Baldwin 8-18 C |
| DSP&P Cooke 2-6-0 | C | M | 15' 10" | 7' 4" | 8' 6" | ~23,900 lb (10.8 t) | 11' 3" | 4' 6" | 1,600 gal (6.1 t) | 5.44 t coal (6 short tons) | sourced (one source); weight derived from a later record (C&S 9) |
| RGS 20 | C | L | 17' 4" | 7' 10" | 9' 4" | ~24,500 lb (11.1 t) | 12' 4" | 4' 8" | 2,500 gal (9.5 t) | 4.54 t coal | as built |
| Tweetsie No. 12 | C | L | 18' 1" | 7' 10" | 9' 2" | ~33,200 lb (15.1 t) | 12' 10" | 4' 8" | 3,000 gal (11.4 t) | 3.63 t coal (4 short tons) | 3,000 gal and 4 tons of coal sourced (Baldwin's 1917 specification, via the National Register nomination); empty weight worked back from its 165,000 lb engine and tender (decided 2026-12-05; was 5.9 t and the 27,500 lb rule estimate) |

**Tender store names (decided 2026-12-05):** **Year Builder Tender, Descriptor (Fuel / Water)**: the year and builder are the engine's, the descriptor is the engine's, and the end gives the tender's full fuel by weight and its water (Your idea ✓). The fuel type is shown on the store page, not in the name; wood is shown by weight at 1.36 t per cord (Mechanics). A wood-or-coal engine has one tender of each. The *Mountaineer*'s auxiliary tender: **1874 D&RG Shops Auxiliary Tender, Mountaineer (1.3 t / 650 gal)** coal (the shops built it about 1873–75; a wood version of about 1.0 cord, 1.4 t, is only a suggestion).

| Tender (table above) | Store name |
|---|---|
| Bell's Gap No. 1 | 1872 Baldwin Tender, Bell's Gap (1.4 t / 750 gal) |
| *Glenbrook* | 1875 Baldwin Tender, Glenbrook (2.7 t / 1,200 gal) |
| DSP&P No. 51 | 1880 Baldwin Tender, 10-24 E (4.5 t / 1,600 gal) |
| C&C *Candelaria* | 1880 Baldwin Tender, Candelaria (3.4 t / 1,600 gal) |
| ET&WNC *Watauga* | 1880 Baldwin Tender, Watauga (2.7 t / 1,500 gal) |
| D&RG C-19 | 1881 Baldwin Tender, Old Rube (5.0 t / 1,800 gal) |
| Brooks U&N 2-6-0 | 1881 Brooks Tender, Mogul (2.7 t / 1,358 gal) |
| D&RG C-16 | 1882 Baldwin Tender, Class 60 (4.5 t / 1,600 gal) |
| C&C *Belleville* | 1882 Baldwin Tender, Belleville (3.4 t / 1,600 gal) |
| ET&WNC *Unaka* | 1882 Baldwin Tender, Unaka (2.7 t / 1,500 gal) |
| SV Baldwin 10-26-E | 1888 Baldwin Tender, 10-26 E (3.4 t / 1,800 gal) |
| D&RG C-18 | 1896 Baldwin Tender, Goldfield (5.4 t / 2,500 gal) |
| Brooks B-4F | 1898 Brooks Tender, B-4F (6.3 t / 3,100 gal) |
| D&RG K-27 | 1903 Baldwin Tender, Mudhen (7.7 t / 3,500 gal) |
| White Pass No. 69 | 1908 Baldwin Tender, 10-36 E (7.5 t / 4,000 gal) |
| EBT No. 12 | 1911 Baldwin Tender, 12-28¼ E (5.4 t / 3,000 gal) |
| SV No. 18 | 1916 Baldwin Tender, Mikado No. 18 (8.8 t / 4,000 gal) |
| SV No. 19 | 1920 Schenectady Tender, Mikado No. 19 (8.2 t / 4,000 gal) |
| D&RGW K-36 | 1925 Baldwin Tender, K-36 (8.2 t / 5,000 gal) |
| D&RGW K-37 | 1928 Burnham Shops Tender, K-37 (8.2 t / 6,000 gal) |
| D&RG T-12 | 1883 Baldwin Tender, Class 47 (4.5 t / 1,600 gal) |
| D&RGW K-28 | 1923 Schenectady Tender, Class 140 (7.3 t / 5,000 gal) |
| *Eureka* | 1875 Baldwin Tender, Eureka (2.7 t / 1,200 gal) |
| *General Vallejo* | 1881 Baldwin Tender, General Vallejo (2.7 t / 1,200 gal) [wood]; 1881 Baldwin Tender, General Vallejo (2.5 t / 1,200 gal) [coal] |
| DSP&P Cooke 2-6-0 | 1884 Cooke Tender, Mogul (5.4 t / 1,600 gal) |
| RGS 20 | 1899 Schenectady Tender, Portland (4.5 t / 2,500 gal) |
| Tweetsie No. 12 | 1917 Baldwin Tender, 10-26 D (3.6 t / 3,000 gal) |

**Generic tenders: dropped (decided 2026-11-28).** Every tender engine has a named tender, so the generic S / M / L / XL tenders are no longer offered.

**Tender prices (kept 2026-11-29 after checking against engine prices; 5–11% of an engine):** **S $500, M $900, L $1,100, XL $1,600** (period figures found: S ~$450–700, M ~$700–950, L ~$950–1,250, XL ~$1,250–1,600+). These set the price change when swapping a default tender for a bigger or smaller one at purchase, and the price of a spare tender.

**Onboard bunkers (tank engines):** sized from **real ratios**. Small tank engines carry roughly **1/8–1/4 of an S tender's** fuel and water (e.g. Porter 6-ton saddle tank: 200 gal); large articulated tank engines (e.g. 2-6-6-2T) carry about **L-tender** amounts. Two-truck geared engines (user-sourced): **The engine-by-engine onboard figures are in the brakes and capacity table of [[Game Projects/Railroad Game/03-Content/Engine Data|Engine Data]]** (catalogue values for the Shays, Climaxes, Porters and the Lima 70-3 since 2026-12-03); the ranges below are the earlier class guide.

| Engine | Weight range | Water | Fuel |
|---|---|---|---|
| Shay Class A (2 cyl., 2 trucks) | 6–24 t | 300–830 gal | ~0.5–1 t coal / ~0.75–1 cord wood |
| Shay Class B (3 cyl., 2 trucks) | 24–60 t | 830–2,000 gal | 1.5–3 t coal / ~1–2 cords wood |
| Climax Class A (vertical boiler) | 10–20 t | ~400–750 gal | ~0.5–1 t coal / ~0.75–1 cord wood |
| Climax Class B (horizontal boiler) | 17–60 t | ~750–1,800 gal | ~1.5–3 t coal / ~1–2 cords wood |
| Heisler, 2-truck | 17–60 t | ~750–1,800 gal | up to 3.65 t coal / 2 cords wood (the largest two-truck models; the roster stops at 50 tons) |
 Additional tank-engine capacities (user-sourced estimates): **H.K. Porter 0-4-2T** 150–300 gal, 0.25–0.5 t coal or ~0.25–0.5 cord; **Maine 2-ft Forney** 400–800 gal, 0.25–1.5 t coal; **NPC Bully Boy (Mason Bogie)** ~600–800 gal, ~1–1.5 t coal or ~1 cord. **Decided:** use real capacities; consumption follows each engine (Cole's method with the pace model, see Mechanics). Short water range on tank engines (e.g. *Mountaineer* about 0.75 h on coal from its own 960 gal tank and about 1.25 h with its auxiliary tender, both scaled figures; *San Juan* ~2.5 h; Porters under 3 h) is expected gameplay.
  - **Coal is poured in** as 1 t units and **shoveled out in scoops** of up to 10 kg (firewood pieces up to 5 kg); each scoop or piece is one of the engine's heat units (see Mechanics), and tenders and bunkers display fuel by weight.

**Engine prices (decided 2026-11-28; recalculated 2026-12-03 for the 59 as-built engines; working values, era handling pending)**

**Price = base + tractive effort modifier + coal modifier**, rounded to the nearest $50. Additive modifiers, so each can be tuned on its own. Prices use the normal fuel-efficiency setting (fixed data; the slider doesn't change them).
- **Base:** engine weight (without tender) × **$0.15/lb**.
- **Tractive effort modifier:** **$0.25 × (usable tractive effort − expected tractive effort)**, where expected = **0.206 lbf per lb** of engine weight (the roster median of usable tractive effort per lb).
- **Coal modifier:** equal to the paid fuel conversion fee (**S $300, M $500, L $800, XL $1,200**), so buying an engine fitted for coal costs the same as buying it for wood and converting. Applies to coal-only engines too.
- **Size class follows engine weight** (S under 30 t, M 30–45 t, L 45–65 t, XL over 65 t). The Heisler 50-ton and Shay B 50-ton are L (corrected 2026-12-03); as wood burners their prices are unchanged.
- **Gearing options (decided 2026-12-05):** a Shay A costs the same with either gear set (chosen when buying); the Climax A's and Gilbert Class A's two-speed gearbox is standard and its price stays on the low-gear figures (low gear 7.5:1, Climax's 1926 archive specs; prices unchanged, the low gear being grip-limited).
- **Geared engines repriced 2026-12-05** with their tractive effort at Lima's 75% of boiler pressure (decided 2026-12-05); same formula. Lower: Shays $250–1,050, Climax B $150–500, Climax C three-truck $300; unchanged where the pull is adhesion-limited (Heislers, Climax A, Dunkirk / Gilbert). Expected tractive effort stays 0.206 lbf per lb (the roster median is now 0.205).
- **Geared families are priced per size.** The two Carson & Colorado 4-4-0s share a row. **Dunkirk / Gilbert lineup (decided 2026-12-05):** the shared Dunkirk / Gilbert 15 / 20 / 25-ton rows and the Climax A 15-ton are gone; the Dunkirk 7-ton and Gilbert Class A 12-ton are new, and the Gilbert Class A 15-ton keeps the former Climax A 15-ton price.
- **Recalculated 2026-12-03** by the same formula from the as-built weights and tractive efforts (usable tractive effort = the lesser of the rated figure and 25% of weight on drivers). Rows removed with their engines: Climax C 60 and 70-ton, Heisler 3-truck 55 / 60 / 70-ton, Shay C (GC&E). The Climax A rows are on the low gear and the Heisler rows on gearing set by grip (decided 2026-12-05: rated pull = 25% of weight; prices unchanged), so both are adhesion-limited.
- Historical anchors: the first Lima Shay (Class A, 1880) sold for $1,700; Baldwin quoted $6,850 for a Utah Central narrow-gauge engine (1895); Baldwin billed the Carson & Colorado $9,000 each for two 4-4-0s (1883); Shays sold for $10,500 (1925) and $23,025 (1929).

| Size | Engine | Rated TE (lbf) | Usable TE (lbf) | Base | TE modifier | Coal modifier | Wood price | Coal price |
|---|---|---|---|---|---|---|---|---|
| S | Porter 0-4-0ST, 6-ton | 2,499 | 2,499 | $1,800 | +$0 | – | $1,800 | – |
| S | Dunkirk 7-ton | 3,499 | 3,499 | $2,100 | +$150 | +$300 | $2,250 | $2,550 |
| S | Shay A 10-ton | 3,465 | 3,465 | $3,000 | −$150 | +$300 | $2,850 | $3,150 |
| S | Porter 0-4-2T (1908) | 3,332 | 3,332 | $3,200 | −$250 | – | $2,950 | – |
| S | Gilbert Class A 12-ton | 10,238 | 6,000 | $3,600 | +$250 | +$300 | $3,850 | $4,150 |
| S | Shay A 13-ton | 6,048 | 6,048 | $4,250 | +$50 | +$300 | $4,300 | $4,600 |
| S | Bell's Gap No. 1 | 5,714 | 5,714 | $4,950 | −$250 | +$300 | – | $5,000 |
| S | Gilbert Class A 15-ton | 11,873 | 7,500 | $4,500 | +$350 | +$300 | $4,850 | $5,150 |
| S | Eureka | 5,595 | 5,595 | $5,850 | −$600 | – | $5,250 | – |
| S | General Vallejo | 5,829 | 5,829 | $5,850 | −$550 | +$300 | $5,300 | $5,600 |
| S | Maine Forney | 5,566 | 5,566 | $6,000 | −$650 | +$300 | – | $5,650 |
| S | Climax A 18-ton | 12,265 | 9,000 | $5,400 | +$400 | – | $5,800 | – |
| S | Shay A 18-ton | 8,331 | 8,331 | $6,200 | −$50 | +$300 | $6,150 | $6,450 |
| S | San Juan | 8,064 | 8,064 | $6,600 | −$250 | +$300 | – | $6,650 |
| S | BRB&L 5 | 6,567 | 6,567 | $7,500 | −$950 | +$300 | – | $6,850 |
| S | Bully Boy | 8,386 | 8,386 | $6,900 | −$250 | – | $6,650 | – |
| S | C&C 4-4-0s (Candelaria, Belleville) | 9,639 | 8,000 | $7,200 | −$450 | – | $6,750 | – |
| S | Brooks U&N | 10,240 | 9,625 | $6,850 | +$50 | +$300 | – | $7,200 |
| S | Glenbrook | 7,288 | 7,288 | $7,800 | −$850 | – | $6,950 | – |
| S | Climax A 22-ton | 13,125 | 11,000 | $6,600 | +$500 | – | $7,100 | – |
| S | Watauga | 10,259 | 10,259 | $7,500 | +$0 | – | $7,500 | – |
| S | T-12 | 10,366 | 10,000 | $7,950 | −$250 | +$300 | – | $8,000 |
| S | Unaka | 12,157 | 11,000 | $7,800 | +$50 | – | $7,850 | – |
| S | Cooke 2-6-0 | 10,871 | 10,871 | $8,750 | −$300 | +$300 | – | $8,750 |
| S | DSP&P 51 | 12,095 | 12,000 | $8,400 | +$100 | +$300 | – | $8,800 |
| S | Mountaineer | 10,985 | 10,985 | $9,300 | −$450 | +$300 | $8,850 | $9,150 |
| S | C-16 | 13,439 | 13,000 | $9,000 | +$150 | +$300 | – | $9,450 |
| M | B&SR 7 | 10,072 | 9,500 | $10,000 | −$1,050 | +$500 | – | $9,450 |
| M | SV 10-26-E | 17,643 | 15,000 | $10,200 | +$250 | – | $10,450 | – |
| M | C-19 | 17,055 | 15,000 | $10,200 | +$250 | +$500 | – | $10,950 |
| M | C-18 | 17,055 | 16,000 | $10,800 | +$300 | +$500 | – | $11,600 |
| M | Climax B 35-ton | 16,916 | 16,916 | $10,500 | +$600 | – | $11,100 | – |
| M | Shay B 36-ton | 14,314 | 14,314 | $11,700 | −$450 | – | $11,250 | – |
| M | Heisler 2-truck 36-ton | 17,989 | 17,989 | $10,800 | +$800 | – | $11,600 | – |
| M | RGS 20 | 18,651 | 17,250 | $12,750 | −$50 | +$500 | – | $13,200 |
| M | Climax B 40-ton | 19,301 | 19,301 | $12,000 | +$700 | – | $12,700 | – |
| M | Shay B 42-ton | 16,886 | 16,886 | $13,050 | −$250 | – | $12,800 | – |
| M | Heisler 2-truck 42-ton | 20,968 | 20,968 | $12,600 | +$900 | – | $13,500 | – |
| M | Climax B 45-ton | 20,618 | 20,618 | $13,500 | +$500 | – | $14,000 | – |
| M | Tweetsie 12 | 19,149 | 19,149 | $14,800 | −$300 | +$500 | – | $15,000 |
| M | Brooks B-4F | 21,172 | 21,172 | $14,200 | +$450 | +$500 | – | $15,100 |
| L | Climax C 50-ton three-truck | 23,816 | 23,816 | $15,000 | +$800 | +$800 | – | $16,600 |
| L | Shay B 50-ton | 22,563 | 22,563 | $15,800 | +$200 | – | $16,000 | – |
| L | Heisler 2-truck 50-ton | 25,007 | 25,000 | $15,000 | +$1,100 | – | $16,100 | – |
| L | EBT Mikado | 22,108 | 22,000 | $16,800 | −$250 | +$800 | – | $17,350 |
| L | SV 18 | 23,161 | 23,161 | $18,900 | −$700 | – | $18,200 | – |
| L | SV 19 | 23,711 | 23,711 | $19,200 | −$650 | – | $18,550 | – |
| L | K-27 (as built) | 25,703 | 25,000 | $18,800 | −$200 | +$800 | – | $19,400 |
| L | K-28 | 27,540 | 27,540 | $21,000 | −$300 | +$800 | – | $21,500 |
| L | White Pass 69 | 31,416 | 31,000 | $20,150 | +$850 | +$800 | – | $21,800 |
| XL | Lima Shay 70-3 (West Side Lumber) | 30,350 | 30,350 | $23,750 | −$550 | – | $23,150 | – |
| XL | K-36 | 36,164 | 35,950 | $28,050 | −$650 | +$1,200 | – | $28,600 |
| XL | K-37 | 37,091 | 37,062 | $28,100 | −$400 | +$1,200 | – | $28,900 |
| XL | Uintah 2-6-6-2T | 42,075 | 42,075 | $36,900 | −$2,150 | +$1,200 | – | $35,950 |

**Car prices (by ton class; decided 2026-12-02, written 2026-12-03)**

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
| Tank cars (prices kept 2026-12-07 after the goods-price rework: oil tanks repay in about 2 loads of Crude Oil, 1 of Kerosene or Gasoline; water tanks in 5–6.6 loads of Water, accepted since water is hauled constantly) | Water 1,000 gal $250; Oil 2,000 gal $395; Water 2,000 gal $395; Coffin tank 3,000 gal $590; Water 3,000 gal $590; Oil 4,500 gal $885; Water 4,000 gal $845; Oil 5,500 gal $960; Oil and Water 6,000 gal (steel frame) $1,130 each | **Rule (decided 2026-12-05):** the price of the same flat under the car price rule + $0.075 per gallon of named size (nearest $5). Cars on their own frames price the frame as a flat of the same rating (No. 187 as 20 tons, $545; the 6,000 gal steel frame as 25 tons, about $680). The rate keeps the level 1 water car at its earlier $250 |
| **Secure express**, M / L | **$4,000 / $7,000** | |
| Coach, small / large | $2,000 / $3,000 | small: ex-AT&SF, Denver; large: D&RG 280, Geneva, Como, Pullman (lineup 2026-12-05) |
| Parlor / Open observation | not set | added 2026-12-05; price waits for passenger pacing and the loading discussion |
| Combination / Mail car | $1,800 / $2,500 | every combination; both mail cars (lineup 2026-12-05) |
| Caboose, 4-wheel / short / long | $500 / $750 / $1,250 | both long cabooses (1900 and the 1923 rebuilt car) at $1,250 (2026-12-05) |
| Wrecking cranes: Traveling Derrick (light) / Derrick OZ (70-ton) | $9,000 / $16,000 | train cranes are on pause (2026-12-02) |
| Loader cars: Barnhart / Lidgerwood / Model C / Universal | $4,800 / $8,500 / $7,800 / $10,000 | decided 2026-12-01, working values; train cranes are on pause. The car-top prices include a host flat; the Model C needs a 30 ft flat as host (decided 2026-12-02, hence $7,800). No documented price was found for the Lidgerwood loader or the Model C |

Historical anchors: 1870s narrow-gauge flat ~$350, gondola ~$385, box ~$450; Nevada Northern's 100-ton crane cost $16,015 new (1907). D&RG short cabooses cost $720 each (first 12, 0500 series); the D&RGW long cabooses rebuilt 1920–23 cost $2,100. Passenger and express car prices are estimates.

**Car upgrades (decided 2026-12-06):** **30 lb retainer, $100 per car** (replaces the standard 15 lb retaining valve on an air-fitted car; Mechanics A1b).
