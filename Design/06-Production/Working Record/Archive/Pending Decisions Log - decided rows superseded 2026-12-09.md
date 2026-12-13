---
type: archive
status: superseded
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/archive]
created: 2026-12-09
---

# Pending Decisions Log – decided rows (moved out 2026-12-09)

**Not current.** These rows were moved here from `06-Production/Working Record/Pending Decisions Log.md` on 2026-12-09 (Audit, W-01), because that log holds open and undecided items only. Each row was marked decided, settled, closed, fixed or superseded and had nothing left open in it. Before the move, each row's key terms and figures were found in the design notes or the Decision Log CSV files, which are the authority. The text of every row is unchanged, under the heading and table header it had in the log.

Some rows also hold research leads or period evidence that is recorded nowhere else: "Coupler sideways play" (the drawgear and mine-car coupler studies), "Tank lineup and names" (builders found and not found) and "Hogs price and Hog Farm band" (period livestock prices).

## Operation and physics (opened 2026-12-03)

| Item | State | Notes |
|---|---|---|
| Level-track speeds | SETTLED 2026-12-03 | Air drag decided; overspeed handled by drivetrain wear (Mechanics, Durability Units). |
| Geared drivetrain efficiency (gear losses) | SETTLED 2026-12-04 | No separate gear-loss factor in the physics (user): Lima's 75% rating is taken to already include gear losses, so any loss comes through the tractive-effort rating, which stays with Engines and tenders (the 75% or 85% item). Tested and not adopted: 0.88 for all geared engines (Shay benchmarks −14%), 0.82, or a per-gear-stage scale. **Settled 2026-12-05 (Engines and tenders): geared engines use 75%, rod engines 85%** (Engine Data, Decision Log). |
| Coupler sideways play (buckling on straight track) | **CLOSED 2026-12-05: left out of 1.0** (buckling comes from the wheel-climb check on curves and turnouts; straight track does not buckle) | Buckling when shoving already comes out of the wheel-climb check on curves and turnouts (the sideways part of coupler push), worst with light cars between heavy ones. On straight track the couplers line up, so nothing can start a buckle. Suggestion: a small sideways play angle at each coupler that opens under heavy compression. No figure found yet: the Car-Builder's Dictionary describes draw-bar carry-irons, side-castings and draw-timber guards "which resist the lateral strains" but gives no play; link-and-pin couplers (most of our era) likely had more play than knuckle couplers. Leads: FRA / AAR 1974 "Characterization of Drawgear Systems During Coupler Angling" (lateral force against coupler angle in buff; modern couplers); a Bureau of Mines study of mine-car couplers with horizontal swing angles. Needs car geometry (length, truck centers, overhang): **written 2026-12-05** in Car Prototypes (lengths over couplers, wheelbases, truck centers; estimates where the register gives inside sizes only). |
| Tank lineup and names | DECIDED 2026-12-05 and written (Rolling Stock, Car Prototypes, Unlocks by Level, Decision Log): lineup, prices, fill times, display names (railroad name replaces the builder where a defunct railroad with no live mark ran the car: 1880 C&C 2,000-gal Water Tank, 1900 N-C-O 3,000-gal Coffin Tank), the C&C car rebase, the coffin tank at 1900 / level 15, No. 187 as 1906 Central Iron (5,500 gal) | Still open: (1) No. 187: **closed 2026-12-05**, "1906 Central Iron 5,500-gal Oil Tank" (L18). (2) "Denver" place name and (3) label for our own tanks: **closed 2026-12-05**, both builderless. (4) 500-gal steps and loads in gallons: **closed 2026-12-05** (Oil tank 4,500 gal at L14, No. 187 5,500 gal; loads restated in gallons; fill times restated). **New flag for Production and prices:** the Uintah kerosene train (15 × 6,000 gal = 340.7 m³) now holds slightly more than the Refinery's 340-unit (340,000 L) store, so the last car tops off about 185 gal short; the crude train (14 cars, 318 m³) fits the Oil Field's 340. Raise the store to 341+ or accept (user will take it up in the Production and prices chat, 2026-12-06). Fill time at level 18 (crude 8.4 min): accepted 2026-12-06. Builders and places found: Billmeyer & Small, York PA (Flat 5); Detroit Car Works (C&C flats 100–109); D&RG itself (Flat 20, 1887; 6200 flats, Feb 1918); Central Iron Works, Harrisburg PA (No. 187 tank); N-C-O shops in Reno built cars (stock car 159, 1912). Not found: Flat 10 / Flat 15, the coffin tank, C.O.N.X. 8. **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |

## Loading and capacities (Loading equipment chat, 2026-12-05)

| Item | State | Notes |
|---|---|---|
| Mixed car display, loading and unloading | DECIDED 2026-12-05 (Mechanics E1, E2) | Platforms per good; unload what each platform takes; full store keeps goods in the car; Freight House by picked good type |
| Cranes under the new capacity rules | DECIDED 2026-12-05 | Lift rule, Gold Mine tipple, platforms per good, no platform-crane wear (Mechanics E2b) |
| Copper Sheets recipe (for Production and prices) | Decided 2026-12-05 | Now 2 Copper Ingots + 1 Coal; tiers and prices unchanged after rescoring; check production pace, since each sheet now needs twice the ingots **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |

## Engines and tenders (handed over from Operation and physics, 2026-12-03)

| Item | State | Notes |
|---|---|---|
| Curve data for Operation and physics | **SETTLED 2026-12-05** (Engine Data, "Running gear for curves") | (1) blind pairs: engine sources where found, otherwise Baldwin's 1885 type practice; tread widths flanged 5 in, blind 5½ in (regulatory minimums); (2) trucks: Baldwin's swinging pony truck and ten-wheeler swing bolster by type practice, Uintah from Locobase; (3) railhead width: 30 lb ASCE value (Mechanics D1). (4) lateral motion device: lead axle uses the standard 1.2 in (settled 2026-12-05; the earlier 1 in figure dropped); (5) trailing and rear trucks all recorded as swivelling (settled 2026-12-05). (6) SV No. 19: ALCo practice from the K-28 (all flanged, lateral motion device on the lead axle; settled 2026-12-05). Nothing left open. |

## Handed on by the Freight cars chat (2026-12-06)

| For | Item | Notes |
|---|---|---|
| **Production and prices** | Cannery and Canned Fruit (user's idea ✓) | Rename the Meat Packing Plant a Cannery making Canned Meat and **Canned Fruit** on similar recipes (Fruit + Pig Iron for tinplate + Water). Canned goods ride in box cars, optionally reefers **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Production and prices** | Recipe yields by weight | Canned Meat assumes 0.5 t of meat per head of cattle, more than a whole steer (cattle now 0.45 t live a head; about 55% of live weight is meat, ~0.25 t). A coop rack (~1 t, ~0.7 t live birds) gives ~0.5 t of meat, so one rack and one steer now make the same Canned Meat though the rack yields about twice the meat. The user plans to revisit recipe rates **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Production and prices** | Chickens against cattle per car | A stock car of chickens weighs ~6.2 / 6.8 / 7.9 t against cattle 5.0 / 5.4 / 6.4 t (coops stack five tiers). Balance pay per car through price per tonne (user, 2026-12-06) **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Economy model** | Weather penalty for roofed goods in open cars | **Decided 2026-12-06 (Economy and growth):** sold for 20% less, added to the spoilage penalty where both apply (Progression and Economy, "Payment"). The spark fire-risk idea for Hay and Hops was not taken up |
| **Economy model** | Spoilage penalty for perishables in box cars | **Decided 2026-12-06 (Economy and growth):** 20% off outside a reefer; the two penalties add, at most 40% (Fruit on a flat pays 60%) |
| **Production and prices** | Passenger fare tiers (user's idea, 2026-12-06) | Base cars ×1, named ×1.5, specialty (open observation) ×1.5, big parlors ×2, small parlors ×3 on the base fare; values to set once fares are worked out **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Production and prices / Passengers and mail** | Mail by volume | Mail now about 86–146 sacks a car (was 16 / 30), about 5–6× the old income at $10 a sack; set the sack price and pacing. Passengers and Mail count toward industry points, and H2 arrives at 30 points **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Production and prices** | Passenger weight | Average 150 lb (68 kg), adults only, lopsided mix; retune if needed **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| **Economy model** | Observation scenery bonus | **Decided 2026-12-06 (Economy and growth):** pay by distance dropped; the observation car pays nothing until the train passes through at least one scenic area, ×1.5 / ×2 / ×2.5 after one / two / three areas; each area counts once per trip |
| **Wear and damage** | Living cargo losses (decided 2026-12-06, user's idea; Mechanics E3) | How a crash decides how many passengers and livestock are lost; losses implied (count drops, emptier seats), no gore |
| **Multiplayer** | Caboose bunks as fast travel (user's idea, 2026-12-06) | **Decided 2026-12-06 in the Multiplayer chat** (Multiplayer and Social Design, "Fast travel"): only a caboose has bunks; owner's on/off toggle; no cooldown; company members only when the owner is in a company. Still open: see "Multiplayer" below |
| **Production and prices** | Hogs price and Hog Farm band (handed on 2026-12-07, user) | **Price:** Hogs $170/t is about 1.6× Cattle $107/t, but period live prices per hundredweight were about equal (Fort Dodge, Iowa, April 1890: hogs $3.70–3.80, cattle from $3.00; Chicago cattle $4–6 in the 1870s–1890s). **Band:** the Hog Farm is Seasonal and the Cattle Ranch Slow, so hogs come out slower, but period hogs went to market in under a year (about 275 lb in the 1870s) against two to four years for range steers. **Yield:** usable meat about 50–55% of live weight for hogs against about 40% for cattle; the Cannery swap (about 3.5 t of Hogs for 11 Cattle) already matches. **Car load:** single deck about 42 hogs, 4.3 t in an SV stock car (15-ton class). **Recheck the balance of the related trees (user):** the Cattle Ranch was moved to Slow and the Cannery to Very slow so Tallow could keep up and boost at least one industry for a whole season; a faster or cheaper hog route feeds the same Cannery, Bone Meal and Tallow outputs **CLOSED 2026-12-07 (Production and prices):** Hogs 3 Grain + 1 Water → 1, Slow band, about $139/t (per car about equal to cattle); Cannery back to Slow (multi-feed rule); Tallow from cattle batches only; Tallow and Bone Meal levels hold (about 40 t each from an all-cattle Cannery). Goods and Production, Cargo Values, Decision Log |

## Multiplayer (Multiplayer chat, opened 2026-12-06)

| Item | State | Notes |
|---|---|---|
| Industry points and player count | DECIDED 2026-12-09 (vault audit, decision 17) | Progress toward the next point is scaled to the new player count, keeping the same fraction (3 of 4 with four players becomes 2.25 of 3 with three): Multiplayer and Social Design, "Shared industry progress" |
| Road to Playtest listen server | Fixed 2026-12-06 | The multiplayer list now says dedicated server (Decision Log 2026-12-04) |

## Wear and damage (Wear and damage chat, opened 2026-12-06)

| Item | State | Notes |
|---|---|---|
| Wear basis per part | DECIDED 2026-12-06 as work-based wear (Mechanics C1) | Row closed. |
| Life multipliers per part | DECIDED 2026-12-06 | Mechanics C1: drivetrain, wheels, firebox ×1; axles, couplers ×2; boiler ×3; brake shoes by braking work. Brake shoes follow the same wear-rate slider (decided 2026-12-06). |
| Work-based wear | DECIDED 2026-12-06 | Written to Mechanics C1 (work basis per part, per-engine typical speed at half the practical speed, load factor 0.5 + 0.5 × axle load ÷ rated). |
| Worn couplers | DECIDED 2026-12-06 | Mechanics C1: full until 75 DU, then rating to 50% and slack to +50% at 0 DU (starting values), unhooking as the failure event; couplers and draft gear take the coupler-zone wear. |
| Hot box trigger and default | DECIDED 2026-12-06 | On in Normal; axle DU trigger; smoke and flame warning; axle end twists off (Mechanics C3). |
| Water inside each boiler | DECIDED 2026-12-06 | 1.4 gal per sq ft of heating surface, per engine in Engine Data ("Boiler water"); a reserve after the tender runs dry (Mechanics A3). Crown-sheet reserve decided 2026-12-06: level held at 6 in, glass empty at 3 in, crown heats below 0 in; gallons per inch per engine in Engine Data. |
| "Wrecked past repair" threshold | DECIDED 2026-12-06 | Most of a vehicle's wear parts broken in one event (Mechanics A1f). |
| Brake shoe renewal | DECIDED 2026-12-06 | Through repairs; automatic repair at engine houses is a setting (Mechanics C1). |
| Worn brake shoes: force fade | DECIDED 2026-12-06 | Every brake type from the warning zone: air and steam by piston travel, hand by chain slack (Mechanics C1). |
| Firebox material by era | SUPERSEDED 2026-12-06 by era scaling (stand-in) | Iron and copper fireboxes on early engines wear faster (period lives about 1–6 years), steel on later ones about 15 years; older engines would cost more upkeep. Ties to the Boiler part (the firebox sheets belong to the pressure vessel). |

## Economy and growth (Economy and growth chat, opened 2026-12-06)

| Item | State | Notes |
|---|---|---|
| Observation fare steps | DECIDED 2026-12-06 | ×1.5 / ×2 / ×2.5 after one / two / three scenic areas (Progression and Economy, "Payment"; ×1.5 / ×2.25 / ×3 reversed the same evening) |
| Off-map supply | DECIDED 2026-12-06 | Trickle about 10% of seasonal output at the industry's size, never more (it stops topping up at that amount; no industry points); two transfer stations on opposite edges supply Explosives, a normal paid delivery. Placement: Map and world design |
| **Production and prices** | Fuel Coal as growth fuel | **Closed 2026-12-06:** Fuel Coal is dropped ("One Coal", Production and prices); Coal is already a growth fuel **CLOSED 2026-12-07 (Production and prices recorded: Goods and Production, Cargo Values, Decision Log).** |
| Running size by supplies (for Production and prices) | DECIDED 2026-12-06 | An industry runs at the size whose number of supplies is met (Progression and Economy, growth section); the recipe rework sets each industry's slots per size. Matches the draft's "a missing supply only holds a mine at its size" |
| Growth receiving points and placeholder spots (for Industries, Map and world design, Buildings) | DECIDED 2026-12-06 | Growth goods unload where they make sense (log pond, track hopper, dump pit, platform, pen); premade spots with placeholders and short load / unload tracks at industries **and settlements**; players cannot build on reserved spots (Progression and Economy, growth section) |
| Industry growth | DECIDED 2026-12-06 (structure) | Slots, steps between sizes, running size by supplies, receiving points, layouts and the testing ladder: Progression and Economy, growth section. Early Access reaches Medium (Roadmap) |
| Settlement growth | DECIDED 2026-12-06 (structure) | Slots by category, passengers (500 a slot; regular, premium, luxury), Stagecoaches / Automobiles, steps from the slots, towns as full-price markets, prosperity drives passengers and mail: Progression and Economy, growth section. How growth is shown DECIDED 2026-12-06 (notice boards, maps with live trains, offices, waybill, completion notice). Vehicles decided: 8 Stagecoaches to Town; 16 Stagecoaches + 8 Automobiles to City |

## Cargo Mini Game (Cargo Mini Game chat, opened 2026-12-06)

| Item | State | Notes |
|---|---|---|
| Crane reach along the track | DECIDED 2026-12-06 (Mechanics E2b) | 17 ft arm, post about 7.5 ft from the track center: about 30 ft of track; platform 2 ft 8 in, carry 14 ft; cycle fixed. Industries places the posts and platform edges |
