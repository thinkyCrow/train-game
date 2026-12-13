---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Engine Data

Part of [[03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Engine performance and weights (working values)
**Stats tracked per engine:** cylinders (bore × stroke), driver diameter, boiler pressure, **tractive effort** (pulling force), **engine weight** and weight on drivers (grip before slipping), grate area (fire size), fuel and water capacity, and size class (S / M / L / XL). **Tractive effort (decided):** every rod engine uses the standard published formula (0.85 × pressure × bore² × stroke ÷ driver diameter), even where a published figure differs; **geared engines use 0.75 × pressure (decided 2026-12-05)**, Lima's own rating rule (Railway and Locomotive Engineering, Mar 1906), taken to account for the losses through the gears (there is no separate gear-loss factor in the physics; Decision Log, 2026-12-04); the Shays then match Lima's printed ratings to within their rounding (70-3: 30,375 lbf by the formula against a printed 30,350; the formula figure is used, as for every engine, 2026-12-09); per the standard, multiply by 1.5 for three cylinders and by 2 for four (two-engine articulateds), and geared engines multiply by the gear ratio. **Compound form (kept for future engines):** per cylinder pair, a Vauclain compound uses ⅔ × pressure on the high-pressure cylinders and ¼ × pressure on the low-pressure ones in place of 0.85 × pressure (Baldwin's printed rule); the K-27 as built is the only compound. Usable pull is capped by adhesion (about 0.25–0.30 × weight on drivers). **Heisler gear ratio (decided 2026-12-05):** no published ratio, so each Heisler's ratio is the one at which its geared rating equals 25% of its weight (the shop's dry, unsanded grip), factor of adhesion 4.0: 36-ton 2.03, 42-ton 2.00, 50-ton 1.91 (replaces the 2.1:1 estimate; Scripts/heisler_ratio.py). The 1899–1908 trade articles' 8–12 mph are working speeds with a train (the 60-ton of 1899: 15 mph maximum running empty, 5–7 mph with a train), not top speeds; fitting the top speed to them would need 2.8–5:1, far beyond what the wheels can grip. **Weight on drivers** (adhesion weight) gives the **factor of adhesion** (weight on drivers ÷ tractive effort; about 4 is typical, below ~4 slips easily); engines where every wheel is driven use their full engine weight.

**How they feed the game (decided):** boiler output (Cole's method, from firebox and tube heating surface) caps sustained steam and sets fuel and water use through the pace model; steam use per stroke (cylinder size and pressure) sets live demand, so a hard-worked engine can run out of steam; grate area sets firebox size; weight on drivers limits pull before slipping; driver diameter and stroke set practical and integrity speeds.

| Engine | Level (year) | Size | Cylinders (in) | Drivers (in) | Boiler (psi) | Gear ratio | Tractive effort | Engine weight | Weight on drivers | Factor of adhesion | Grate (sq ft) | Practical / integrity speed | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Porter 0-4-0ST, 6-ton (1874 line) | 1 (1871–79) | S | 7×12 | 24 | 120 | – | 2,499 lbf (11 kN) | 12,000 lb (5.4 t) | = engine weight | 4.80 | 2.6 | 39 / 57 mph | Porter's 1874 catalogue line (prints 2,495 lbf); was the 8-ton row; boiler and grate are refitted estimates; 200 gal tank and 600 lb coal kept from the old row |
| Bell's Gap No. 1 (Baldwin 0-6-0) | 1 (1871–79) | S | 11×16 | 36 | 125 | – | 5,714 lbf (25 kN) | 33,000 lb (15.0 t) | = engine weight | 5.78 | 6.6 | 44 / 64 mph | Baldwin 1885 catalogue class 6-16 D (1872 engine, stated year gap); starter |
| *Eureka* (E&P No. 4, Baldwin 4-4-0) | 1 (1871–79) | S | 12×16 | 42 | 120 | – | 5,595 lbf (25 kN) | 39,000 lb (17.7 t) | 26,000 lb | 4.65 | 7.3 | 52 / 75 mph | mixed-use; Baldwin 1885 catalogue class 8-18 C (1875 engine, stated year gap); starter |
| NPC *Bully Boy* (Mason Bogie 0-6-6T) | 1 (1871–79) | S | 13×16 | 37 | 135 | – | 8,386 lbf (37 kN) | 46,000 lb (20.9 t) | 39,000 lb | 4.65 | 9 | 45 / 66 mph | 13×16 and 37 in drivers sourced (Mason builders' list, c/n 584, 1877); weight and boiler are estimates; starter |
| Mason Bogie 2-6-6T, DSP&P No. 4 *San Juan* | 1 (1871–79) | S | 12×16 | 34 | 140 | – | 8,064 lbf (36 kN) | 43,850 lb (19.9 t) | 37,200 lb | 4.61 | 9.8 | 42 / 61 mph | mixed-use; 12×16 and 34 in drivers sourced; weight matches No. 15 *Breckenridge* exactly, may be copied; starter |
| Baldwin 8-20 D *Glenbrook* 2-6-0 | 1 (1871–79) | S | 13×16 | 41 | 130 | – | 7,288 lbf (32 kN) | 52,000 lb (23.6 t) | 42,000 lb | 5.76 | 7.58 | 50 / 73 mph | 41 in drivers sourced; documented 13×16, 52,000 lb kept over the 1885 catalogue row; weight on drivers ~42,000 lb is an estimate |
| D&RG *Mountaineer* (No. 13, Vulcan double Fairlie) | 1 (1871–79) | S | 4× 10×18 | 39 | 140 | – | 10,985 lbf (49 kN) | 62,000 lb (28.1 t) | = engine weight | 5.64 | 11 | 43 / 62 mph | published TE 9,280 lbf; about 960 US gal and 1 t coal on board; No. 13 (1873), No. 101 (1876), No. 1001 (1881), retired 1883 |
| DSP&P No. 51 (Baldwin 2-8-0, C&S 191, B-4a) | 2 (1880) | S | 15×18 | 37 | 130 | – | 12,095 lbf (54 kN) | 56,000 lb (25.4 t) | 48,000 lb | 3.97 | 13.3 | 40 / 59 mph | Baldwin 1885 catalogue class 10-24 E; 130 psi as built |
| C&C *Candelaria* class 4-4-0 | 2 (1880) | S | 14×18 | 42 | 135 | – | 9,639 lbf (43 kN) | 48,000 lb (21.8 t) | 32,000 lb | 3.32 | 10.2 | 46 / 67 mph | Baldwin 1885 catalogue class 8-22 C |
| ET&WNC *Watauga* 2-6-0 | 2 (1880) | S | 14×18 | 38 | 130 | – | 10,259 lbf (46 kN) | 50,000 lb (22.7 t) | 42,000 lb | 4.09 | 9 | 41 / 60 mph | Baldwin c/n 5403 (Dec 1880); cylinders, drivers and pressure per Locobase; weights from the 1885 catalogue class 8-22 D |
| D&RG C-19 2-8-0 | 3 (1881) | M | 16×20 | 37 | 145 | – | 17,055 lbf (76 kN) | 68,000 lb (30.8 t) | 60,000 lb | 3.52 | 15 | 36 / 53 mph | Baldwin 1885 catalogue class 10-26 E; 145 psi as built (later reboilered to 160 psi, about 19,000 lbf) |
| Brooks 2-6-0, Utah & Northern | 3 (1881) | S | 14×18 | 41 | 140 | – | 10,240 lbf (46 kN) | 45,800 lb (20.8 t) | 38,500 lb | 3.76 | 11 | 45 / 65 mph | U&N Nos. 23–45 (1881); coal; 41 in drivers sourced |
| D&RG C-16 2-8-0 | 4 (1882) | S | 15×20 | 37 | 130 | – | 13,439 lbf (60 kN) | 60,000 lb (27.2 t) | 52,000 lb | 3.87 | 14 | 36 / 53 mph | Baldwin 1885 catalogue class 10-24½ E; 130 psi as built (14,990 lbf at the later 145 psi) |
| ET&WNC *Unaka* 2-8-0 | 4 (1882) | S | 14×18 | 37 | 150 | – | 12,157 lbf (54 kN) | 52,000 lb (23.6 t) | 44,000 lb | 3.62 | 10.8 | 40 / 59 mph | Baldwin 1885 catalogue class 10-22 E |
| Dunkirk, 7-ton (four-wheel) | 4 (1882) | S | 2× 6×8 | 24 | 120 | 3.24:1 | 3,499 lbf (16 kN) | 14,000 lb (6.4 t) | = engine weight | 4.00 | 3.0 | 6.2 / 9.0 mph | geared; Dunkirk Iron Works' four-wheel model (Geared Steam calls it the "Grasshopper"), about 7 tons on two fixed axles, vertical boiler, two vertical cylinders, spur gears and side rods, 3 ft gauge (sourced); cylinders, wheels, pressure, boiler and capacities are estimates (boiler and capacities scaled from the 1874 Porter 0-4-0ST by weight); gear ratio set by grip, single speed (decided 2026-12-05) |
| D&RG T-12 4-6-0 (Class 47) | 5 (1883) | S | 14×20 | 45 | 140 | – | 10,366 lbf (46 kN) | 53,000 lb (24.0 t) | 40,000 lb | 3.86 | 12 | 44 / 64 mph | passenger; Baldwin 1885 catalogue class 10-22 D; 140 psi as built |
| Shay A, 10-ton | 5 (1883) | S | 2× 5×8 | 20 | 150 | 3.08:1 | 3,465 lbf (15 kN) | 20,000 lb (9.1 t) | = engine weight | 5.77 | 4.2 | 5.4 / 7.9 mph | geared; dated 1883, figures from Lima's 1911 listing; weight and fuel are estimates |
| Shay A, 18-ton | 5 (1883) | S | 2× 7×12 | 26 | 160 | 3.07:1 | 8,331 lbf (37 kN) | 41,300 lb (18.7 t) | = engine weight | 4.96 | 8.1 | 7.2 / 10 mph | geared; was the 20-ton row; dated 1883, figures from Lima's 1911 listing, weight and fuel from the 1921 catalogue |
| C&C *Belleville* class 4-4-0 | 5 (1883) | S | 14×18 | 42 | 135 | – | 9,639 lbf (43 kN) | 48,000 lb (21.8 t) | 32,000 lb | 3.32 | 10.2 | 46 / 67 mph | same class figures as *Candelaria* |
| DSP&P Cooke 2-6-0 | 6 (1884) | S | 14×18 | 40 | 145 | – | 10,871 lbf (48 kN) | 58,300 lb (26.4 t) | 50,500 lb | 4.65 | 11.5 | 44 / 63 mph | mixed-use; 14×18 sourced |
| Mason Bogie 2-4-4T, BRB&L No. 5 | 7 (1885) | S | 13×16 | 49 | 140 | – | 6,567 lbf (29 kN) | 50,000 lb (22.7 t) | 34,000 lb | 5.18 | 12 | 60 / 87 mph | passenger |
| *General Vallejo* 4-4-0 | 7 (1885) | S | 12×16 | 42 | 125 | – | 5,829 lbf (26 kN) | 39,000 lb (17.7 t) | 26,000 lb | 4.46 | 7.7 | 52 / 75 mph | mixed-use; Sonoma Valley Railroad No. 3 (Baldwin c/n 5488, built 1881; sold 1889 to the Oahu Railway & Land Co.); its class is not found, so the figures are Baldwin's 1885 catalogue 8-18 C row (estimate); level 7 by the year of those figures (decided 2026-12-05; was level 9) |
| Baldwin 10-26-E, Sumpter Valley | 8 (1888) | M | 16×20 | 37 | 150 | – | 17,643 lbf (78 kN) | 68,000 lb (30.8 t) | 60,000 lb | 3.40 | 14.6 | 36 / 53 mph | Baldwin 1885 catalogue class 10-26 E |
| Gilbert Class A, 12-ton | 9 (1890) | S | 2× 6½×7 | 26 | 160 | 7.5:1 | 10,238 lbf (46 kN) | 24,000 lb (10.9 t) | = engine weight | 2.34 | 4.4 | 6.0 / 8.7 mph | geared; two-speed like the Climax A (Gearing options); figures from the Climax 1924 catalogue 12-ton Class A, standing in for 1890; grate and boiler are estimates (scaled from the 15-ton by weight); adhesion-limited (decided 2026-12-05) |
| Gilbert Class A, 15-ton | 9 (1890) | S | 2× 7×7 | 26 | 160 | 7.5:1 | 11,873 lbf (53 kN) | 30,000 lb (13.6 t) | = engine weight | 2.53 | 5.5 | 6.0 / 8.7 mph | geared; the former Climax A 15-ton row, moved and renamed (decided 2026-12-05): Climax 1924 catalogue 15-ton Class A, standing in for 1890; two-speed (Gearing options); adhesion-limited |
| Maine 2-ft Forney 0-4-4T (SR No. 5 / WW&F No. 9) | 10 (1891) | S | 10½×14 | 33 | 140 | – | 5,566 lbf (25 kN) | 40,000 lb (18.1 t) | 24,000 lb | 4.31 | 6.2 | 46 / 67 mph | passenger; working order (36,000 lb empty, 600 gal water, ¾ t coal) |
| D&RG C-18 2-8-0 | 11 (1896) | M | 16×20 | 37 | 145 | – | 17,055 lbf (76 kN) | 72,000 lb (32.7 t) | 64,000 lb | 3.75 | 14 | 36 / 53 mph | 37 in drivers as built (38 in came with thicker tires c. 1917); No. 315 later reboilered to 160 psi |
| Climax C, 50-ton three-truck (White Pass & Yukon No. 8) | 12 (1897) | L | 2× 12½×14 | 31 | 200 | 2.25:1 | 23,816 lbf (106 kN) | 100,000 lb (45.4 t) | = engine weight | 4.20 | 16.8 | 15 / 22 mph | geared; shop no. 167 (Dec 1897), the only narrow-gauge three-truck Climax; 31 in wheels and 50 tons sourced (Engineering News 1897); cylinders and pressure from the 1924 catalogue; coal only; replaces the Climax C 55-ton row |
| Brooks B-4F 2-8-0 (RGS 74) | 13 (1898) | M | 16×20 | 37 | 180 | – | 21,172 lbf (94 kN) | 94,500 lb (42.9 t) | 86,000 lb | 4.06 | 19.3 | 36 / 53 mph | Brooks 1899 catalogue p. 111 (engine, grate and boiler) |
| RGS 20 4-6-0 (T-19) | 14 (1899) | M | 16×20 | 42 | 180 | – | 18,651 lbf (83 kN) | 85,000 lb (38.6 t) | 69,000 lb | 3.70 | 16 | 41 / 60 mph | mixed-use |
| D&RG K-27 2-8-2 (as built 1903, Vauclain compound) | 16 (1903) | L | 4× 13 & 22×22 | 40 | 200 | – | 25,703 lbf (114 kN) | 125,500 lb (56.9 t) | 100,000 lb | 3.89 | 30.2 | 36 / 52 mph | as built (D&RG Class 125); tractive effort by Baldwin's compound formula; economy factor fuel × 0.78, water × 0.87; the 1907–09 simple rebuild (17×22, 136,850 lb, 27,022 lbf) is not modeled |
| White Pass No. 69 2-8-0 | 18 (1908) | L | 21×22 | 42 | 160 | – | 31,416 lbf (140 kN) | 134,360 lb (60.9 t) | 124,000 lb | 3.95 | 21.2 | 37 / 55 mph | 7.5 t coal, 4,000 gal |
| Heisler 2-truck, 36-ton | 18 (1908) | M | 2× 14¼×12 | 33 | 160 | 2.03:1 | 17,988 lbf (80 kN) | 72,000 lb (32.7 t) | = engine weight | 4.00 | 12.5 | 16 / 24 mph | geared; estimate from the 1899–1908 articles and the 1923 size list (36-8-33); gear ratio set by grip (decided 2026-12-05) |
| Heisler 2-truck, 42-ton | 18 (1908) | M | 2× 15½×12 | 33 | 160 | 2.00:1 | 20,967 lbf (93 kN) | 84,000 lb (38.1 t) | = engine weight | 4.01 | 14.5 | 17 / 24 mph | geared; estimate (42-8-33); gear ratio set by grip (decided 2026-12-05) |
| Heisler 2-truck, 50-ton | 18 (1908) | L | 2× 16¾×14 | 36 | 160 | 1.91:1 | 25,007 lbf (111 kN) | 100,000 lb (45.4 t) | = engine weight | 4.00 | 20.1 | 21 / 30 mph | geared; was the 48-ton row; cylinders, grate and tubes from the real 52-ton of 1907 (50-8-36); gear ratio set by grip (decided 2026-12-05) |
| H.K. Porter 0-4-2T (1908 line) | 18 (1908) | S | 7×12 | 24 | 160 | – | 3,332 lbf (15 kN) | 21,500 lb (9.8 t) | 16,500 lb | 4.95 | 4.2 | 39 / 57 mph | Porter 1908 catalogue row in full (prints 3,330 lbf); boiler and grate are refitted estimates |
| EBT Mikado No. 12 | 20 (1911) | L | 17×24 | 48 | 180 | – | 22,109 lbf (98 kN) | 112,000 lb (50.8 t) | 88,000 lb | 3.98 | 32.2 | 39 / 57 mph |  |
| Shay A, 13-ton | 20 (1911) | S | 2× 6×10 | 22 | 160 | 3.08:1 | 6,048 lbf (27 kN) | 28,200 lb (12.8 t) | = engine weight | 4.66 | 5.2 | 6.0 / 8.7 mph | geared; was the 15-ton row; Lima 1911 listing and 1921 catalogue |
| Shay B, 36-ton | 20 (1911) | M | 3× 10×10 | 29 | 180 | 2.05:1 | 14,315 lbf (64 kN) | 78,000 lb (35.4 t) | = engine weight | 5.45 | 13.5 | 14 / 20 mph | geared; Lima 1911 listing and 1921 catalogue (36-2) |
| Shay B, 42-ton | 20 (1911) | M | 3× 10×12 | 29.5 | 180 | 2.05:1 | 16,886 lbf (75 kN) | 87,000 lb (39.5 t) | = engine weight | 5.15 | 15.3 | 15 / 22 mph | geared; Lima 1911 listing and 1921 catalogue (42-2) |
| Bridgton & Saco River No. 7 | 21 (1913) | M | 12×16 | 35 | 180 | – | 10,072 lbf (45 kN) | 66,500 lb (30.2 t) | 38,000 lb | 3.77 | 12.7 | 43 / 62 mph | passenger; grate from the 46½ × 39¼ in firebox; museum figures; 3,000 lb coal, 1,000 gal |
| Sumpter Valley No. 18 (Baldwin 2-8-2) | 22 (1916) | L | 17×22 | 42 | 180 | – | 23,161 lbf (103 kN) | 126,000 lb (57.2 t) | 95,000 lb | 4.10 | 23 | 37 / 55 mph | 6.5 cords wood, 4,000 gal; weight and boiler from Baldwin's specification (Vol. 51 p. 360, via Locobase 12507; revised 2026-12-05, was 110,400 lb) |
| Tweetsie No. 12 (Baldwin 4-6-0) | 23 (1917) | M | 16×22 | 45 | 180 | – | 19,149 lbf (85 kN) | 98,800 lb (44.8 t) | 80,050 lb | 4.18 | 15.5 | 40 / 58 mph | mixed-use; cylinders per Wikipedia |
| Sumpter Valley No. 19 (Alco 2-8-2) | 24 (1920) | L | 19×20 | 44 | 170 | – | 23,711 lbf (105 kN) | 128,000 lb (58.1 t) | 100,000 lb | 4.22 | 25 | 43 / 63 mph | 100,000 lb on drivers sourced |
| Shay B, 50-ton | 25 (1921) | L | 3× 11×12 | 32 | 200 | 2.21:1 | 22,563 lbf (100 kN) | 105,200 lb (47.7 t) | = engine weight | 4.66 | 18.1 | 16 / 23 mph | geared; was the 48-ton row; Lima 1921 catalogue (50-2) |
| D&RGW K-28 2-8-2 | 26 (1923) | L | 18×22 | 44 | 200 | – | 27,540 lbf (123 kN) | 140,000 lb (63.5 t) | 112,000 lb | 4.07 | 30.2 | 39 / 57 mph | passenger; 112,000 lb on drivers as built (1923 roster); 156,000 lb later |
| Climax A, 18-ton | 27 (1924) | S | 2× 7¼×7 | 27 | 160 | 7.5:1 | 12,265 lbf (55 kN) | 36,000 lb (16.3 t) | = engine weight | 2.94 | 6.6 | 6.0 / 8.7 mph | geared; Climax 1924 catalogue; low gear 7.5:1 (Climax 1926 archive specs); replaces the 20-ton row with the 22-ton |
| Climax A, 22-ton | 27 (1924) | S | 2× 7½×7 | 27 | 160 | 7.5:1 | 13,125 lbf (58 kN) | 44,000 lb (20.0 t) | = engine weight | 3.35 | 7.9 | 6.0 / 8.7 mph | geared; Climax 1924 catalogue; low gear 7.5:1 (Climax 1926 archive specs) |
| Climax B, 35-ton | 27 (1924) | M | 2× 11×12 | 30 | 200 | 2.33:1 | 16,916 lbf (75 kN) | 70,000 lb (31.8 t) | = engine weight | 4.14 | 12.2 | 13 / 19 mph | geared; Climax 1924 catalogue; gear ratio is an estimate |
| Climax B, 40-ton | 27 (1924) | M | 2× 11¾×12 | 30 | 200 | 2.33:1 | 19,301 lbf (86 kN) | 80,000 lb (36.3 t) | = engine weight | 4.14 | 13.8 | 13 / 19 mph | geared; Climax 1924 catalogue; gear ratio is an estimate |
| Climax B, 45-ton | 27 (1924) | M | 2× 12×14 | 33 | 200 | 2.25:1 | 20,618 lbf (92 kN) | 90,000 lb (40.8 t) | = engine weight | 4.37 | 15.2 | 15 / 22 mph | geared; Climax 1924 catalogue; gear ratio is an estimate |
| D&RGW K-36 2-8-2 | 28 (1925) | XL | 20×24 | 44 | 195 | – | 36,164 lbf (161 kN) | 187,100 lb (84.9 t) | 143,800 lb | 3.98 | 40.3 | 36 / 52 mph |  |
| Lima Shay 70-3 (West Side Lumber Nos. 8–10) | 28 (1925) | XL | 3× 12×15 | 36 | 200 | 2.25:1 | 30,375 lbf (135 kN) | 158,200 lb (71.8 t) | = engine weight | 5.21 | 26.1 | 18 / 26 mph | geared; Lima catalogue S-4 (c. 1925), class 70-3; was the Pacific Coast Shay row; 3,000 gal, 5 tons coal or 2½ cords |
| Uintah Nos. 50/51 2-6-6-2T | 29 (1926) | XL | 4× 15×22 | 42 | 210 | – | 42,075 lbf (187 kN) | 246,000 lb (111.6 t) | 194,000 lb | 4.61 | 37 | 37 / 55 mph |  |
| D&RGW K-37 2-8-2 | 30 (1928) | XL | 20×24 | 44 | 200 | – | 37,091 lbf (165 kN) | 187,250 lb (84.9 t) | 148,250 lb | 4.00 | 47 | 36 / 52 mph | larger grate than the K-36 (rebuilt C-41 boiler) |

**55 engines, all as built (decided 2026-12-02; written 2026-12-03; 59 → 55 on 2026-12-05 with the Dunkirk / Gilbert lineup).** Figures come from builders' catalogues and as-built records where they exist; the rest are estimates and are labeled so in the notes. The year on a row is the year of the source its values come from. Narrow gauge only: engines with no narrow-gauge example were dropped (Climax C 60 and 70-ton, Heisler 3-truck 55 / 60 / 70-ton, Lima Shay Class C GC&E No. 1). **Climax A and Gilbert Class A use the low gear, 7.5:1** in the main table (decided 2026-12-03; 9:1 for part of 2026-12-05, back to 7.5:1 the same day on Climax's 1926 archive specs); its speed is its published low-gear 6 mph. **Heisler and Dunkirk gear ratios set by grip** (rated pull = 25% of weight on drivers; Heisler 2.1:1 decided 2026-12-03, set by grip 2026-12-05). **Speeds (decided 2026-12-03):** rod engines: practical = 1,100 ft/min piston speed, integrity = 1,600 ft/min. Geared engines: practical = the builder's speed limit as an engine-shaft speed (Lima's per-class Shay figures; other builders by size; Climax A on its published 6 mph), integrity = practical × 1.45 (placeholder). Rule in Mechanics (A2b). A Factor of adhesion below 4 on a geared engine means the pull is limited by adhesion (25% of weight on drivers), not by the cylinders. Weight on drivers: Glenbrook's is an estimate.

### Size classes and tags (decided 2026-11-28 and 2026-11-29; tags assigned 2026-12-06)
Collected here on 2026-12-03 from the Decision Log, which was the only place these rules were written down.
- **Size class is by engine weight alone:** S under 30 t, M 30–45 t, L 45–65 t, XL over 65 t (tenders not counted). Applied 2026-12-03 to the as-built weights: the **Heisler 50-ton (45.4 t) and the Shay B 50-ton (47.7 t) are L**, not M; the Climax C 50-ton three-truck (45.4 t) was already L. Their prices do not change (both burn wood), but their fuel conversion fee becomes the L fee.
- **Use tags** (the Service and Use columns of the [[03-Content/Locomotive Roster|Locomotive Roster]]: Freight, Passenger, Mixed; Mountain, Logging, Mining, Switcher, Commuter) are suggestions for how to use an engine, not a requirement.
- **Performance tag names:** Powerful, Tractive, Grippy (high adhesion), Slippery, Efficient, Strong-steamer, Shy-steamer, Fast, Slow, Nimble, Short range, Stable / Tippy. Light-axle and Heavy-axle are on hold. There is no Farm tag.
- **How they are applied:** to engines at either extreme of the spread in the relevant stat, with a cut-off of one standard deviation, so several engines can share a tag. Rod engines are compared with rod engines and geared with geared; geared engines count once per model family (sizes averaged; the tag then applies to every size). Normalized measures are compared across the roster; Tractive is compared within the size class. Geared engines are never Fast. Fast and Slow apply to rod engines within their size class, S and M only. Stable / Tippy within class for S, M and L (XL excluded). **Added 2026-12-06:** an engine must also be at least **5% from its group's average** (the small geared groups otherwise tagged differences of 2–3%); a group needs at least three entries.
- **Measures (decided 2026-12-06; Scripts/tags.py):**

| Tag | Measure | Tagged end |
|---|---|---|
| Powerful | horsepower per tonne of engine: Cole's maximum evaporation ÷ 27 lb per horsepower-hour ÷ engine weight | high |
| Tractive | rated tractive effort, within size class | high |
| Grippy / Slippery | factor of adhesion | high / low |
| Efficient | fuel burned per hour at typical pace ÷ the engine's yardstick train (kg per hour per tonne), **compared within fuel type** (coal with coal, wood with wood) as well as rod / geared | low |
| Strong-steamer / Shy-steamer | heating surface ÷ cylinder volume (the K-27 compound is left out: the ratio over all four cylinders understates its steaming) | high / low |
| Fast / Slow | speed holding the engine's **yardstick train** (70% of its 2% benchmark) on 1%, with air drag (full boiler output); no engine reaches its practical speed | high / low |
| Nimble | practicable curve radius (Curve limits) | low |
| Short range | hours between stops at typical pace with the carried shares (whichever of water and fuel runs out first) | low |
| Stable / Tippy | half the gauge (18 in) ÷ center-of-gravity height | high / low |

- **Notes:** Efficient follows the typical-pace burn used for endurance and fuel planning; in the full driving physics fuel follows the work done, so real gaps are smaller. The K-27 has no tag for now (user, 2026-12-06): its compound saving is outweighed by its boiler size against its train on the Efficient measure. The Climax A and Gilbert Class A are Strong-steamers partly because their 7.5:1 gearing goes with very small cylinders. The *Mountaineer* keeps **Short range** (about 0.75 h between stops; about 1.25 h with its auxiliary tender, still under the 1.3 h cut-off).

**Performance tags (assigned 2026-12-06):** nine engines have none (*Watauga*, DSP&P Cooke 2-6-0, C-18, K-27, SV No. 19, K-37 and the three Climax B).

| Engine | Size | Type | Tags |
|---|---|---|---|
| Porter 0-4-0ST, 6-ton (1874 line) | S | Rod | Efficient, Slow, Nimble, Stable |
| Bell's Gap No. 1 (Baldwin 0-6-0) | S | Rod | Grippy |
| *Eureka* (E&P No. 4, Baldwin 4-4-0) | S | Rod | Fast |
| NPC *Bully Boy* (Mason Bogie 0-6-6T) | S | Rod | Short range |
| Mason Bogie 2-6-6T, DSP&P No. 4 *San Juan* | S | Rod | Powerful, Nimble, Short range |
| Baldwin 8-20 D *Glenbrook* 2-6-0 | S | Rod | Grippy |
| D&RG *Mountaineer* (No. 13, Vulcan double Fairlie) | S | Rod | Grippy, Nimble, Short range |
| DSP&P No. 51 (Baldwin 2-8-0, C&S 191, B-4a) | S | Rod | Tractive |
| C&C *Candelaria* class 4-4-0 | S | Rod | Slippery |
| ET&WNC *Watauga* 2-6-0 | S | Rod | – |
| D&RG C-19 2-8-0 | M | Rod | Slippery |
| Brooks 2-6-0, Utah & Northern | S | Rod | Powerful |
| D&RG C-16 2-8-0 | S | Rod | Powerful, Tractive |
| ET&WNC *Unaka* 2-8-0 | S | Rod | Tractive |
| Dunkirk, 7-ton (four-wheel) | S | Geared | Powerful, Nimble, Short range |
| D&RG T-12 4-6-0 (Class 47) | S | Rod | Powerful, Tippy |
| Shay A, 10-ton | S | Geared | Grippy, Strong-steamer, Short range |
| Shay A, 18-ton | S | Geared | Grippy, Strong-steamer, Short range |
| C&C *Belleville* class 4-4-0 | S | Rod | Slippery |
| DSP&P Cooke 2-6-0 | S | Rod | – |
| Mason Bogie 2-4-4T, BRB&L No. 5 | S | Rod | Grippy, Fast, Nimble, Short range |
| *General Vallejo* 4-4-0 | S | Rod | Fast |
| Baldwin 10-26-E, Sumpter Valley | M | Rod | Slippery, Efficient, Shy-steamer |
| Gilbert Class A, 12-ton | S | Geared | Slippery, Strong-steamer, Short range |
| Gilbert Class A, 15-ton | S | Geared | Slippery, Strong-steamer, Short range |
| Maine 2-ft Forney 0-4-4T (SR No. 5 / WW&F No. 9) | S | Rod | Nimble, Short range, Stable |
| D&RG C-18 2-8-0 | M | Rod | – |
| Climax C, 50-ton three-truck (White Pass & Yukon No. 8) | L | Geared | Efficient |
| Brooks B-4F 2-8-0 (RGS 74) | M | Rod | Powerful, Tractive, Fast |
| RGS 20 4-6-0 (T-19) | M | Rod | Slow |
| D&RG K-27 2-8-2 (as built 1903, Vauclain compound) | L | Rod | – |
| White Pass No. 69 2-8-0 | L | Rod | Tractive, Efficient, Shy-steamer |
| Heisler 2-truck, 36-ton | M | Geared | Efficient, Shy-steamer |
| Heisler 2-truck, 42-ton | M | Geared | Efficient, Shy-steamer |
| Heisler 2-truck, 50-ton | L | Geared | Tractive, Efficient, Shy-steamer |
| H.K. Porter 0-4-2T (1908 line) | S | Rod | Grippy, Strong-steamer, Short range, Stable |
| EBT Mikado No. 12 | L | Rod | Stable |
| Shay A, 13-ton | S | Geared | Grippy, Strong-steamer, Short range |
| Shay B, 36-ton | M | Geared | Grippy |
| Shay B, 42-ton | M | Geared | Grippy |
| Bridgton & Saco River No. 7 | M | Rod | Nimble, Short range, Stable |
| Sumpter Valley No. 18 (Baldwin 2-8-2) | L | Rod | Strong-steamer |
| Tweetsie No. 12 (Baldwin 4-6-0) | M | Rod | Fast |
| Sumpter Valley No. 19 (Alco 2-8-2) | L | Rod | – |
| Shay B, 50-ton | L | Geared | Grippy |
| D&RGW K-28 2-8-2 | L | Rod | Efficient |
| Climax A, 18-ton | S | Geared | Tractive, Slippery, Strong-steamer |
| Climax A, 22-ton | S | Geared | Tractive, Slippery, Strong-steamer |
| Climax B, 35-ton | M | Geared | – |
| Climax B, 40-ton | M | Geared | – |
| Climax B, 45-ton | M | Geared | – |
| D&RGW K-36 2-8-2 | XL | Rod | Efficient |
| Lima Shay 70-3 (West Side Lumber Nos. 8–10) | XL | Geared | Grippy |
| Uintah Nos. 50/51 2-6-6-2T | XL | Rod | Tractive, Efficient, Short range |
| D&RGW K-37 2-8-2 | XL | Rod | – |


### Gearing options (decided 2026-12-05)
- **Shay A: standard or Lima's special gear set, chosen when buying** (same price; the store shows both sets of figures). The special set is a different pair of gears fitted at the factory, not a lever. Lima kept the engine speed the same with either set, so top speed rises and pull falls by the ratio (Working Record/Sources/lima_shay_speed_limits.md; Lima's own special-gear limits are 7, 7 and 10 mph).

| Shay A | Standard ratio | Special ratio | Pull, standard → special | Practical / integrity speed, standard → special | 2% hauling at 5 mph, standard → special |
|---|---|---|---|---|---|
| 10-ton | 3.08:1 | 2.46:1 | 3,465 → 2,768 lbf | 5.4 / 7.9 → 6.8 / 9.9 mph | 47 → 38 t |
| 13-ton | 3.08:1 | 2.46:1 | 6,048 → 4,831 lbf | 6.0 / 8.7 → 7.5 / 10.9 mph | 81 → 67 t |
| 18-ton | 3.07:1 | 2.17:1 | 8,331 → 5,889 lbf | 7.2 / 10 → 10.2 / 14.7 mph | 109 → 81 t |

- **Climax A and Gilbert Class A: two-speed gearbox with a low / high lever in the cab** (the real Class A's two-speed gearbox: two gears of different size always in mesh, a clutch between them moved by a handle, Scott's patent No. 488,484 of 1892; some pole-road Class A engines were single speed). **Low 7.5:1** (6 mph, the figures in the main table) and **high 3.125:1** (about 14 mph) **(revised 2026-12-05)**: Climax's archive specifications of 1926 for the 12 and 15-ton (via Carl Wassink, Railway Preservation News, 2020): gearbox high 1:1 (25:25), low 15:36, axle gears 16:50 (3.125:1); overall 7.5:1 and 3.125:1. The 18 and 22-ton take the same ratios (assumed; their gears are not given). Agrees with Engineering News 1897 ("about 8:1 and 3:1, about 15 mph"). Replaces the Climax history site's 9:1 / 4.5:1 (no cited source), used for part of 2026-12-05. High-gear speed is the low-gear 6 mph × 7.5 ÷ 3.125 (Sources/climax_a_gears.md). **Shifting only when stopped** (assumption: no source describes the shift; the patent's clutch has no synchronizer, so it could only engage with steam off and the engine stopped or nearly so; the history site says "shifted at will by the engineer in the cab"; revisit in playtesting).

| High gear 3.125:1 | Pull | Practical / integrity speed | 2% hauling at 5 mph |
|---|---|---|---|
| Gilbert Class A 12-ton | 4,266 lbf | 14 / 21 mph | 65 t |
| Gilbert Class A 15-ton | 4,947 lbf | 14 / 21 mph | 74 t |
| Climax A 18-ton | 5,110 lbf | 14 / 21 mph | 73 t |
| Climax A 22-ton | 5,469 lbf | 14 / 21 mph | 75 t |

- **Dunkirk 7-ton: single speed** (decided 2026-12-05).

### Geared engine working speeds (user-sourced; reference only)
⚠ **Mostly unsourced (user, 2026-12-03):** these were gathered before the book sources and are kept as history only; only the 70-3 figure, the Heisler trade articles and the Climax A gears have a named source. Geared speeds now come from Lima's per-class figures (Mechanics A2b). **Since 2026-12-03 these are no longer speed caps.** The figures stay as a record of how the real engines were worked; with a train on a grade the calculated speeds fall to about these values by themselves.

| Model | Top speed | Typical operating speed | Notes |
|---|---|---|---|
| Shay Class A | 14 mph | 8–12 mph | source range 12–15 mph |
| Shay Class B | 16 mph | 10–14 mph | source range 15–18 mph; sustained running above 15 mph wears line shaft and pistons |
| Lima Shay 70-3 (West Side Lumber) | 18 mph | 12–15 mph | factory-rated 17.8 mph on 36" wheels |
| Climax Class A | 14 mph | 8–12 mph | low gear 7.5:1 modeled (decided 2026-12-03); Engineering News (1897) gives two gears, about 8:1 and 3:1 |
| Climax Class B | 14 mph | 7–10 mph | source range 12–15 mph; rough riding above 8–10 mph |
| Climax Class C | 15 mph | 8–12 mph | 2.25:1 kept; Climax also offered 2.19:1 and 2.56:1 (~12 mph) |
| Heisler 2-truck | 22 mph | 12–16 mph | source range 20–25 mph; single-stage bevel gearing; trade articles of 1899–1908 give 8–12 mph working and about 15 mph running empty |
| Dunkirk | 12 mph | 6–10 mph | source range 10–15 mph |
| Gilbert | 12 mph | 6–10 mph | source range 10–15 mph |

### Boiler detail for Cole's method (user-sourced)
**Estimate** = a geometric split chosen to match the total already in the dimensions table (no builder's sheet online). **Fitted estimate (decided method)** = tube length = 6.31 ft + 0.0046 ft per sq ft of total heating surface; firebox share = 0.257 − 0.0246 × ln(total); 1¾" tubes under 1,100 sq ft total, 2" above; tube count rounded to whole tubes; fitted to the verified engines; superheated engines estimated as plain tubes. ⚠ = open issue.

| Engine | Firebox heating surface | Tube heating surface | Tubes (count × outside diameter × length) | Source / flags |
|---|---|---|---|---|
| D&RG K-27 (as built) | 106 sq ft | 2,027 sq ft | 268 × 2" × 14' 5½" | tube area checks out; assumed unchanged by the 1907–09 conversion (unconfirmed) |
| EBT No. 12 | 110 sq ft | 1,576 sq ft | 196 × 2" × 15' 4" | tube area checks out |
| B&SR No. 7 | 56 sq ft | 515 sq ft | 130 × 1¾" × 8' 8" | Locobase; tube area checks out |
| D&RG C-16 (Baldwin) | 88 sq ft | 764 sq ft | 149 × 2" × 9' 9½" | Loco-Info (852 sq ft total); tube area checks out |
| BRB&L No. 5 | 68 sq ft | 608 sq ft | 135 × 1¾" × 9' 10" | 676 sq ft total and 9' 10" tubes per Locobase (citing Bruce 1952); split, count and diameter are estimates matching that total |
| Maine Forney (SR No. 5 / WW&F No. 9) | ~38 sq ft | ~277 sq ft | ~82 × 1¾" × ~7' 4" | ~315 sq ft total per Maine 2-foot reference works (Crittenden; Jones), not checked online; ⚠ tubes shorter than the 8 ft start of Cole's table |
| *Glenbrook* | 48 sq ft | 427 sq ft | 92 × 2" × 8' 10½" | estimate (475 total); 157.6 sq ft figure was a transcription error |
| Bell's Gap No. 1 | 40 sq ft | 301 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (341 total) |
| Brooks U&N 2-6-0 | 65 sq ft | 595 sq ft | 136 × 1¾" × 9' 6½" | estimate (660 total) |
| D&RG T-12 | 76 sq ft | 785 sq ft | 158 × 1¾" × 10' 10" | user-sourced; total 861 (table 865) |
| DSP&P Cooke 2-6-0 | 64 sq ft | 636 sq ft | 146 × 1¾" × 9' 6" | user-sourced; total 700 (table ~715) |
| Brooks B-4F | 130 sq ft | 1,159 sq ft | 221 × 2" × 10' 1⅛" | Brooks 1899 catalogue p. 111 (1,289 total); replaces the user-sourced 89 + 945 |
| D&RGW K-28 | 102 sq ft | 1,498 sq ft (tubes + flues) | 137 × 2" × 14' 6"; flues 22 × 5⅜" × 14' 6" | user-sourced; total 1,600 (matches) |
| D&RGW K-36 | 145 sq ft | 1,973 sq ft (tubes + flues) | 165 × 2" × 16' 0"; flues 30 × 5⅜" × 16' 0" | user-sourced; total 2,118 (matches); ⚠ tube and flue sizes give ~2,058 sq ft, 4% over |
| D&RGW K-37 | 249 sq ft | 1,853 sq ft (tubes + flues) | 156 × 2" × 15' 0"; flues 28 × 5⅜" × 15' 0" | user-sourced; total 2,102 (table 2,160); firebox includes the C-41 boiler's combustion chamber and arch tubes |
| ET&WNC *Watauga* | 53 sq ft | 587 sq ft | 154 × 1¾" × 8' 6¼" | Locobase 11782 (640 total) |
| D&RG C-19 | 81.2 sq ft | 845.8 sq ft | – | Loco-Info (927 total); tube count, diameter and length missing |
| Tweetsie No. 12 | 116 sq ft | 1,187 sq ft | 188 × 2" × 12' 1½" | Locobase 4893 (1,303 total) |
| White Pass No. 69 | 100 sq ft | 1,576 sq ft | 224 × 2" × 13' 5" | as built (1,676 total) |
| Uintah Nos. 50/51 | 125 sq ft | 1,975 sq ft (tubes + flues) | 146 × 2" × 18' 0"; flues 24 × 5⅜" × 18' 0" | Locobase / Loco-Info (2,100 total) |
| DSP&P No. 4 *San Juan* | 76 sq ft | 504 sq ft | 98 × 2" × 9' 10" | Class DH1 tubes (Locobase 16514); firebox borrowed from sister Class DL1 (Locobase 16515); ~580 total |
| D&RG C-19 (tube sizes) | – | – | 174 × 1¾" × 10' 7" | fitted estimate for the tube sizes; split above is Loco-Info |
| D&RG *Mountaineer* | 76 sq ft | 754 sq ft | 199 × 1¾" × 8' 3" (two barrels; length per barrel, count for both) | fitted estimate (830) |
| Porter 0-4-0ST, 6-ton | 17.6 sq ft | 114 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (132 total, was 165) |
| NPC *Bully Boy* | 58 sq ft | 522 sq ft | 127 × 1¾" × 9' 0" | fitted estimate (580) |
| DSP&P No. 51 | 73 sq ft | 724 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (797 total) |
| C&C *Candelaria* / *Belleville* | 65 sq ft | 565 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (630 total) |
| H.K. Porter 0-4-2T | 30 sq ft | 203 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (233 total, was 195) |
| ET&WNC *Unaka* | 65 sq ft | 634 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (699 total) |
| *Eureka* | 49 sq ft | 430 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (479 total) |
| *General Vallejo* | 50 sq ft | 427 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (477 total) |
| Shay A 10 / 13 / 18-ton | 27 / 32 / 46 sq ft | 188 / 236 / 382 sq ft | 56 × 1¾" × 7' 4" / – / – | fitted estimate (10-ton, 215 total); 13 and 18-ton refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (268 / 428 total) |
| Climax A 18 / 22-ton | 42 / 47 sq ft | 312 / 382 sq ft | – / – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (354 / 429 total) |
| Dunkirk 7-ton | 20.5 sq ft | 133 sq ft | – | estimate (2026-12-05): the 1874 Porter 0-4-0ST's boiler scaled by engine weight (153 total) |
| Gilbert Class A 12 / 15-ton | 28 / 35 sq ft | 208 / 260 sq ft | – / 74 × 1¾" × 7' 8" | 15-ton: the former Climax A 15-ton fitted estimate (295 total); 12-ton scaled from it by engine weight (2026-12-05; 236 total) |
| SV Baldwin 10-26-E | 80 sq ft | 809 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (889 total) |
| D&RG C-18 | 88 sq ft | 932 sq ft | 185 × 1¾" × 11' 0" | fitted estimate (1,020) |
| RGS 20 | 86 sq ft | 899 sq ft | 181 × 1¾" × 10' 10" | fitted estimate (985) |
| Shay B 36 / 42 / 50-ton | 72 / 78 / 90 sq ft | 676 / 766 / 918 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (748 / 844 / 1,008 total) |
| Climax B 35 / 40 / 45-ton | 65 / 72 / 78 sq ft | 600 / 698 / 787 sq ft | 140 / 155 / 168 × 1¾" × 9' 4" / 9' 10" / 10' 3" | fitted estimate (665 / 770 / 865) |
| Heisler 2-truck 36 / 42 / 50-ton | 66 / 74 / 84 sq ft | 614 / 721 / 815 sq ft | 142 × 1¾" × 9' 5" / 157 × 1¾" × 10' 0" / 173 × 2" × 9' 0" | fitted estimate (36 and 42-ton, 680 / 795 total); 50-ton tubes from the real 52-ton of 1907 (firebox 49 × 59 in; firebox surface is an estimate) |
| SV No. 18 | 111 sq ft | 1,783 sq ft | 214 × 2" × 16' 0" | Baldwin specification via Locobase 12507 (1,894 total; not superheated as built; revised 2026-12-05, was a 1,480 fitted estimate) |
| SV No. 19 | 122 sq ft | 1,498 sq ft | 208 × 2" × 13' 9" | fitted estimate (1,620) |
| Climax C, 50-ton three-truck | 82 sq ft | 864 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (946 total; the old 55-ton grate was taken as 18.5 sq ft) |
| Lima Shay 70-3 (West Side Lumber) | 117 sq ft | 1,379 sq ft | – | refitted estimate (2026-12-02): the old fitted boiler scaled by new ÷ old engine weight (1,496 total); superheated in reality |

### Boiler burst thresholds (calculated 2026-12-06)

Speed change of a **front-end hit** (mph) that bursts each boiler, by its Durability Units (Mechanics C1, boiler explosion rule). Method (Working Record/Scripts/boiler_surge.py): the water surges forward when the engine is stopped suddenly, surge pressure = water density (880 kg/m³ at working temperature) × peak deceleration × water length (the tube length); the boiler bursts when working pressure + surge ≥ margin × working pressure, margin = 1 + 3k, k = DU ÷ 75 (at most 1). Peak deceleration = 2.48 × speed change² ÷ (2 × crush distance), the 2.48 calibrated so a Crash at Crush 4-4-0 (Baldwin class 28 C size, 35 tons; 140 psi and 10½ ft tubes estimated from its Brooks and Baldwin neighbors) at **40 DU** bursts at **45 mph** (user, 2026-12-06). Table at 3 ft of crush; in play the hit's own stopping distance is used, and a hit elsewhere on the engine gives the boiler its falloff share (Mechanics C3). Tube lengths marked fitted use this note's fitted rule (6.31 ft + 0.0046 ft per sq ft of total heating surface).

| Engine | Boiler psi | Tube length (ft) | Healthy, 75–100 DU (4×) | 50 DU (3×) | 40 DU (2.6×) | 25 DU, warning zone (2×) |
|---|---|---|---|---|---|---|
| Porter 0-4-0ST, 6-ton | 120 | 6.9 (fitted) | 70 | 57 | 51 | 41 |
| Bell's Gap No. 1 | 125 | 7.9 (fitted) | 67 | 55 | 49 | 39 |
| Eureka | 120 | 8.5 (fitted) | 63 | 52 | 46 | 37 |
| Bully Boy | 135 | 9.0 | 65 | 53 | 48 | 38 |
| San Juan | 140 | 9.8 | 64 | 52 | 47 | 37 |
| Glenbrook | 130 | 8.9 | 65 | 53 | 47 | 37 |
| Mountaineer (two barrels) | 140 | 8.2 | 70 | 57 | 51 | 40 |
| DSP&P No. 51 | 130 | 10.0 (fitted) | 61 | 50 | 44 | 35 |
| Candelaria | 135 | 9.2 (fitted) | 65 | 53 | 47 | 37 |
| Watauga | 130 | 8.5 | 66 | 54 | 48 | 38 |
| C-19 | 145 | 10.6 | 62 | 51 | 46 | 36 |
| Brooks U&N 2-6-0 | 140 | 9.5 | 65 | 53 | 47 | 37 |
| C-16 | 130 | 9.8 | 61 | 50 | 45 | 35 |
| Unaka | 150 | 9.5 (fitted) | 67 | 55 | 49 | 39 |
| Dunkirk 7-ton | 120 | 7.0 (fitted) | 70 | 57 | 51 | 40 |
| T-12 | 140 | 10.8 | 61 | 50 | 44 | 35 |
| Shay A 10-ton | 150 | 7.3 | 76 | 62 | 56 | 44 |
| Shay A 18-ton | 160 | 8.3 (fitted) | 74 | 61 | 54 | 43 |
| Belleville | 135 | 9.2 (fitted) | 65 | 53 | 47 | 37 |
| DSP&P Cooke 2-6-0 | 145 | 9.5 | 66 | 54 | 48 | 38 |
| BRB&L No. 5 | 140 | 9.8 | 64 | 52 | 47 | 37 |
| General Vallejo | 125 | 8.5 (fitted) | 65 | 53 | 47 | 37 |
| SV Baldwin 10-26-E | 150 | 10.4 (fitted) | 64 | 52 | 47 | 37 |
| Gilbert A 12-ton | 160 | 7.4 (fitted) | 78 | 64 | 57 | 45 |
| Gilbert A 15-ton | 160 | 7.7 | 77 | 63 | 56 | 45 |
| Maine Forney | 140 | 7.3 | 74 | 60 | 54 | 43 |
| C-18 | 145 | 11.0 | 61 | 50 | 45 | 35 |
| Climax C 50-ton three-truck | 200 | 10.7 (fitted) | 73 | 60 | 53 | 42 |
| Brooks B-4F | 180 | 10.1 | 71 | 58 | 52 | 41 |
| RGS 20 | 180 | 10.8 | 69 | 56 | 50 | 40 |
| K-27 | 200 | 14.5 | 63 | 51 | 46 | 36 |
| White Pass No. 69 | 160 | 13.4 | 58 | 48 | 43 | 34 |
| Heisler 36-ton | 160 | 9.4 | 70 | 57 | 51 | 40 |
| Heisler 42-ton | 160 | 10.0 | 68 | 55 | 49 | 39 |
| Heisler 50-ton | 160 | 9.0 | 71 | 58 | 52 | 41 |
| Porter 0-4-2T | 160 | 7.4 (fitted) | 79 | 64 | 57 | 45 |
| EBT No. 12 | 180 | 15.3 | 58 | 47 | 42 | 33 |
| Shay A 13-ton | 160 | 7.5 (fitted) | 78 | 63 | 57 | 45 |
| Shay B 36-ton | 180 | 9.8 (fitted) | 73 | 59 | 53 | 42 |
| Shay B 42-ton | 180 | 10.2 (fitted) | 71 | 58 | 52 | 41 |
| B&SR No. 7 | 180 | 8.7 | 77 | 63 | 56 | 44 |
| SV No. 18 | 180 | 16.0 | 57 | 46 | 41 | 33 |
| Tweetsie No. 12 | 180 | 12.1 | 65 | 53 | 47 | 38 |
| SV No. 19 | 170 | 13.8 | 59 | 48 | 43 | 34 |
| Shay B 50-ton | 200 | 10.9 (fitted) | 72 | 59 | 53 | 42 |
| K-28 | 200 | 14.5 | 63 | 51 | 46 | 36 |
| Climax A 18-ton | 160 | 7.9 (fitted) | 76 | 62 | 55 | 44 |
| Climax A 22-ton | 160 | 8.3 (fitted) | 74 | 61 | 54 | 43 |
| Climax B 35-ton | 200 | 9.3 | 78 | 64 | 57 | 45 |
| Climax B 40-ton | 200 | 9.8 | 76 | 62 | 56 | 44 |
| Climax B 45-ton | 200 | 10.2 | 75 | 61 | 54 | 43 |
| K-36 | 195 | 16.0 | 59 | 48 | 43 | 34 |
| Lima Shay 70-3 | 200 | 13.2 (fitted) | 66 | 54 | 48 | 38 |
| Uintah 50/51 | 210 | 18.0 | 58 | 47 | 42 | 33 |
| K-37 | 200 | 15.0 | 62 | 50 | 45 | 36 |

Range: healthy boilers 57–79 mph, warning zone 33–45 mph. Long, lower-pressure boilers burst soonest (SV No. 18, EBT No. 12, Uintah, White Pass No. 69); short, high-pressure geared engines last (Climax B, Gilbert, Porter 0-4-2T). The surge model is a simplification (a real boiler front also crushes and tears tubes); the calibration carries that.

### Boiler water (estimated 2026-12-06)

Water held **inside** each boiler, separate from the tender or tank water in the capacity figures. Rule: about **1.4 US gal per sq ft of total heating surface**, anchored on D&RGW No. 491 (K-37 class; a Colorado State Register nomination gives about 3,000 gal in operation; 2,102 sq ft of firebox and tubes); a geometric check on the Porter 6-ton (about 150 gal) agrees with the rule's 185. Rounded to 10 gal (exact halves round up, decided 2026-12-09). **The total heating surface used is the firebox and tube figures of "Boiler detail" added together (decided 2026-12-09)**, as in "Engine derived values"; for the T-12, the DSP&P Cooke 2-6-0 and the K-37 that is 861, 700 and 2,102 sq ft, not the 865, ~715 and 2,160 shown in "Engine dimensions". Used for explosion violence and as the **reserve** the steam model draws on once the tender or tank runs dry (Mechanics A3); it does not change the decided water endurance, which is the tender's or tank's. **Above the crown sheet (estimated 2026-12-06):** the automatic injector holds the level at **6 in above the crown** (Baker, *Locomotive Firing*, sec. 74: about six inches) while the tender or tank has water; once it runs dry the level falls by the water used ÷ the engine's gallons per inch; the **glass reads empty at 3 in** (49 CFR 230.51: lowest glass reading at least 3 in above the crown) and the **crown heats below 0 in** (Mechanics A3). Gallons per inch (Working Record/Scripts/crown_reserve.py): the boiler water treated as a barrel 1.5 × the tube length (tubes plus firebox) holding 0.43 D² of water per foot (the circle filled to ¾ D, less the tubes), so D is worked out from the water; the water surface at crown height is 0.87 D wide. Derived diameters run 28 in (Porter 6-ton) to 79 in (K-27). At full steam with no feed (rough Cole rate) the glass empties in about 5 minutes (4.5–10) and the crown is bare in about 10 (9–19); smaller engines last longer. The minutes are not stored: they follow from the steam model's water use.

| Engine | Total heating surface (sq ft) | Boiler water (gal) | Gal per inch at the crown | Above the crown, 6 in (gal) |
|---|---|---|---|---|
| Bell's Gap No. 1 | ~341 | 480 | 23 | 137 |
| Porter 0-4-0ST, 6-ton | ~132 | 180 | 13 | 78 |
| *Glenbrook* | 475 | 670 | 29 | 171 |
| Bully Boy | ~580 | 810 | 32 | 190 |
| DSP&P 51 (Baldwin 2-8-0) | ~797 | 1,120 | 39 | 235 |
| C&C *Candelaria* | ~630 | 880 | 33 | 200 |
| *Watauga* | 640 | 900 | 32 | 195 |
| Shay A, 10-ton | ~215 | 300 | 17 | 104 |
| Shay A, 13-ton | ~268 | 380 | 20 | 119 |
| Shay A, 18-ton | ~428 | 600 | 26 | 157 |
| D&RG C-19 | 927 | 1,300 | 43 | 261 |
| Brooks U&N 2-6-0 | ~660 | 920 | 35 | 208 |
| D&RG C-16 | 852 | 1,190 | 40 | 240 |
| C&C *Belleville* | ~630 | 880 | 33 | 200 |
| Porter 0-4-2T | ~233 | 330 | 18 | 110 |
| *Unaka* | ~699 | 980 | 36 | 215 |
| Dunkirk, 7-ton | ~153 | 210 | 14 | 85 |
| Shay B, 36-ton | ~748 | 1,050 | 37 | 225 |
| Shay B, 42-ton | ~844 | 1,180 | 41 | 244 |
| Shay B, 50-ton | ~1,008 | 1,410 | 46 | 276 |
| Climax A, 18-ton | ~354 | 500 | 23 | 140 |
| Climax A, 22-ton | ~429 | 600 | 26 | 157 |
| SV Baldwin 10-26-E | ~889 | 1,240 | 42 | 252 |
| Gilbert Class A, 12-ton | ~236 | 330 | 18 | 110 |
| Gilbert Class A, 15-ton | ~295 | 410 | 21 | 125 |
| Heisler 2-truck, 36-ton | ~680 | 950 | 35 | 210 |
| Heisler 2-truck, 42-ton | ~795 | 1,110 | 39 | 234 |
| Heisler 2-truck, 50-ton | ~899 | 1,260 | 39 | 237 |
| Climax B, 35-ton | ~665 | 930 | 35 | 207 |
| Climax B, 40-ton | ~770 | 1,080 | 38 | 229 |
| Climax B, 45-ton | ~865 | 1,210 | 41 | 247 |
| D&RG C-18 | 1,020 | 1,430 | 46 | 279 |
| Climax C, 50-ton three-truck | ~946 | 1,320 | 44 | 264 |
| Brooks B-4F (RGS 74) | 1,289 | 1,800 | 50 | 300 |
| D&RG K-27 | 2,133 | 2,990 | 77 | 462 |
| White Pass No. 69 | 1,676 | 2,350 | 66 | 395 |
| EBT No. 12 | 1,686 | 2,360 | 70 | 423 |
| SV No. 18 | 1,894 | 2,650 | 76 | 458 |
| SV No. 19 | ~1,620 | 2,270 | 65 | 393 |
| D&RGW K-36 | 2,118 | 2,970 | 81 | 484 |
| Uintah Nos. 50/51 | 2,100 | 2,940 | 85 | 511 |
| D&RGW K-37 | 2,102 | 2,940 | 78 | 467 |
| Lima Shay 70-3 (West Side Lumber) | ~1,496 | 2,090 | 61 | 369 |
| D&RG *Mountaineer* | 830 | 1,160 | 51 | 307 |
| D&RG T-12 | 861 | 1,210 | 42 | 254 |
| BRB&L No. 5 Mason Bogie | 676 | 950 | 36 | 215 |
| Maine Forney 0-4-4T | ~315 | 440 | 21 | 126 |
| B&SR No. 7 | 571 | 800 | 31 | 185 |
| D&RGW K-28 | 1,600 | 2,240 | 67 | 400 |
| *Eureka* | ~479 | 670 | 28 | 168 |
| *General Vallejo* | ~477 | 670 | 28 | 168 |
| DSP&P Cooke 2-6-0 | 700 | 980 | 36 | 214 |
| RGS 20 | ~985 | 1,380 | 45 | 272 |
| Tweetsie No. 12 | 1,303 | 1,820 | 55 | 330 |
| DSP&P No. 4 *San Juan* | ~580 | 810 | 33 | 198 |

### Cole's method (decided) and constants
**Cole's method (decided)** sets each engine's boiler output and its pull at speed. Superheaters are left for later (every engine treated as saturated). Tubes shorter than 8 ft use the 8 ft rate.

**Checked against the ALCo *Locomotive Hand-Book* (1917), which reprints Cole's ratios** (OCR scan via Forgotten Books; some digits garbled):
- **Firebox and combustion chamber evaporation:** 55 lb of water per sq ft per hour. ✓ matches.
- **Steam per indicated horsepower-hour:** saturated 27.0 lb, superheated 20.8 lb. ✓ matches. (Coal per horsepower-hour: saturated 4.00 lb, superheated 3.25 lb.) Lipetz (1933) gives Cole's saturated figure as 28.0 lb; the handbook's 27.0 is used.
- **Machine friction:** 25 lb per ton of weight on drivers at all speeds, **with track resistance included**. ✓ matches (rechecked 2026-12-03 against the handbook page: "tests show … constant at all speeds", Table 12).
- **Past the end of the table** (1,600 ft/min) and above 1,000 ft/min generally, the game uses the smooth form speed factor = 456.5 ÷ piston speed − 0.0444, then Diamond's fade (Mechanics A2b, Power at speed).
- **Tubes:** base rate 10 lb, adjusted for tube length and spacing (the handbook's Table 28). ⚠ The table below is user-sourced and unverified (decided 2026-11-29: used as is for now): the handbook's worked example gives 8.32 lb for 2" tubes 20 ft long, against 8.50 below.
- **Speed factors:** the handbook's Table 14 is below (checked against a clean copy, 2026-12-03) and replaces the earlier user-sourced table. Factor = share of rated tractive effort (0.85 × pressure × bore² × stroke ÷ drivers; 0.75 × pressure on geared engines); full rated pull up to 250 ft/min. It runs to 1,600 ft/min, Baldwin's maximum piston speed.
- **Boiler limit:** tractive effort = 375 × horsepower ÷ mph; actual pull is the lesser of this and the speed-factor curve.

**Tube evaporation (lb per sq ft per hour; ⚠ unverified)**

| Tube length | 1¾" | 2" | 2¼" |
|---|---|---|---|
| 8 ft | 12.20 | 13.00 | 13.75 |
| 9 ft | 11.65 | 12.45 | 13.20 |
| 10 ft | 11.15 | 11.95 | 12.70 |
| 11 ft | 10.70 | 11.50 | 12.25 |
| 12 ft | 10.25 | 11.05 | 11.80 |
| 13 ft | 9.85 | 10.65 | 11.40 |
| 14 ft | 9.50 | 10.25 | 11.00 |
| 15 ft | 9.15 | 9.90 | 10.65 |
| 16 ft | 8.85 | 9.55 | 10.30 |
| 18 ft | 8.30 | 9.00 | 9.70 |
| 20 ft | 7.80 | 8.50 | 9.15 |

**Speed factors (ALCo Locomotive Hand-Book 1917, Table 14, p. 24; checked against a clean copy of the book on 2026-12-03)** Factor = share of rated tractive effort; "% of maximum horsepower" is the handbook's own column (saturated horsepower peaks at 700–1,000 ft/min). The handbook skips 825, 875 and 925 ft/min; interpolate between rows.

| Piston speed (ft/min) | Saturated factor | Saturated, % of maximum horsepower | Superheated factor | Superheated, % of maximum horsepower |
|---|---|---|---|---|
| 0–250 | 1.000 | 60.4 | 1.000 | 55.6 |
| 275 | .976 | 65.1 | .976 | 60.3 |
| 300 | .954 | 69.1 | .954 | 64.3 |
| 325 | .932 | 73.5 | .932 | 68.0 |
| 350 | .908 | 77.2 | .908 | 71.3 |
| 375 | .886 | 80.7 | .886 | 74.5 |
| 400 | .863 | 83.7 | .863 | 77.6 |
| 425 | .840 | 86.4 | .840 | 79.8 |
| 450 | .817 | 89.0 | .817 | 82.3 |
| 475 | .795 | 91.4 | .795 | 84.4 |
| 500 | .772 | 93.5 | .772 | 86.8 |
| 525 | .750 | 95.3 | .750 | 88.0 |
| 550 | .727 | 96.8 | .727 | 89.5 |
| 575 | .704 | 98.0 | .704 | 90.8 |
| 600 | .680 | 98.7 | .682 | 92.0 |
| 625 | .660 | 99.3 | .664 | 92.8 |
| 650 | .636 | 99.7 | .643 | 93.6 |
| 675 | .614 | 99.9 | .624 | 94.4 |
| 700 | .590 | 100.0 | .605 | 95.2 |
| 725 | .570 | 100.0 | .588 | 95.8 |
| 750 | .550 | 100.0 | .572 | 96.3 |
| 775 | .530 | 100.0 | .558 | 96.9 |
| 800 | .517 | 100.0 | .542 | 97.5 |
| 850 | .487 | 100.0 | .515 | 98.3 |
| 900 | .460 | 100.0 | .490 | 99.3 |
| 950 | .435 | 100.0 | .467 | 99.7 |
| 1,000 | .412 | 100.0 | .445 | 100.0 |
| 1,100 | .372 | 99.0 | .405 | 100.0 |
| 1,200 | .337 | 97.8 | .371 | 100.0 |
| 1,300 | .307 | 96.8 | .342 | 100.0 |
| 1,400 | .283 | 95.7 | .318 | 100.0 |
| 1,500 | .261 | 94.7 | .297 | 100.0 |
| 1,600 | .241 | 93.5 | .278 | 100.0 |

**Corrected 2026-12-03 from the clean copy:** the old scan-based table had the 625 row carrying the 650 figures and the rows from 775 to 950 shifted by one (e.g. .487, which belongs to 850, was listed at 800); rows 375, 400, 600, 650, 725, 850, 900 and 1,400 were missing. The benchmark scripts had skipped the doubtful rows and interpolated, so the published benchmarks change by at most 1 t (Shay A 18-ton on 1%) and speeds with a train by at most 0.5 mph. Source: Working Record/Sources/alco_1917_table14.md.

### Engine derived values (calculated)
Worked out from the stats and dimensions above; nothing here is researched. **Axle load** = weight ÷ axles (tenders not included). **Cylinder volume** = one stroke of every cylinder; **steam per driver turn** = cylinder volume × 2 (double-acting) × gear ratio, which sets live steam demand. **Heating surface ÷ grate** is boiler size against fire size: with grate-sized fireboxes, higher means a full firebox burns down faster (not used as a fuel-efficiency factor; Cole's method uses a fixed 6.75 kg of water per kg of coal). **Heating surface ÷ cylinder volume** is a boiler-to-cylinder ratio (higher = the boiler keeps up more easily; lower = powerful but runs out of steam sooner). **Heating surface here is the firebox and tube figures of "Boiler detail" added together, before rounding (decided 2026-12-09):** the sourced or estimated parts are the basis, not the total shown in "Engine dimensions". That total is a rounded copy for the estimates, and for the T-12, the DSP&P Cooke 2-6-0 and the K-37 it differs and its origin is not recorded (865, ~715 and 2,160 against 861, 700 and 2,102).

| Engine | Axles (total / driving) | Axle load, average | Axle load, drivers | Cylinder volume (cu ft) | Steam per driver turn (cu ft) | Heating surface ÷ grate | Heating surface ÷ cylinder volume |
|---|---|---|---|---|---|---|---|
| Porter 0-4-0ST, 6-ton (1874 line) | 2 / 2 | 2.7 t | 2.7 t | 0.53 | 1.07 | 51 | 246 |
| Bell's Gap No. 1 (Baldwin 0-6-0) | 3 / 3 | 5.0 t | 5.0 t | 1.76 | 3.52 | 52 | 194 |
| *Eureka* (E&P No. 4, Baldwin 4-4-0) | 4 / 2 | 4.4 t | 5.9 t | 2.09 | 4.19 | 66 | 229 |
| NPC *Bully Boy* (Mason Bogie 0-6-6T) | 6 / 3 | 3.5 t | 5.9 t | 2.46 | 4.92 | 64 | 236 |
| Mason Bogie 2-6-6T, DSP&P No. 4 *San Juan* | 7 / 3 | 2.8 t | 5.6 t | 2.09 | 4.19 | 59 | 277 |
| Baldwin 8-20 D *Glenbrook* 2-6-0 | 4 / 3 | 5.9 t | 6.4 t | 2.46 | 4.92 | 63 | 193 |
| D&RG *Mountaineer* (No. 13, Vulcan double Fairlie) | 4 / 4 | 7.0 t | 7.0 t | 3.27 | 6.54 | 75 | 254 |
| DSP&P No. 51 (Baldwin 2-8-0, C&S 191, B-4a) | 5 / 4 | 5.1 t | 5.4 t | 3.68 | 7.36 | 60 | 217 |
| C&C *Candelaria* class 4-4-0 | 4 / 2 | 5.4 t | 7.3 t | 3.21 | 6.41 | 62 | 196 |
| ET&WNC *Watauga* 2-6-0 | 4 / 3 | 5.7 t | 6.4 t | 3.21 | 6.41 | 71 | 200 |
| D&RG C-19 2-8-0 | 5 / 4 | 6.2 t | 6.8 t | 4.65 | 9.31 | 62 | 199 |
| Brooks 2-6-0, Utah & Northern | 4 / 3 | 5.2 t | 5.8 t | 3.21 | 6.41 | 60 | 206 |
| D&RG C-16 2-8-0 | 5 / 4 | 5.4 t | 5.9 t | 4.09 | 8.18 | 61 | 208 |
| ET&WNC *Unaka* 2-8-0 | 5 / 4 | 4.7 t | 5.0 t | 3.21 | 6.41 | 65 | 218 |
| Dunkirk, 7-ton | 2 / 2 | 3.2 t | 3.2 t | 0.26 | 1.70 | 51 | 586 |
| D&RG T-12 4-6-0 (Class 47) | 5 / 3 | 4.8 t | 6.0 t | 3.56 | 7.13 | 72 | 242 |
| Shay A, 10-ton | 4 / 4 | 2.3 t | 2.3 t | 0.18 | 1.12 | 51 | 1183 |
| Shay A, 18-ton | 4 / 4 | 4.7 t | 4.7 t | 0.53 | 3.28 | 53 | 802 |
| C&C *Belleville* class 4-4-0 | 4 / 2 | 5.4 t | 7.3 t | 3.21 | 6.41 | 62 | 196 |
| DSP&P Cooke 2-6-0 | 4 / 3 | 6.6 t | 7.6 t | 3.21 | 6.41 | 61 | 218 |
| Mason Bogie 2-4-4T, BRB&L No. 5 | 5 / 2 | 4.5 t | 7.7 t | 2.46 | 4.92 | 56 | 275 |
| *General Vallejo* 4-4-0 | 4 / 2 | 4.4 t | 5.9 t | 2.09 | 4.19 | 62 | 228 |
| Baldwin 10-26-E, Sumpter Valley | 5 / 4 | 6.2 t | 6.8 t | 4.65 | 9.31 | 61 | 191 |
| Gilbert Class A, 12-ton | 4 / 4 | 2.7 t | 2.7 t | 0.27 | 4.03 | 54 | 878 |
| Gilbert Class A, 15-ton | 4 / 4 | 3.4 t | 3.4 t | 0.31 | 4.68 | 54 | 946 |
| Maine 2-ft Forney 0-4-4T (SR No. 5 / WW&F No. 9) | 4 / 2 | 4.5 t | 5.4 t | 1.40 | 2.81 | 51 | 225 |
| D&RG C-18 2-8-0 | 5 / 4 | 6.5 t | 7.3 t | 4.65 | 9.31 | 73 | 219 |
| Climax C, 50-ton three-truck (White Pass & Yukon No. 8) | 6 / 6 | 7.6 t | 7.6 t | 1.99 | 8.95 | 56 | 475 |
| Brooks B-4F 2-8-0 (RGS 74) | 5 / 4 | 8.6 t | 9.8 t | 4.65 | 9.31 | 67 | 277 |
| RGS 20 4-6-0 (T-19) | 5 / 3 | 7.7 t | 10.4 t | 4.65 | 9.31 | 62 | 212 |
| D&RG K-27 2-8-2 (as built 1903, Vauclain compound) | 6 / 4 | 9.5 t | 11.3 t | 13.06 | 6.76 (high-pressure pair only) | 71 | 163 |
| White Pass No. 69 2-8-0 | 5 / 4 | 12.2 t | 14.1 t | 8.82 | 17.64 | 79 | 190 |
| Heisler 2-truck, 36-ton | 4 / 4 | 8.2 t | 8.2 t | 2.22 | 8.99 | 54 | 307 |
| Heisler 2-truck, 42-ton | 4 / 4 | 9.5 t | 9.5 t | 2.62 | 10.48 | 55 | 303 |
| Heisler 2-truck, 50-ton | 4 / 4 | 11.3 t | 11.3 t | 3.57 | 13.64 | 45 | 252 |
| H.K. Porter 0-4-2T (1908 line) | 3 / 2 | 3.3 t | 3.7 t | 0.53 | 1.07 | 55 | 436 |
| EBT Mikado No. 12 | 6 / 4 | 8.5 t | 10.0 t | 6.31 | 12.61 | 52 | 267 |
| Shay A, 13-ton | 4 / 4 | 3.2 t | 3.2 t | 0.33 | 2.02 | 52 | 819 |
| Shay B, 36-ton | 4 / 4 | 8.8 t | 8.8 t | 1.36 | 5.59 | 55 | 548 |
| Shay B, 42-ton | 4 / 4 | 9.9 t | 9.9 t | 1.64 | 6.71 | 55 | 516 |
| Bridgton & Saco River No. 7 | 5 / 2 | 6.0 t | 8.6 t | 2.09 | 4.19 | 45 | 273 |
| Sumpter Valley No. 18 (Baldwin 2-8-2) | 6 / 4 | 9.5 t | 10.8 t | 5.78 | 11.56 | 82 | 328 |
| Tweetsie No. 12 (Baldwin 4-6-0) | 5 / 3 | 9.0 t | 12.1 t | 5.12 | 10.24 | 84 | 255 |
| Sumpter Valley No. 19 (Alco 2-8-2) | 6 / 4 | 9.7 t | 11.3 t | 6.56 | 13.13 | 65 | 247 |
| Shay B, 50-ton | 4 / 4 | 11.9 t | 11.9 t | 1.98 | 8.75 | 56 | 509 |
| D&RGW K-28 2-8-2 | 6 / 4 | 10.6 t | 12.7 t | 6.48 | 12.96 | 53 | 247 |
| Climax A, 18-ton | 4 / 4 | 4.1 t | 4.1 t | 0.33 | 5.02 | 54 | 1058 |
| Climax A, 22-ton | 4 / 4 | 5.0 t | 5.0 t | 0.36 | 5.37 | 54 | 1199 |
| Climax B, 35-ton | 4 / 4 | 7.9 t | 7.9 t | 1.32 | 6.15 | 55 | 504 |
| Climax B, 40-ton | 4 / 4 | 9.1 t | 9.1 t | 1.51 | 7.02 | 56 | 511 |
| Climax B, 45-ton | 4 / 4 | 10.2 t | 10.2 t | 1.83 | 8.25 | 57 | 472 |
| D&RGW K-36 2-8-2 | 6 / 4 | 14.1 t | 16.3 t | 8.73 | 17.45 | 53 | 243 |
| Lima Shay 70-3 (West Side Lumber Nos. 8–10) | 6 / 6 | 12.0 t | 12.0 t | 2.95 | 13.25 | 57 | 508 |
| Uintah Nos. 50/51 2-6-6-2T | 8 / 6 | 13.9 t | 14.7 t | 9.00 | 18.00 | 57 | 233 |
| D&RGW K-37 2-8-2 | 6 / 4 | 14.2 t | 16.8 t | 8.73 | 17.45 | 45 | 241 |

### Engine brakes, coupler lengths and onboard capacity (user-sourced)
Brakes are what the real engine had, as built and later ("later" = a purchase option or upgrade, per the brakes decision). **⚠** = flagged (see Decision Log / review). Fuel in metric tonnes (converted from short tons). Lengths are engine only (no tender). **Bunkers (decided):** each tank and geared engine has one bunker with a coal amount and a wood amount; the engine's firebox type decides which applies. Capacities are by weight, so new engines (and oil firing later) slot in easily; wood and coal only for now.

| Engine | Engine / driver brake | Tender brake | Train brake | Length over couplers (engine only) | Onboard water and fuel (tank and geared engines) |
|---|---|---|---|---|---|
| Bell's Gap No. 1 | Steam | Hand | Hand | 23' 6" | – |
| D&RG *Mountaineer* | Steam | Hand (none until an auxiliary tender was added) | Hand / straight air | 32' 6" | about 960 US gal; ~0.91 t coal (1 short ton); auxiliary tender 650 gal, 1.25 t |
| Porter 0-4-0ST, 6-ton | Hand (steam optional) | – (tank) | Hand | ~11' 6" over bumpers (scaled to the 1874 weight; was 19' 0") | 200 gal; 0.27 t coal (600 lb) or 20 cu ft wood (0.16 cord) |
| *Glenbrook* | Hand (later air) | Hand | Hand (later straight / automatic air) | 27' 6" | – |
| NPC *Bully Boy* | Steam | – (tank) | Hand / straight air | 31' 0" | 700 gal; 1.13 t coal or 0.5 cord |
| DSP&P No. 51 | Steam (later automatic air) | Hand (later air) | Hand / straight air (later automatic) | 30' 6" | – |
| C&C *Candelaria* | Steam (later air) | Hand | Hand (later automatic air) | 27' 6" | – |
| ET&WNC *Watauga* | Steam (later air) | Hand | Hand (later automatic air) | 28' 6" | – |
| D&RG C-19 | Straight air (later automatic) | Air + hand | Straight air (later automatic) | 33' 8" | – |
| Brooks U&N 2-6-0 | Steam (later air) | Hand | Hand (later automatic air) | 28' 0" | – |
| D&RG C-16 | Straight air (later automatic) | Air + hand | Straight air (later automatic) | 31' 6" | – |
| C&C *Belleville* | Steam (later air) | Hand | Hand (later automatic air) | 27' 6" | – |
| H.K. Porter 0-4-2T | Steam + hand | – (tank) | Hand | 17' 0" over bumpers (1908 catalogue) | 200 gal; 0.18 t coal (400 lb) or 25 cu ft wood (0.2 cord) |
| ET&WNC *Unaka* | Steam (later air) | Hand | Hand (later automatic air) | 30' 6" | – |
| SV Baldwin 10-26-E | Automatic air | Air + hand | Automatic air | 33' 0" | – |
| D&RG C-18 | Automatic air | Air + hand | Automatic air | 33' 2" | – |
| Brooks B-4F | Automatic air | Air + hand | Automatic air | 35' 0" | – |
| D&RG K-27 | Automatic air | Air + hand | Automatic air | 38' 10" | – |
| White Pass No. 69 | Automatic air | Air + hand | Automatic air | 37' 6" | – |
| EBT No. 12 | Automatic air | Air + hand | Automatic air | 35' 6" | – |
| SV No. 18 | Automatic air | Air + hand | Automatic air | 36' 6" | – |
| SV No. 19 | Automatic air | Air + hand | Automatic air | 37' 6" | – |
| D&RGW K-36 | Automatic air (ET-6) | Air + hand | Automatic air | 42' 2" | – |
| Uintah Nos. 50/51 | Automatic air (ET-6) | – (tank) | Automatic air | 47' 6" | 2,800 gal; 2.0 t coal (Loco-Info) |
| D&RGW K-37 | Automatic air (ET-6) | Air + hand | Automatic air | 44' 4" | – |
| D&RG T-12 | Straight air (later automatic) | Air + hand | Straight air (later automatic) | 32' 10" | – |
| BRB&L No. 5 | Straight air (later automatic) | Air + hand (rear truck) | Straight air (later automatic) | 31' 6" | 900 gal; 1.36 t coal |
| Maine Forney 0-4-4T | Straight air (later automatic) | Air + hand (rear truck) | Straight air (later automatic) | 26' 6" | 600 gal; 0.68 t coal |
| B&SR No. 7 | Automatic air + hand | Air + hand (rear truck) | Automatic air | 34' 1" | 1,000 gal; 1.36 t coal (3,000 lb) |
| D&RGW K-28 | Automatic air (ET-6) | Air + hand | Automatic air | 40' 2" | – |
| *Eureka* | Steam (later air) | Hand | Hand (later automatic air) | 27' 6" | – |
| *General Vallejo* | Steam (later air) | Hand | Hand (later automatic air) | 26' 6" | – |
| DSP&P No. 4 *San Juan* | Steam | Hand (rear truck) | Hand / straight air | 32' 0" | 750 gal; 1.2 t coal |
| DSP&P Cooke 2-6-0 | Straight air (later automatic) | Air + hand | Straight air (later automatic) | 30' 0" | – |
| RGS 20 | Automatic air | Air + hand | Automatic air | 34' 6" | – |
| Tweetsie No. 12 | Automatic air | Air + hand | Automatic air | 35' 2" | – |
| Shay A (10 / 13 / 18 ton) | Steam + hand | – | Hand (air optional) | 22' 6" / 26' 6" / 29' 6" | 300 gal & 0.45 t (½ ton) or ¼ cord (Lima 1921 catalogue, 10-2; revised 2026-12-05) / 400 gal & 0.68 t (¾ ton) or ⅓ cord / 730 gal & 0.91 t (1 ton) or ¾ cord |
| Climax A (18 / 22 ton) | Steam + hand | – | Hand | 26' 0" / 28' 6½" (1924 catalogue) | 750 gal & 0.91 t (2,000 lb) or ¾ cord / 750 gal & 0.91 t or ¾ cord |
| Dunkirk (7 ton) | Hand (estimate) | – | Hand | ~12' 0" (estimate) | 250 gal & 0.32 t or 0.14 cord (estimate: the 1874 Porter's tank and bunker scaled by engine weight; wood by the bunker rule below) |
| Gilbert Class A (12 / 15 ton) | Steam + hand | – | Hand | 26' 0" / 26' 0" (Climax 1924 catalogue) | 450 gal & 0.68 t (1,500 lb) or ½ cord / 450 gal & 0.91 t (2,000 lb) or ¾ cord |
| Shay B (36 / 42 / 50 ton) | Steam + hand (later air) | – | Hand / automatic air | 35' 6" / 37' 6" / 39' 6" | 1,200 gal & 1.59 t (1¾ tons) or 1½ cords / 1,560 gal & 1.81 t (2 tons) or 1½ cords / 1,750 gal & 2.95 t (3¼ tons) or 2 cords |
| Climax B (35 / 40 / 45 ton) | Steam + hand (later air) | – | Hand / automatic air | 31' 6" / 32' 4" / 35' 5" (1924 catalogue) | 1,000 gal & 1.54 t (3,400 lb) or 1½ cords / 1,200 gal & 1.68 t (3,700 lb) or 1½ cords / 1,400 gal & 1.81 t (4,000 lb) or 2 cords |
| Heisler 2-truck (36 / 42 / 50 ton) | Steam + hand (later air) | – | Hand / automatic air | ~34' 3" / ~35' 7" / ~36' 11" (estimates; total length on the data sheet below) | 1,200 gal & 2.17 t or 1.3 cords / 1,400 gal & 2.53 t or 1.5 cords / 1,650 gal & 3.01 t or 1.8 cords (estimates scaled by weight from Heisler's 1923 data sheet for a 55-ton: 1,800 gal, 7,300 lb coal or 2 cords; revised 2026-12-05, were 1,400 / 1,650 / 1,950 gal from the real 22-ton) |
| Climax C, 50-ton three-truck | Automatic air + hand | – | Automatic air | 46' 0" (the old 55-ton estimate; total wheelbase 42 ft is sourced) | 2,000 gal; 3.2 t coal (7,000 lb); coal only |
| Lima Shay 70-3 (West Side Lumber) | Automatic air (ET-6) + hand | – | Automatic air | ~54' 0" (estimate, 2026-12-05; was 51' 0") | 3,000 gal; 4.54 t coal (5 short tons) or 2½ cords (catalogue S-4) |

### Brakes (decided; per-engine values in the table)
- **Brake systems (revised 2026-11-29):** **hand**, **steam** (engine and tender only; kept so early engines aren't weakened) and **air** (behaves like automatic air by default; a game setting switches it to straight-air behavior). An engine can have several. Vacuum brakes dropped (decided); engines that had them use straight air.
- **Engines:** each engine gets the combination it was historically equipped with. Where real engines came in more than one combination, it's a **choice when buying**. Models built without air brakes can get them as an **upgrade**.
- **Cars:** hand brakes as standard; **air brakes are an unlockable upgrade**.
- **Per-engine brakes:** recorded in the table above (user-sourced).
- **Wood in tank and geared bunkers:** a wood version fills the same bunker as the coal version, at **0.44 cords per tonne of coal capacity** (from Shay A wood/coal engines rated 0.75 t or 0.33 cord). Applies to estimated figures; sourced wood figures (e.g. the Porter 0-4-0ST's 20 cu ft) stay as recorded. The Heislers' wood is scaled from Heisler's own 55-ton figure (2 cords on 7,300 lb of coal), so it does not use this rule. **Three-truck geared engines (Climax C 50-ton, Lima Shay 70-3) are excluded:** their fuel rides in an integrated tender, so they keep tender-style wood capacity and count as tender engines for endurance.
- **Braking ratios (user-sourced), % of braked weight:**

| Brake | Car | Tender | Engine drivers |
|---|---|---|---|
| Hand | 20% | 20% | 15% |
| Steam | – | 45% | 55% |
| Automatic air | 70% | **100%** (was 75%) | **75%** (was 70%) |

**Updated 2026-12-04 from the *Locomotive Dictionary* (1909), "Air Brakes (Standard)"** (period source replaces the earlier user-sourced figures where it covers them): driver brakes **75% of weight on drivers** (engine in working order), **leading and trailing truck wheel brakes 40% of the weight on them** (new), tender brakes **100% of the tender's empty weight**; brake-pipe pressure 70 lb in ordinary service; equalized (full-service) brake-cylinder pressure 50 lb; maximum cylinder pressure 85 lb. Cars, hand and steam brakes: no period figure found yet, so the table values stay.

### Center of gravity heights (user-sourced estimates, 2026-11-29)
Height above the rail, used for the Stable / Tippy tag and the tipping rule. Figures follow roughly 0.85–0.9 × boiler centerline (about 0.80–0.85 × for geared engines). **Ratio method (decided 2026-12-05) for the Climax A and Gilbert Class A**, which have no boiler-height source: center of gravity = **0.345 × catalogue height**, the middle of the ratio on our geared engines with catalogue heights (Shay A 0.35–0.38, Shay B about 0.34, Climax B 0.34–0.36, Shay 70-3 0.37). Climax A 18 / 22-ton (10′ 5½″ / 10′ 10½″): 43 / 45 in, was 41 / 43; Gilbert Class A 12 / 15-ton (both 10′ 5½″): 43 in, was 38 / 39. A rough weighted calculation from Climax's 1911 truck drawings and 1921 frame table gave 44–52 in for the 18-ton, depending on deck and boiler heights that no source gives (Working Record/Sources/climax_a_frame_drawings.md). ⚠ Some source descriptions don't match our roster entries (Mountaineer described as a 2-4-0; Bully Boy as an 0-6-0T; DSP&P No. 51 as a Brooks 2-6-0; Maine Forney and B&SR No. 7 given for 2-ft gauge; Pacific Coast Shay as standard gauge), so treat those as estimates.

| Engine | CG height | Engine | CG height |
|---|---|---|---|
| Bell's Gap No. 1 | 46 in | D&RG T-12 | 54 in |
| D&RG *Mountaineer* ⚠ | 44 in | BRB&L No. 5 | 50 in |
| Porter 0-4-0ST, 6-ton | 41 in | Maine Forney ⚠ | 38 in |
| Porter 0-4-2T | 42 in | B&SR No. 7 ⚠ | 40 in |
| *Glenbrook* | 49 in | *Eureka* | 48 in |
| *Bully Boy* ⚠ | 47 in | *General Vallejo* | 49 in |
| DSP&P No. 51 ⚠ | 50 in | DSP&P No. 4 *San Juan* | 51 in |
| C&C *Candelaria* | 48 in | DSP&P Cooke 2-6-0 | 51 in |
| C&C *Belleville* | 49 in | RGS 20 | 57 in |
| ET&WNC *Watauga* | 48 in | Tweetsie No. 12 | 56 in |
| ET&WNC *Unaka* | 51 in | Shay A (10 / 13 / 18 t) | 40 / 43 / 45 in |
| Brooks U&N 2-6-0 | 50 in | Climax A (18 / 22 t) | 43 / 45 in (ratio method, 2026-12-05) |
| D&RG C-16 | 52 in | Dunkirk (7 t) | ~41 in (estimate, as the Porter 0-4-0ST) |
| D&RG C-18 | 54 in | Gilbert Class A (12 / 15 t) | 43 / 43 in (ratio method, 2026-12-05) |
| D&RG C-19 | 55 in | Shay B (36 / 42 / 50 t) | 50 / 52 / 54 in |
| Brooks B-4F | 54 in | Climax B (35 / 40 / 45 t) | 49 / 51 / 53 in |
| SV 10-26-E | 53 in | Heisler 2-truck (36 / 42 / 50 t) | 48 / 50 / 52 in |
| EBT No. 12 | 56 in | Climax C, 50-ton three-truck | 55 in (the 55-ton figure) |
| D&RG K-27 | 61 in |  |  |
| D&RGW K-28 | 62 in |  |  |
| D&RGW K-36 | 66 in | Lima Shay 70-3 (West Side Lumber) ⚠ | 65 in |
| D&RGW K-37 | 67 in | White Pass No. 69 | 59 in |
| SV No. 18 | 61 in | SV No. 19 | 62 in |
| Uintah Nos. 50/51 | 65 in | | |

### Engine dimensions (working values)
Length is the **engine only**, usually frame/body length; the physics uses **length over couplers** (in the brakes, couplers and capacity table). Heating surface is evaporative (tubes + firebox), in sq ft, for the next fuel and water revision; superheater figures are noted where known but not used yet. **~** = approximate.

| Engine | Length (engine) | Height | Width | Rigid wheelbase | Total wheelbase (engine) | Heating surface | Notes |
|---|---|---|---|---|---|---|---|
| Bell's Gap No. 1 | ~21' 6" | ~10' 6" | ~7' 6" | 8' 6" | 8' 6" | ~341 |  |
| Porter 0-4-0ST, 6-ton | ~11' 6" (over bumpers) | ~9' 2" | ~6' 8" | 4' 6" | 4' 6" | ~132 | length scaled to the 1874 weight; height and width are the old 8-ton estimates |
| *Glenbrook* | ~27' 6" | ~11' 10" | ~8' 0" | 12' 9" | 18' 7" | 475 | 48 firebox + 427 tubes (estimate); 43' 6" with tender |
| Bully Boy | ~29' 0" | ~11' 6" | ~8' 0" | 6' 6" | 21' 6" | ~580 |  |
| DSP&P 51 (Baldwin 2-8-0) | ~29' 4" | ~12' 2" | ~8' 2" | 11' 6" | 18' 1" | ~797 |  |
| C&C *Candelaria* | ~27' 6" | ~11' 10" | ~8' 0" | 7' 6" | 18' 6" | ~630 |  |
| *Watauga* | ~28' 0" | ~11' 10" | ~8' 0" | 11' 0" | 17' 4" | 640 | Locobase 11782; was ~560 |
| Shay A, 10-ton | ~22' 6" | 9' 3" | 6' 3" | 4' 0" | 15' 4" | ~215 | total wheelbase from Lima's 1911 listing; height and width from Lima's c. 1925 catalogue (10-2, p. 9; decided 2026-12-05, were ~10' 0" and ~7' 2" estimates); length and rigid wheelbase are estimates |
| Shay A, 13-ton | ~25' 0" | 9' 5" | 8' 3" | 4' 0" | 18' 10" | ~268 | Lima 1921 catalogue (13-2): height, width and wheelbases; width 8' 3" in both catalogues (the 6' 3" was a transcription slip from the 10-2 row; corrected 2026-12-05); length is the old 15-ton estimate; sharpest curve 50 ft, lightest rail 12 lb |
| Shay A, 18-ton | ~27' 6" | 10' 10½" | 8' 5" | 4' 2" | 21' 2" | ~428 | Lima 1921 catalogue (18-2): height, width and wheelbases; length is the old 20-ton estimate; sharpest curve 50 ft, lightest rail 16 lb |
| D&RG C-19 | ~31' 6" | ~12' 6" | ~8' 4" | 11' 8" | 18' 10" | 927 |  |
| Brooks U&N 2-6-0 | 28' 0" | ~12' 0" | ~8' 2" | 11' 6" | 17' 10" | ~660 | set to the over-couplers length (earlier ~ estimate was rounded up) |
| D&RG C-16 | ~30' 8" | ~12' 4" | ~8' 3" | 11' 6" | 18' 6" | 852 | 88 firebox + 764 tubes (Loco-Info); was 815 |
| C&C *Belleville* | ~27' 6" | ~11' 10" | ~8' 0" | 7' 6" | 18' 6" | ~630 |  |
| Porter 0-4-2T | 17' 0" (over bumpers) | 9' 8" | ~6' 10" | 4' 0" | 10' 7" | ~233 | 1908 catalogue |
| *Unaka* | ~29' 6" | ~12' 2" | ~8' 2" | 11' 6" | 18' 2" | ~699 |  |
| Dunkirk, 7-ton | ~12' 0" | ~9' 6" | ~6' 8" | 4' 6" | 4' 6" | ~153 | estimate: scaled from the 1874 Porter 0-4-0ST; wheelbase as the Porter |
| Shay B, 36-ton | ~33' 8" | 12' 4" | 8' 9¼" | 4' 2" | 26' 5" | ~748 | Lima 1921 catalogue (36-2): height, width and wheelbases; length is an estimate; sharpest curve 75 ft, lightest rail 30 lb |
| Shay B, 42-ton | ~35' 4" | 13' 0" | 9' 6" | 4' 2" | 27' 2" | ~844 | Lima 1921 catalogue (42-2): height, width and wheelbases; length is an estimate; sharpest curve 75 ft, lightest rail 35 lb |
| Shay B, 50-ton | ~36' 10" | 13' 4" | 9' 6" | 4' 4" | 28' 10" | ~1,008 | Lima 1921 catalogue (50-2): height, width and wheelbases; length is the old 48-ton estimate; sharpest curve 75 ft, lightest rail 45 lb |
| Climax A, 18-ton | 26' 0" | 10' 5½" | ~7' 6" | 3' 9¼" | 19' 6¾" | ~354 | 1924 catalogue; width is an estimate |
| Climax A, 22-ton | 28' 6½" | 10' 10½" | ~7' 10" | 3' 9¼" | 20' 0¾" | ~429 | 1924 catalogue; width is an estimate |
| SV Baldwin 10-26-E | ~31' 6" | ~12' 6" | ~8' 4" | 11' 8" | 18' 10" | ~889 |  |
| Gilbert Class A, 12-ton | 26' 0" | 10' 5½" | ~7' 6" | 3' 6" | 19' 3½" | ~236 | Climax 1924 catalogue (12-ton); width is an estimate; Climax's 1921 table gives 26' 3" over coupler pockets, catalogue kept (2026-12-05) |
| Gilbert Class A, 15-ton | 26' 0" | 10' 5½" | ~7' 6" | 3' 6" | 19' 3½" | ~295 | Climax 1924 catalogue (15-ton); width is an estimate; Climax's 1921 table gives 26' 9½" over coupler pockets, catalogue kept (2026-12-05) |
| Heisler 2-truck, 36-ton | ~34' 3" | ~11' 3" | ~8' 4" | 5' 0" | 24' 10" | ~680 | length = total wheelbase + 9' 5" and height kept under 11' 10½", both from Heisler's 1923 data sheet for a 55-ton (class 55-8-38); estimates (2026-12-05) |
| Heisler 2-truck, 42-ton | ~35' 7" | ~11' 6" | ~8' 6" | 5' 2" | 26' 2" | ~795 | length and height as the 36-ton (estimates, 2026-12-05) |
| Heisler 2-truck, 50-ton | ~36' 11" | ~11' 9" | ~8' 8" | 5' 6" | 27' 6" | ~899 | truck wheelbase from the real 52-ton of 1907 (Railway Age); length and height as the 36-ton (estimates, 2026-12-05); width is the old 48-ton estimate (narrow gauge, so under the 55-ton's standard-gauge 9' 11") |
| Climax B, 35-ton | 31' 6" | 12' 1" | ~8' 4" | 3' 10½" | 23' 9" | ~665 | 1924 catalogue |
| Climax B, 40-ton | 32' 4" | 12' 2½" | ~8' 6" | 3' 10½" | 24' 7" | ~770 | 1924 catalogue |
| Climax B, 45-ton | 35' 5" | 12' 5" | ~8' 8" | 4' 3¼" | 27' 4" | ~865 | 1924 catalogue |
| D&RG C-18 | ~31' 2" | ~12' 5" | ~8' 4" | 11' 6" | 18' 8" | 1,020 |  |
| Climax C, 50-ton three-truck | ~44' 6" | ~12' 10" | ~8' 10" | 3' 8" | 42' 0" | ~946 | wheelbases sourced (Engineering News 1897); length, height and width are the old 55-ton estimates |
| Brooks B-4F (RGS 74) | ~32' 0" | ~12' 6" | ~8' 4" | 11' 8" | 19' 2" | 1,289 | Brooks 1899 catalogue |
| D&RG K-27 | 33' 8" | ~12' 10" | ~9' 4" | 11' 5" | 24' 6" | 2,133 | as built 1903 (Vauclain compound); 106 firebox + 2,027 tubes, assumed unchanged by the 1907–09 conversion; 33' 8" is the frame length |
| White Pass No. 69 | ~34' 6" | ~12' 8" | ~8' 6" | 11' 10" | 19' 8" | 1,676 | as built (Wikipedia); the old ~1,265 likely belonged to the smaller WP&Y No. 61 |
| EBT No. 12 | 35' 6" | ~12' 8" | ~8' 8" | 10' 8" | 23' 4" | 1,686 | non-superheated (110 firebox + 1,576 tubes; Loco-Info); set to the over-couplers length (earlier ~ estimate was rounded up) |
| SV No. 18 | 36' 6" | ~12' 10" | ~8' 10" | 11' 6" | 24' 10" | 1,894 | not superheated as built (Baldwin specification); set to the over-couplers length (earlier ~ estimate was rounded up) |
| SV No. 19 | 37' 6" | ~13' 0" | ~9' 0" | 11' 9" | 25' 8" | ~1,620 | set to the over-couplers length (earlier ~ estimate was rounded up) |
| D&RGW K-36 | 42' 2" | ~13' 6" | ~9' 8" | 12' 3" | 28' 1" | 2,118 | +575 superheater; set to the over-couplers length (earlier ~ estimate was rounded up) |
| Uintah Nos. 50/51 | ~45' 6" | ~13' 2" | ~9' 4" | 8' 6" (each engine) | 34' 8" | 2,100 | Locobase / Loco-Info; was ~1,860; +~395 superheater |
| D&RGW K-37 | 41' 1" | 13' 4" (tender 13' 6") | 10' 5" | 12' 3" | 29' 0" | 2,160 | +495 superheater |
| Lima Shay 70-3 (West Side Lumber) | ~54' 0" | 14' 9" | 10' 5" | 4' 4" | 40' 2" | ~1,496 | catalogue S-4: height, width, 52 in truck wheelbase and 40 ft 2 in total; sharpest curve 100 ft, lightest rail 45 lb; +~310 superheater; length raised from ~49' 6" on 2026-12-05 (a 1906 class 65-3 measures 52' 6"; estimate) |
| D&RG *Mountaineer* | 32' 6" | 11' 6" | 8' 0" | 4' 8" (per bogie) | 19' 6" | 830 | double Fairlie |
| D&RG T-12 | ~31' 0" | ~12' 4" | ~8' 2" | 10' 6" | 19' 6" | 865 | passenger |
| BRB&L No. 5 Mason Bogie | 30' 6" | 11' 8" | 8' 2" | 6' 6" | 22' 6" | 676 | passenger; SteamLocomotive.com total; was 635 |
| Maine Forney 0-4-4T | ~23' 6" | ~9' 10" | ~6' 8" | 5' 0" | 16' 0" | ~315 | passenger |
| B&SR No. 7 | 34' 1" | ~10' 6" | ~7' 4" | 5' 6" | 21' 2" | 571 | passenger; 56 firebox + 515 tubes (Locobase) |
| D&RGW K-28 | ~39' 8" | ~13' 2" | ~9' 4" | 12' 3" | 28' 10" | 1,600 | passenger; +395–422 superheater |
| *Eureka* | 27' 6" | ~12' 0" | ~8' 0" | 7' 6" | 19' 0" | ~479 | mixed-use; set to the over-couplers length (earlier ~ estimate was rounded up) |
| *General Vallejo* | 26' 6" | ~11' 8" | ~7' 10" | 7' 0" | 18' 2" | ~477 | mixed-use; set to the over-couplers length (earlier ~ estimate was rounded up) |
| DSP&P Cooke 2-6-0 | ~29' 2" | ~12' 2" | ~8' 2" | 11' 8" | 18' 2" | ~715 | mixed-use |
| RGS 20 | ~32' 6" | ~12' 6" | ~8' 4" | 10' 8" | 19' 10" | ~985 | mixed-use |
| Tweetsie No. 12 | ~33' 8" | ~12' 8" | ~8' 6" | 11' 0" | 20' 6" | 1,303 | mixed-use; Locobase 4893; was ~1,140 |
| DSP&P No. 4 *San Juan* | 31' 6" | 11' 10" | 8' 2" | 6' 7" | 29' 2" | ~580 | mixed-use; Class DH1 tubes (Locobase 16514) + sister Class DL1 firebox; was ~685; earlier estimate gave 23' 4" total wheelbase |

### Sand domes (decided 2026-12-05)
Capacity by engine size (Mechanics A1c). **One sand dome on every engine except EBT No. 12, which was built with two** (double supply). Shays (A, B, 70-3) carry their sand in a box at the back of the engine instead of a dome. Checked against photos or records: the K-27, K-28, K-36, K-37, C-16, C-18, C-19 and T-12 kept one sand dome from early to late photos; White Pass No. 69 has one in its 1908 builder's photo and early service; RGS 20's sand box is in its as-delivered form (National Register nomination); Tweetsie No. 12 is essentially unaltered (National Register nomination); Uintah No. 50's later second dome was a steam dome, not sand. SV Nos. 18 and 19 and the remaining engines were not checked one by one; no second dome was found. Sources: Working Record/Sources/sand_sources.md.

### Running gear for curves (decided 2026-12-05)
For the curve-limit rule (Mechanics D1): which driver pairs are **blind** (flangeless), the leading and trailing trucks, and the tread widths. As built. **Rule for filling gaps (decided 2026-12-05):** an engine-specific source where one exists; otherwise **Baldwin's printed practice for the type** (1885 narrow-gauge catalogue), applied whatever the builder, so that a later source changes only that engine. Ten-wheelers take the stricter of Baldwin's two options (middle pair blind). Six-coupled engines with no leading truck stay all flanged (Baldwin printed no practice for its 0-6-0s). Four-coupled engines are all flanged (Baldwin: "usually all flanged"). **Exception (decided 2026-12-05):** SV No. 19 (ALCo, 1920) follows ALCo's own narrow-gauge Mikado practice from the K-28 (1923) instead: all drivers flanged, lateral motion device on the lead axle. Sources: Working Record/Sources/curve_running_gear_sources.md.

**Tread widths (decided 2026-12-05), every engine:** flanged tires **5 in**, blind tires **5½ in** (US narrow-gauge regulatory minimums, 49 CFR 230.112), so any sourced width found later can only loosen a limit. Railhead width: Mechanics D1 (30 lb rail, 1-11/16 in, for 1.0).

**Trailing and rear trucks (decided 2026-12-05):** every one is recorded simply as **swivelling** (except the Porter 0-4-2T's fixed axle). The curve rule only needs swivelling or fixed; the designs (Rushton, Cole, Hodges, Mason, Bissell) differ in ride and re-centering, which the game doesn't model, so their names are kept in the source note only.

| Engine | Wheels | Blind pairs (as built) | Basis | Leading truck | Trailing truck |
|---|---|---|---|---|---|
| Porter 0-4-0ST, 6-ton | 0-4-0ST | none | four-coupled | – | – |
| Bell's Gap No. 1 | 0-6-0 | none | Baldwin type (no practice printed for 0-6-0s) | – | – |
| *Eureka* | 4-4-0 | none | Baldwin p. 9 | four-wheel, swivelling (type not sourced) | – |
| NPC *Bully Boy* | 0-6-6T (Mason) | none | six-coupled, no leading truck | – | six-wheel rear truck, swivelling |
| DSP&P No. 4 *San Juan* | 2-6-6T (Mason) | main (2nd coupled) | Mogul practice applied to the power bogie | pony on the power bogie, swinging (type practice) | six-wheel rear truck, swivelling |
| *Glenbrook* | 2-6-0 | main | Baldwin p. 21 (class 8-20 D) | pony, swinging bolster and radius bar | – |
| D&RG *Mountaineer* | 0-4-4-0T (Fairlie) | none | four-coupled bogies | – | – |
| DSP&P No. 51 | 2-8-0 | 2nd and 3rd | Baldwin p. 29 (class 10-24 E) | pony, swinging bolster and radius bar | – |
| C&C *Candelaria* / *Belleville* | 4-4-0 | none | Baldwin p. 9 | four-wheel, swivelling (type not sourced) | – |
| ET&WNC *Watauga* | 2-6-0 | main | Baldwin p. 21 (class 8-22 D) | pony, swinging bolster and radius bar | – |
| D&RG C-19 | 2-8-0 | 2nd and 3rd | Baldwin p. 29 (class 10-26 E); drgw.net (No. 346's blind drivers) | pony, swinging bolster and radius bar | – |
| Brooks U&N 2-6-0 | 2-6-0 | main | Baldwin Mogul practice (Brooks-built; no engine source) | pony, swinging (type practice) | – |
| D&RG C-16 | 2-8-0 | 2nd and 3rd | Baldwin p. 29 (class 10-24½ E); National Register nomination of No. 278 | pony, swinging bolster and radius bar | – |
| ET&WNC *Unaka* | 2-8-0 | 2nd and 3rd | Baldwin p. 29 (class 10-22 E) | pony, swinging bolster and radius bar | – |
| D&RG T-12 | 4-6-0 | middle | Baldwin p. 15 (class 10-22 D), stricter of the two options | four-wheel, swinging bolster | – |
| DSP&P Cooke 2-6-0 | 2-6-0 | main | Baldwin Mogul practice (Cooke-built; no engine source) | pony, swinging (type practice) | – |
| BRB&L No. 5 | 2-4-4T (Mason) | none | four-coupled | pony on the power bogie (not sourced) | four-wheel rear truck, swivelling |
| *General Vallejo* | 4-4-0 | none | Baldwin p. 9 | four-wheel, swivelling (type not sourced) | – |
| SV Baldwin 10-26-E | 2-8-0 | 2nd and 3rd | Baldwin p. 29 (class 10-26 E) | pony, swinging bolster and radius bar | – |
| Maine 2-ft Forney | 0-4-4T | none | four-coupled | – | four-wheel rear truck, swivelling |
| D&RG C-18 | 2-8-0 | 2nd and 3rd | rgusrail (No. 318); Baldwin p. 29 practice | pony, swinging (type practice) | – |
| Brooks B-4F | 2-8-0 | 2nd and 3rd | Baldwin Consolidation practice (Brooks-built; no engine source) | pony, swinging (type practice) | – |
| RGS 20 | 4-6-0 | middle | Baldwin ten-wheeler practice, stricter option (Schenectady-built; no engine source) | four-wheel, swinging bolster (type practice) | – |
| D&RG K-27 (as built) | 2-8-2 | 2nd and 3rd | Baldwin erection drawings, per the HOn3 group (secondhand); removed at first shopping | pony, swinging (type practice) | two-wheel, swivelling |
| White Pass No. 69 | 2-8-0 | 2nd and 3rd | Baldwin Consolidation practice (no engine source) | pony, swinging (type practice) | – |
| H.K. Porter 0-4-2T | 0-4-2T | none | four-coupled | – | **fixed** trailing axle (Porter 1908) |
| EBT Mikado No. 12 | 2-8-2 | 2nd and 3rd | model review "as per the prototype" and photos (weaker) | pony, swinging (type practice) | two-wheel, swivelling |
| B&SR No. 7 | 2-4-4T | none | four-coupled | pony (not sourced) | four-wheel rear truck, swivelling |
| SV No. 18 | 2-8-2 | 2nd and 3rd | Baldwin 2-8-2 practice of the period (K-27 1903, EBT No. 12 1911) | pony, swinging (type practice) | two-wheel, swivelling |
| Tweetsie No. 12 | 4-6-0 | middle | Baldwin ten-wheeler practice, stricter option (no engine source) | four-wheel, swinging bolster (type practice) | – |
| SV No. 19 | 2-8-2 | none; **lateral motion device on the 1st drivers** | ALCo practice from the K-28 (ALCo 1923; decided 2026-12-05, the one builder-practice exception to the Baldwin gap rule); no engine source | pony, swinging (type practice) | two-wheel, swivelling |
| D&RGW K-28 | 2-8-2 | none; **lateral motion device on the 1st drivers** | HOn3 group (secondhand) | pony, swinging (type practice) | two-wheel, swivelling |
| D&RGW K-36 | 2-8-2 | none; **lateral motion device on the 1st drivers** | HOn3 group (secondhand) | pony, swinging (type practice) | two-wheel, swivelling |
| D&RGW K-37 | 2-8-2 | none; **lateral motion device on the 1st drivers** | HOn3 group (secondhand) | pony, swinging (type practice) | two-wheel, swivelling |
| Uintah Nos. 50/51 | 2-6-6-2T | main pair of each unit | Mogul practice applied to each six-coupled unit (no engine source; their 66° curves need blind or free middle drivers) | pony, swings 6¾ in each side (Locobase) | two-wheel, swivelling |

Geared engines (trucks throughout) and their curve figures follow Mechanics D1 rule (e). **Lateral motion device (revised 2026-12-05):** the K-28, K-36, K-37 and SV No. 19 have the device on the lead axle, but in the curve check that axle uses the standard play (1.2 in) like every other axle. The separate 1 in figure (K-36, machinists' forum) was dropped: the standard was recalibrated on the K-28 itself running the Silverton branch, so it already covers these engines (Mechanics D1).

### Curve limits (calculated 2026-12-05)
Each engine's **advised** and **practicable** radius for the curve rule (Mechanics D1): runs normally at or above advised, wears faster between the two, derails below practicable. Standard sideways play 1.2 in, 30 lb rail, **advised = 1.25 × practicable for rod engines, 1.5 for geared engines** (so the ratio gives both more room: rod engines start wearing later, geared engines derail later); the Porter 0-4-2T keeps Porter's printed pair; Lima's printed advised figures are kept and practicable is advised ÷ 1.5. Rounded to the nearest foot; degrees are 5,729.6 ÷ the radius in feet (the arc definition of degree of curve; label corrected 2026-12-09, it had said "the 100 ft chord equivalent"). Rules: (a) two coupled axles, practicable 3.8 × driving wheelbase; (b) Porter printed; (c) all drivers flanged, three or more coupled, worked out from the wheel geometry; (d) blind drivers, the larger of the two-axle rule on the flanged span and the geometry; (e) geared, Lima's printed advised, else 2.6 × total wheelbase. Mason and Fairlie engines are figured per power bogie, the Uintah Mallets per engine unit. Calculated by Working Record/Scripts/curve_limits.py; recalculated if the play slider, rail or running-gear data change.

| Engine | Rule | Advised | Practicable |
|---|---|---|---|
| Porter 0-4-0ST, 6-ton | a (two coupled axles) | 21 ft (273°) | 17 ft (337°) |
| Bell's Gap No. 1 | c (all flanged, 3+ coupled) | 113 ft (51°) | 90 ft (64°) |
| *Eureka* | a (two coupled axles) | 36 ft (159°) | 29 ft (198°) |
| NPC *Bully Boy* (power bogie) | c (all flanged, 3+ coupled) | 66 ft (87°) | 53 ft (108°) |
| DSP&P No. 4 *San Juan* (power bogie) | d (blind drivers) | 32 ft (179°) | 26 ft (220°) |
| *Glenbrook* | d (blind drivers) | 122 ft (47°) | 97 ft (59°) |
| D&RG *Mountaineer* (each bogie) | a (two coupled axles) | 22 ft (260°) | 18 ft (318°) |
| DSP&P No. 51 | d (blind drivers) | 88 ft (65°) | 70 ft (82°) |
| C&C *Candelaria* / *Belleville* | a (two coupled axles) | 36 ft (159°) | 29 ft (198°) |
| ET&WNC *Watauga* | d (blind drivers) | 91 ft (63°) | 72 ft (80°) |
| D&RG C-19 | d (blind drivers) | 91 ft (63°) | 72 ft (80°) |
| Brooks 2-6-0, Utah & Northern | d (blind drivers) | 99 ft (58°) | 79 ft (73°) |
| D&RG C-16 | d (blind drivers) | 88 ft (65°) | 70 ft (82°) |
| ET&WNC *Unaka* | d (blind drivers) | 88 ft (65°) | 70 ft (82°) |
| D&RG T-12 | d (blind drivers) | 82 ft (70°) | 66 ft (87°) |
| DSP&P Cooke 2-6-0 | d (blind drivers) | 102 ft (56°) | 81 ft (71°) |
| BRB&L No. 5 (power bogie) | a (two coupled axles) | 31 ft (185°) | 25 ft (229°) |
| *General Vallejo* | a (two coupled axles) | 33 ft (174°) | 27 ft (212°) |
| Baldwin 10-26-E, Sumpter Valley | d (blind drivers) | 91 ft (63°) | 72 ft (80°) |
| Maine 2-ft Forney | a (two coupled axles) | 24 ft (239°) | 19 ft (302°) |
| H.K. Porter 0-4-2T | b (Porter printed) | 70 ft (82°) | 50 ft (115°) |
| D&RG C-18 | d (blind drivers) | 88 ft (65°) | 70 ft (82°) |
| Brooks B-4F | d (blind drivers) | 91 ft (63°) | 72 ft (80°) |
| RGS 20 | d (blind drivers) | 85 ft (67°) | 68 ft (84°) |
| D&RG K-27 (as built) | d (blind drivers) | 87 ft (66°) | 69 ft (83°) |
| White Pass No. 69 | d (blind drivers) | 93 ft (62°) | 74 ft (77°) |
| EBT Mikado No. 12 | d (blind drivers) | 76 ft (75°) | 61 ft (94°) |
| Bridgton & Saco River No. 7 | a (two coupled axles) | 26 ft (220°) | 21 ft (273°) |
| Sumpter Valley No. 18 | d (blind drivers) | 88 ft (65°) | 70 ft (82°) |
| Tweetsie No. 12 | d (blind drivers) | 91 ft (63°) | 72 ft (80°) |
| Sumpter Valley No. 19 | c (all flanged, 3+ coupled) | 192 ft (30°) | 153 ft (37°) |
| D&RGW K-28 | c (all flanged, 3+ coupled) | 208 ft (28°) | 167 ft (34°) |
| D&RGW K-36 | c (all flanged, 3+ coupled) | 208 ft (28°) | 167 ft (34°) |
| D&RGW K-37 | c (all flanged, 3+ coupled) | 208 ft (28°) | 167 ft (34°) |
| Uintah Nos. 50/51 (each unit) | d (blind drivers) | 54 ft (106°) | 43 ft (133°) |
| Shay A, 10-ton | e (Lima printed advised) | 30 ft (191°) | 20 ft (286°) |
| Shay A, 13-ton | e (Lima printed advised) | 50 ft (115°) | 33 ft (174°) |
| Shay A, 18-ton | e (Lima printed advised) | 50 ft (115°) | 33 ft (174°) |
| Shay B, 36-ton | e (Lima printed advised) | 75 ft (76°) | 50 ft (115°) |
| Shay B, 42-ton | e (Lima printed advised) | 75 ft (76°) | 50 ft (115°) |
| Shay B, 50-ton | e (Lima printed advised) | 75 ft (76°) | 50 ft (115°) |
| Lima Shay 70-3 | e (Lima printed advised) | 100 ft (57°) | 67 ft (86°) |
| Climax A, 18-ton | e (2.6 × total wheelbase) | 51 ft (112°) | 34 ft (169°) |
| Climax A, 22-ton | e (2.6 × total wheelbase) | 52 ft (110°) | 35 ft (164°) |
| Climax B, 35-ton | e (2.6 × total wheelbase) | 62 ft (92°) | 41 ft (140°) |
| Climax B, 40-ton | e (2.6 × total wheelbase) | 64 ft (90°) | 43 ft (133°) |
| Climax B, 45-ton | e (2.6 × total wheelbase) | 71 ft (81°) | 47 ft (122°) |
| Climax C, 50-ton three-truck | e (2.6 × total wheelbase) | 109 ft (53°) | 73 ft (78°) |
| Dunkirk, 7-ton | a (two coupled axles) | 21 ft (273°) | 17 ft (337°) |
| Gilbert Class A, 12 and 15-ton | e (2.6 × total wheelbase) | 50 ft (115°) | 33 ft (174°) |
| Heisler 2-truck, 36-ton | e (2.6 × total wheelbase) | 65 ft (88°) | 43 ft (133°) |
| Heisler 2-truck, 42-ton | e (2.6 × total wheelbase) | 68 ft (84°) | 45 ft (127°) |
| Heisler 2-truck, 50-ton | e (2.6 × total wheelbase) | 72 ft (80°) | 48 ft (119°) |

