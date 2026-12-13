---
type: design
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/mechanics]
created: 2026-11-26
---

# Mechanics

Rules the player can learn. Anything that grows long becomes its own note from the [[Templates/System Design Doc|System Design Doc]] template and is listed in [[02-Design/Systems Index|Systems Index]].

**Split into system notes on 2026-12-09** (Audit, move plan M-15): every section below now lives, text unchanged, in a note in `02-Design/Systems/`, listed in the Systems Index. This note is the hub. A reference such as "Mechanics, E2b" means the section with that letter; the table says which note holds it.

> [!important] What can be turned off
> The **core loop can't be turned off**: load cargo → drive train → unload cargo → get paid. **Everything else can be turned off or tuned.**

> [!info] Terms
> **Industry:** a place with outputs, inputs, or both. **Engine house:** where trains are bought, parked and repaired; each has a water and fueling spot. **Depot:** a settlement's freight or passenger building (Progression and Economy, settlement growth; terms decided 2026-12-09). **God mode:** noclip: the same first/third-person view, not acted on by gravity.

---

## Sections and where they are now

| Section | Title | System note |
|---|---|---|
| **A. Running the engine** | | |
| A1 | Driving controls | [[02-Design/Systems/Driving controls\|Driving controls]] |
| A1b | Braking (decided 2026-11-29) | [[02-Design/Systems/Braking\|Braking]] |
| A1c | Sanding and rail grip (decided 2026-11-29; values to playtest) | [[02-Design/Systems/Train simulation, wheel slip and sanding\|Train simulation, wheel slip and sanding]] |
| A1d | Train simulation model (decided 2026-11-29) | [[02-Design/Systems/Train simulation, wheel slip and sanding\|Train simulation, wheel slip and sanding]] |
| A1e | Wheel slip (decided 2026-11-30; values to playtest) | [[02-Design/Systems/Train simulation, wheel slip and sanding\|Train simulation, wheel slip and sanding]] |
| A1f | Derailments and rerailing (in progress 2026-11-30) | [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]] |
| A2 | Firebox and fuel | [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]] |
| A2b | Steam simulation (decided) | [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]] |
| A3 | Water and boiler pressure | [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]] |
| A4 | Fuel and water supply | [[02-Design/Systems/Fuel and water supply\|Fuel and water supply]] |
| A5 | Unattended running | [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]] |
| **B. The player character** | | |
| B1 | On foot and god mode | [[02-Design/Systems/On foot and god mode\|On foot and god mode]] |
| **C. Maintenance, derailments and re-railing** | | |
| C1 | Component maintenance | [[02-Design/Systems/Component maintenance\|Component maintenance]] |
| C1b | Weather (planned) | [[02-Design/Systems/Weather\|Weather]]; the starting season and the in-game calendar are in [[02-Design/Systems/Calendar\|Calendar]] |
| C1c | Random events (backburner) | [[02-Design/Systems/Random events\|Random events]] |
| C2 | Derailments | [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]] |
| C3 | Re-railing and moving trains | [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]] |
| **D. Building** | | |
| D1 | Track | [[02-Design/Systems/Track\|Track]] |
| D2 | Engine houses | [[02-Design/Systems/Engine houses and buildings\|Engine houses and buildings]] |
| D2b | Placeable buildings | [[02-Design/Systems/Engine houses and buildings\|Engine houses and buildings]] |
| D3 | Buying engines and rolling stock | [[02-Design/Systems/Buying engines and rolling stock\|Buying engines and rolling stock]] |
| **E. Cargo and passengers** | | |
| E1 | Industries | [[02-Design/Systems/Industries\|Industries]] |
| E2 | Loading, unloading and payment | [[02-Design/Systems/Loading, unloading and payment\|Loading, unloading and payment]] |
| E2b | Cranes and loading (decided 2026-11-30 to 2026-12-01; values to playtest) | [[02-Design/Systems/Loading, unloading and payment\|Loading, unloading and payment]] |
| E2c | How loading and unloading play (summary, 2026-12-06) | [[02-Design/Systems/Loading, unloading and payment\|Loading, unloading and payment]] |
| E3 | Cargo damage and loss | [[02-Design/Systems/Cargo damage and loss\|Cargo damage and loss]] |
| E4 | Passengers | [[02-Design/Systems/Passengers\|Passengers]] |

---

## Open questions
| Question | Status |
|---|---|
| Track physics and how trains interact with track | to discuss |
| Track building: standardized placeable junction pieces, or a smart system that turns any intersection into a correctly sized and shaped junction? Pieces are simpler to build; smart gives more flexibility and fewer pieces to pick from | to discuss |
| Which roster engines historically had (or could have had) mechanical stokers | research later |
| Train physics: load distribution, starting and stopping | to discuss |
| Purchasing process and shop (buying engines, tenders and cars; what each listing shows). **Engine pulling stats (decided; revised 2026-11-29):** for **1%, 2%, 4% and 6%** grades, the tonnage the engine can **keep moving at a constant 5 mph**, the same speed for every engine (rod and geared), so the figures shrink steadily with grade and compare directly; geared engines' all-weight-on-drivers advantage shows on steep grades. Worked out with Cole's method; table in [[03-Content/Hauling Benchmarks\|Hauling Benchmarks]]. The **start figure** (tonnage started from a dead stop on flat track) is a **hidden value**, kept in the data but **not shown in the shop**; it may be useful for physics later. Speed and acceleration aren't shown, and **neither are stopping distances** (decided 2026-11-29; a 700 m figure could be misread). The figures assume **dry, unsanded rail**, and the listing says so; sanded limits are for players to find. A **theoretical top speed** (unloaded, set by the 1,600 ft/min piston-speed limit) is kept in the data, not displayed; it became the **integrity speed** (see Practical and integrity speeds; the geared caps were dropped 2026-12-03). Shop menu, listings, purchase options and delivery choices decided 2026-11-29 (see D3). Still to discuss: delivery details (waits, placement), numbering schemes, upgrade and building menus | partly decided |
