---
type: production
status: draft
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/scope]
created: 2026-12-01
---

# Road to Playtest

Everything between now and Prototype 2 (the first build with external playtests), gathered from the vault on 2026-12-01. **"Playtest" here means the Prototype 2 milestone** in [[06-Production/Scope and Roadmap|Scope and Roadmap]]: a playable [[02-Design/Core Loop|Core Loop]] with 3 external playtests. Items marked **(later)** are decided or parked but not needed for that first build; they're listed so the full scope is visible. **Stage names:** [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan".

> [!note] Narrowed 2026-12-06
> The first build is now [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]: a prelaid oval, Bell's Gap only, one platform and one drop-off, a dedicated server from day 1. Track laying, the listen server and the "later" dedicated server below predate the Roadmap decisions of 2026-12-04 and are being reconciled.

Suggested approach (not decided): build the smallest slice that tests the core loop (drive a steam engine, load, haul, unload, get paid, buy something). **Multiplayer is in Prototype 2 at a rudimentary level** (and in Prototype 1, with a dedicated server) (decided 2026-12-01): the game is meant to be played together.

## 1. Design still open
### Needed before or during the prototype
- [ ] **Prototype scope:** which engines, cars, industries and map size go in the first build (suggest: the four starters, the level 1 cars, 2–3 starter chains, a small test map)
- [ ] **Rudimentary co-op scope** for Prototype 2: what must work together (shared trains and controls, loading, money) and what can wait
- [ ] **Map size, spacing and route lengths** (the pacing and level-curve figures assume 15–20 min starter trips and 30–60 min mountain runs, which may not fit 16 km²); maps: a few pre-generated, curated maps plus a generator; rolling hills for mixed grades, big maps with open stretches
- [ ] **Controls scheme** for keyboard/mouse and gamepad ([[02-Design/Controls and Input|Controls and Input]] is still a template)
- [ ] **Core HUD and screens:** cab gauges, shop, industry info, loading feedback ([[04-Presentation/UI-UX Design|UI-UX Design]] is still a template)
- [ ] **Track building:** standardized junction pieces or a smart system (Mechanics open question)
- [ ] **Track physics:** how trains interact with track; load distribution, starting and stopping (Mechanics open questions)
- [x] **Coupler single values** (¾-size and full-size, per era): decided 2026-12-04 (Decision Log; Mechanics C3)
- [x] **Box and reefer loading:** settled for now (2026-12-01): the crane sets the lot down at the door and it blinks into the car; a better visual later
- [ ] **Run-ins and run-outs** as a skill: details
- [ ] **Shop delivery details:** waits, placement; upgrade and building menus
- [x] **Sanding details:** sand supply, control, side effects: decided 2026-11-29 to 2026-12-05 (Mechanics A1c; Decision Log)
- [ ] **Industry and map presets, spacing** for a test map
- [ ] **Passenger and mail fill rates and values** (if passengers are in the prototype)
- [ ] **Mail unit check** (1 sack ~35 kg vs normalized lots)
- [ ] **Unloading times** by car type (rule decided 2026-12-05: speed follows car type, gondolas tip at chute-like rates; times for drop-bottoms, gondolas, tank cars, box cars, livestock, vehicles still to set)
- [ ] **Loading-point overlay** (optional markers showing where to stop a car)
- [ ] Recheck the level constant K (170 for 30 levels) and the crane tier thresholds (30 / 1,000 / 2,400 / about 6,500 points, H2 to H5) against real loading and trip times
- [x] **Unloading by button** (decided 2026-12-06): a button press unloads a car; goods are paid if they land in the correct zone, so rolling unloads work
- [x] **Gold Mine loading:** tipple chutes like the other ores (decided 2026-12-05)

### Can wait (later)
- [ ] Lidgerwood and Universal clearances; tender-backing idea or idler flat
- [ ] Loading curve for manual heavy lifts (rerailing)
- [x] Wide flat (D&RGW 6200–6700 series): dropped, no car is longer than 30 ft (2026-12-02; the 30 ft limit itself was dropped 2026-12-05)
- [ ] Wear rates and failure curve; repair prices
- [ ] Hot boxes (on in Normal, a setting; decided 2026-12-06), cylinder cocks idea, mechanical stokers research
- [ ] Cargo spill thresholds; slosh, shifted loads and fouled track (directions)
- [ ] Weather system and climates; random events (backburner); track damage (hooks kept); fire disaster (idea)
- [ ] Ice and Ice Houses (future update or DLC; reefers assumed always iced)
- [ ] NPCs for flavor (much later, likely DLC); vehicles lifted on a slab by heavy cranes (parked)
- [x] Town growth from passengers: decided 2026-12-06 (passenger slots in settlement growth; Progression and Economy)
- [ ] Engine price era handling
- [x] Mixed goods in one car: decided 2026-12-05 (mixed loads within the weight and volume limits)
- [ ] Light-duty pass-throughs (parked)
- [x] ~~Dedicated server option~~ (now from day 1: see Multiplayer below; Decision Log 2026-12-04)

### Content data gaps
- [x] Small reefer prototype: dropped; reefers start at the 10-ton class
- [x] Box car load counts by ton class (done 2026-12-02; Rolling Stock, "Cars by ton class")
- [x] Flat and log car prototypes (Sumpter Valley flats and log flats, D&RG 26 ft 9 in flat) and the DSP&P 20-ton drop-bottom (2026-12-02)
- [x] Tank cars built on our own flats (water tank; oil tank): tank lineup decided 2026-12-05, tanks named by gallons (Car Prototypes; Unlocks by Level)
- [x] Over-coupler lengths and wheelbases for the cars added on 2026-12-02: set by rules 2026-12-05 (Car Prototypes)
- [x] The level 26 high gondola: Gondola high 25 (rebuilt), 25 tons (2026-12-09)
- [x] Heisler gear ratio: set by grip 2026-12-05 (36-ton 2.03, 42-ton 2.00, 50-ton 1.91; Decision Log)
- [ ] Shay lengths
- [ ] Traveling Derrick, Lidgerwood, Model C and Universal dimensions
- [ ] Reference photos for all rolling stock

## 2. Technical foundation
- [ ] Fill in the [[05-Technical/Technical Design Document|Technical Design Document]]: Unreal version, language split (C++ / Blueprint), plugins, target specs
- [ ] Source control and large-file handling (Git LFS or Perforce); backups
- [ ] Data pipeline: turn the Content Lists tables (engines, cars, goods, recipes, unlocks, prices) into data assets
- [ ] Save and load ([[05-Technical/Data and Save Systems|Data and Save Systems]] is a template)
- [ ] Performance budget targets ([[05-Technical/Performance Budget|Performance Budget]] is a template)
- [ ] Debug tools: spawn trains, teleport, time scale, force readouts (forces, wheel-climb ratio, tipping margin)

## 3. Systems to build for the prototype
### Track
- [ ] Laying track (freehand and precise segments), curves, grades, superelevation
- [ ] Switches (throw, run-through rules, spring switch setting)
- [ ] Track stored as segments (hook for track damage later)

### Train simulation
- [ ] Per-car 1D masses along the track; coupler springs with slack and damping; substeps
- [ ] Davis rolling resistance, starting resistance, grade and curve forces
- [ ] Coupling and uncoupling; universal coupling with the smallest coupler's stats
- [ ] Braking: hand brakes, straight and automatic air; braking ratios
- [ ] Wheel slip and sanding; rail grip
- [ ] Derailment checks: wheel climb per truck, tipping, lift check, collisions and override
- [ ] Rerailer tool; wrecking crew (fee)
- [ ] Minimum curve radius per vehicle (cached)

### Engine operation
- [ ] Firebox and fuel (shoveling, firewood pieces, overfill, banked fire)
- [ ] Steam simulation (Cole's method boiler output, cylinder demand, running out of steam)
- [ ] Water, injector (automatic; manual dropped 2026-12-06), crown-sheet reserve, boiler pressure, low-water explosion
- [ ] Cab controls: regulator, reverser, brakes, sanders, cylinder cocks (if in)
- [ ] Tenders: named tenders, fuel variants, swapping
- [ ] Unattended running

### Economy and progression
- [ ] Industries: production timers, input and output stores, multi-output rules, Freight House
- [ ] Loading: slots per good and car, platform cranes (H1 hand crane cycle at minimum), one-click loading, hand-worked chutes, spouts and racks, livestock ramps, vehicles rolling on
- [ ] Unloading and payment (prices from inputs; bulk goods, logs, rails, beams and pipes paid by the ton); XP per unit (XP for goods sold by the ton still open: Progression); levels (K = 170, 30 levels) and unlocks
- [ ] Money, starter cash, starter engine choice
- [ ] Shop menu (listings, filters, configuration, numbering) and delivery
- [ ] Fuel and water supply: water towers, coaling towers, Woodshed, refill rules
- [ ] Industry points and platform upgrades (later in the prototype, or after)

### Multiplayer (rudimentary, for Prototype 2)
- [ ] Dedicated server (player-hosted, from day 1; Decision Log 2026-12-04) and joining
- [ ] Server-authoritative trains with interpolation; cosmetic prediction for controls
- [ ] Control locks (one player per control at a time)
- [ ] Shared money and progress basics (full permissions later)

### Player
- [ ] On foot and god mode; throwing switches, working couplers, using spouts
- [ ] Cab view and camera

### Presentation (prototype quality)
- [ ] Engine and car models (graybox is fine): the starters and the level 1 cars
- [ ] Industry and platform graybox; cargo unit models sized to fill cars
- [ ] Core sounds: exhaust chuff, whistle, brakes, couplers, injector
- [ ] Day/night cycle (optional for the prototype)

### Later (decided, not needed for Prototype 2)
- [ ] Full multiplayer: 16 players, permission sets, profile carry-over, join/leave rules
- [ ] (Not slated for 1.0, decided 2026-12-05) Train cranes (Barnhart, Traveling Derrick, Lidgerwood, Model C, Universal, OZ) and manual crane control with tipping and sway; the wrecking use too (2026-12-09)
- [ ] Steam platform cranes and coal depots
- [ ] Maintenance and Durability Units; visual wear
- [ ] Cargo damage and spills; catastrophic events beyond derailments
- [ ] Passengers and mail
- [ ] Full roster, full map (16 km²), presets, placeable buildings

## 4. Playtest preparation
- [ ] Set the playtest goals ([[06-Production/Playtest Plan and Log|Playtest Plan and Log]]): is driving fun, is the haul loop clear, are loading times right
- [ ] Recruit testers (see Player Personas); pick a method (observed play, think-aloud, survey)
- [ ] Simple logging or telemetry: load times, trip times, derailments, money and XP over time
- [ ] QA pass on the build ([[06-Production/QA Test Plan|QA Test Plan]])
- [ ] Packaged build that runs on a tester's PC
- [ ] Balance watch list ready to check ([[02-Design/Balance Notes|Balance Notes]]): coal supply, production times, level pace, starting Coal, starter routes

Related: [[06-Production/Scope and Roadmap|Scope and Roadmap]], [[06-Production/Risk Register|Risk Register]]
