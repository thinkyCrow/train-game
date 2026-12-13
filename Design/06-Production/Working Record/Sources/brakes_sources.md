---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record]
created: 2026-12-04
---

# Brakes: sources checked 2026-12-04 (Operation and physics chat)

## Schmidt, E. C. and Schrader, H. J., "The Friction of Railway Brake Shoes, Its Variation with Speed, Shoe Pressure, and Wheel Material", University of Illinois Engineering Experiment Station Bulletin No. 257 (June 1933)
- Fifteen-minute continuous applications (section 14 and 34): 28 tests, pressures 1,500 / 2,000 / 2,500 lb, speeds 20 / 30 / 40 mph, Diamond S and Special Chilled (plain cast iron with chilled ends) shoes, chilled and steel wheels, no cooling.
- Diamond S: pull rose early in the application in 13 of 14 tests. Special Chilled: an initial decrease in 9 of 14. Neither showed "any constant tendency for the pull steadily to fall or steadily to rise"; the 2,500 lb tests showed no more decline than the lower pressures.
- Section 35: "a marked decrease in coefficient of friction and in tangential pull as the wheel speed was increased" under any given pressure.
- Source: https://www.ideals.illinois.edu/items/4961 (text read through a web extract; Table 22 values not seen).

## Galton and Westinghouse, London, Brighton & South Coast Railway, 1878 (Proc. IMechE 1878, 1879)
- Not seen in the original. Secondary accounts (Nature, 1881; EB1911) confirm the marked fall of cast-iron shoe friction with speed, the basis of the vault's curve 0.33 ÷ (1 + 0.0375 × mph). A fall with time of application is remembered but unconfirmed.

## Locomotive Dictionary (1909; vault Sources folder, bub_gb_jCJMAAAAMAAJ.pdf), text layer read 2026-12-04
- "Air Brakes (Standard)": maximum brake-pipe pressure 70 lb for ordinary service, 90 lb for double-pressure control freight service, 110 lb for high-speed brake service. Braking power for locomotives: 75 per cent of weight on drivers (engine in working order) for driver brakes; 40 per cent of weight on truck and trailer wheel brakes; 100 per cent of the light weight of the tender for tender brakes. Equalized pressure in brake cylinder 50 lb; maximum pressure in brake cylinder 85 lb. (OCR: some figures garbled; read as given.)
- "Pressure Retaining Valve (Air Brake)": retains a part of the brake-cylinder pressure "to aid in retarding the acceleration of a train in descending long grades while the brake pipe pressure is increased after one application to recharge the auxiliary reservoirs". Ordinary and vestibule types retain 0 or 15 lb; the double-pressure type has settings up to 30 or 50 lb (OCR uncertain); the driver-brake type 0 or 15 lb. In descending grades the handle is turned to hold; otherwise the air escapes.

## International Correspondence Schools, *The Westinghouse Air-Brake Handbook* (1st ed., 1913; J. F. Cosgrove), archive.org westinghouseairb00inteuoft (read 2026-12-04 through a web text extract; OCR, page numbers as printed)
- Pumps: the 9½ in pump delivers 39 cu ft of free air per minute, the 11 in 58 (200 lb steam, 130 lb main reservoir); the 8½ in cross-compound more than 3½ times the 9½ in (Westinghouse 1916, about 150 cu ft per minute displacement).
- Main reservoir: 130 lb; "not less than 40,000 cu. in. capacity for passenger, and from 50,000 to 70,000 cu. in. for freight" (p. 95; standard-gauge practice). Capacity = cross-section area × inside length (p. 101).
- Charging: "A modern triple valve should charge an auxiliary from 0 up to 70 lb. in about 70 sec." (p. 156), through a feed groove past the triple piston. The K triple's restricted feed groove has about half the area (p. 185), to slow recharge of the cars near the engine.
- Equalizing: a gradual reduction of about 20 lb equalizes auxiliary and cylinder at about 50 lb (p. 170); a 20 lb reduction is a full application (p. 158); emergency equalizes at about 60 lb (p. 169).
- Triples and cylinders: H-1 and K-1 triples with 6 in and 8 in freight-car cylinders, K-2 with 10 in (pp. 164, 171, 173). Freight brake schedule (pp. 338–339): 8 × 12 in for cars of 22,000–37,000 lb light weight, 10 × 12 in above 37,000 lb (type C combined cylinder and reservoir; type D detached).
- Cylinder volumes at 8 in piston travel (p. 344): 8 in 450 cu in, 10 in 675, 12 in 950, 14 in 1,280, 16 in 1,650, 18 in 2,085; "usually about 48 cu. in. is added" for clearance.
- Not found in the handbook: auxiliary-reservoir volumes in cu in, brake-pipe volume, retaining-valve release time.
- Derived for the game (calculation, not a printed figure): Boyle's law on 70 → 50 lb with a 20 lb reduction gives auxiliary volume = 2.5 × cylinder volume. A 6 in cylinder (8 in travel + 48) is about 274 cu in, so its auxiliary is about 685 cu in. Fitting a feed-groove orifice to the 70 sec figure gives a recharge from 50 lb to 69 lb in about 27 sec, to 65 lb in about 18 sec, if the pipe is held at 70.

## U.S. Army TM 55-203 (later era; armytransportation.tpub.com), standard freight retaining valve
- Blowdown of the brake cylinder from 50 lb to 20 lb through the chokes about 90 sec; from 50 to 10 lb about 60 sec; nominal blowdown about 50 sec in the 10 lb position. Later equipment (10–20 lb duplex valve), used only as a stand-in for the 15 lb valve's release time until a period figure is found.

## Burlington brake trials (Master Car-Builders' Association, CB&Q, West Burlington, Iowa, 1886 and 1887), 50-car freight trains
- Wabtec history: before the new valve, the rear brakes of a 50-car train started to apply 20 seconds after the front ones; the new valve applied them in 6 seconds. ASME landmark history: the brakes on the 50th car came on about twenty seconds after the locomotive's, causing large shocks as the slack ran in. Invention & Technology: activation time on a fifty-car train cut from twenty seconds to six.
- Train length for scale: an 1887 Westinghouse freight test on the Erie used fifty cars 38 ft 4 in long, about 1,900 ft in all.
- Derived (calculation): about 95 ft per second front to back with the 1886 equipment, about 320 ft per second with the 1887 quick-action equipment.

## Engine brake fittings – checked 2026-12-05 (Engines and tenders chat); item closed
- Westinghouse, *Combined Automatic and Straight-Air Locomotive Brake Equipment* (catalogue, Pittsburgh, 1893): first separate engine brake alongside the automatic train brake.
- Westinghouse ET Locomotive Brake Equipment, Instruction Pamphlet No. 5025 (Oct 1906, superseding May 1906): independent engine brake valve.
- As-built brake schedules for single engines are in builders' specification records, not online. Wikipedia infoboxes mostly give "Air" and describe engines as preserved.
- **Conflict (not acted on):** the vault gives the K-36 ET-6; Wikipedia's K-36 infobox (uncited) says "All delivered with G-6 equipment new", ET later. Its K-28 infobox gives a straight-air engine brake and No. 6 E-T train brakes. Both readings are air brakes, so nothing in the game changes.
- **Closed 2026-12-05 (user):** brakes are simplified to air: an engine that came with air brakes of any kind has them as standard; one that had air at any time can be upgraded to them. Every air-braked engine gets the "Brakes" slider (Mechanics A1b), so the type of engine brake valve doesn't matter.

## Retaining valve: period search (2026-12-06)
- Conger, *The Air Brake Catechism* (1906, enlarged edition; distantreader.org text of HathiTrust uc2 ark:/13960/t21c1vn34): with the handle turned up the direct opening is closed, "so the air goes out slowly under a weighted valve"; air leaves the case "through a small opening so air escapes slowly"; "When pressure falls to fifteen pounds per square inch in brake cylinder, this valve shuts off the escape altogether and holds the air in there." Retainers are used "to hold the brake set while auxiliaries are recharging." Q. 85: recharging after an application "should not take over forty-five seconds." No blowdown time given.
- Westinghouse, *Air Brake Instruction Book* (1901/1902; Wikimedia copy of archive.org airbrakeinstruct00west, seen only as a search extract): the retaining valve retains fifteen pounds in the brake cylinder when the brakes are released; air escapes through a restricted port until the cylinder pressure is reduced to fifteen pounds, and fifteen pounds is held until the handle is turned down. No time given in the extract.
- A 1930s Westinghouse patent (US 2,024,685) describes the older valves: with the handle down the cylinder empties in about four seconds after the triple moves to release; a slow-direct position empties it in about sixty seconds.
- **Result:** no period figure for the blowdown from full service to 15 lb was found. Period books confirm the behaviour already modelled: the cylinder blows down slowly through a small port to 15 lb and then **holds 15 lb as long as the handle is up** (it does not bleed to zero). The 45 s stand-in (TM 55-203, later era) stays for the blowdown to the hold.
