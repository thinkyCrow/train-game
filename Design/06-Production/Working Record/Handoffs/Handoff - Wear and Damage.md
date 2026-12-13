---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Operation and physics
for: Wear and damage
tags: [gdd/production, gdd/handoff, gdd/mechanics]
created: 2026-12-05
---

# Handoff: Wear and Damage (from Operation and physics)

Written 2026-12-05 for the **Wear and damage** chat, which has not started yet. Operation and physics supplies the **formulas and triggers**; the wear chat sets the **rates, the failure curve's numbers, repair prices and which parts take what**. Everything below is already decided unless marked *open*. The design notes are the authority: [[02-Design/Mechanics|Mechanics]] (C1 maintenance, C3 couplers and impacts, D1 curves, A1b brakes, adhesion), [[03-Content/Engine Data|Engine Data]] and [[03-Content/Car Prototypes|Car Prototypes]] ("Curve limits").

## The framework (decided 2026-11-30)

- **Parts tracked per engine and car:** boiler, firebox, drivetrain (cylinders, pistons, crossheads, rods, crankpins; gears and line shafts on geared engines), wheels (wheels, tires, treads, flanges), axles, brakes, connectors (couplers). Each has its own failure problems and repair price.
- **Durability Units:** every part starts at **100 DU**; normal use wears it, abuse wears it faster. The chance of the part's catastrophic event grows **exponentially** as DU approach 0, and is **certain at 0**. Damaging events (hard impacts, slips, derailments) raise the chance by severity and current DU.
- **Visual wear:** rust and wobbly parts on the model.
- **Catastrophic events in 1.0:** derailments, break-in-two, runaways, boiler explosions, bent or snapped rods and broken crankpins, broken wheels or axles, collisions.

## What this chat hands over

| Source of wear or damage | What is decided | Parts | For the wear chat to set |
|---|---|---|---|
| **Overspeed** | A **multiplier** on the wear rate: multiplier = 1 + (m − 1) × (e^(3x) − 1) ÷ (e^3 − 1), x = (speed − practical) ÷ (integrity − practical), **m = 2 at integrity** (placeholder). ×1 up to practical, near 1 just above, unlimited above integrity (K-36: ×1.06 at 40 mph, ×2 at 52, ×22 at 68). Player slider scales the part above ×1 (0 turns it off). | Drivetrain and running gear: cylinders, pistons, crossheads, rods, crankpins, wheels, axles; gears and line shafts | The base wear rate it multiplies; m if 2 feels wrong |
| **Braking** | Sustained braking wears wheels, tires (and shoes) by the **braking work done** (force × speed × time), easing as they cool between applications. Brake fade dropped (Illinois 1933 tests). Very heavy, long braking risks loose tires or cracked wheels through the DU curve. | Wheels, tires, shoes (brakes) | The rate per unit of braking work; the cooling rate |
| **Curves** | Every engine and car has **advised** and **practicable** radii (engines: Engine Data; cars: Car Prototypes, the stricter of wheelbase and coupler). **At or above advised: no extra wear. Between advised and practicable: extra wear, more the tighter the curve. Below practicable: derails** (wheel-climb check). Ratios: advised = 1.25 × practicable (rod engines, cars), 1.5 (geared engines). | Engines: running gear (wheels, flanges, axles). Cars in the coupler zone: *open* (see below) | The shape and size of the wear increase across the band (as with overspeed) |
| **Wheel slip** | While slipping: tread wear builds. A **sudden regrip** while the wheels spin much faster than the train moves gives a jolt and a chance of running-gear damage, scaled by the speed difference; long slips add wear and damage risk. | Wheels (treads); drivetrain (regrip) | Tread wear rate while slipping; regrip damage scale |
| **Impacts** (one ruler, the real force) | Below draft-gear solid a hit is a **jolt only**. Past solid, the **real coupler force** (stiffness 5.4 × 10⁶ lb/in past solid, from the 1923 impact test) is checked against each part's rating: coupler overload (break-in-two), wheel climb and override, cargo, car and engine damage, and the shared **impact measure** (e.g. boiler explosions past a threshold). Draft gear: 25,000 lb over 2 in per car end (1909), **slider default 13× with long travel** (decided 2026-12-06: stiffness fixed at the old 4×, travel 3.6 in per end; solid at 180,000 lb, about 13 mph closing for two loaded cars, 21.5 mph empties). Friction gear for everything (about 70% of impact energy absorbed, placeholder). | Couplers, car bodies, engines, cargo; boilers via the impact measure | Damage per unit of force past solid for each part; the boiler threshold. *Note:* try a cushion later for game feel |
| **Coupler overload** | Couplers snap only in **tension**: ¾-size 75,000 lbf; full MCB 115,000 / 165,000 / 275,000 lbf by era; strength slider. Push (buff) forces feed wheel climb, not snapping. | Couplers | Whether a worn coupler snaps below its rating |
| **Overloaded cars** (Loading equipment chat) | Weight over a car's rating (bulk up to 10% over, liquids to full tank volume) feeds an **overload multiplier**, like the other over-limits. | Car running gear (wheels, axles, trucks) | The multiplier's shape |
| **Cranes** (Loading equipment chat) | Owned cranes and loaders wear: slower operation, and severe wear risks dropping a load. **Platform cranes take no wear.** | Cranes, loaders | Rates |
| **Hydraulic lock** (idea) | Water left in undrained cylinders can crack heads or bend rods; ties to the cylinder cocks. | Drivetrain | Whether it is in 1.0 |

## Open questions for the wear chat

1. **Couplers in or out of the wear system** (user, 2026-12-05, not decided): they may keep only their overload rating for break-in-two and otherwise be unbreakable. Mechanics still lists connectors as a maintenance part and says damaged couplers can unhook; settle which.
2. **Which parts take the car coupler-zone wear** (between a car's advised and practicable coupler radius): couplers, the draft gear, or the wheel flanges (binding couplers push flanges hard against the rail). Depends on question 1.
3. **Rates and the failure curve's numbers** for every row above, and repair prices per part.
4. **Hot boxes** (axles): listed as a failure, no trigger yet.

## Design intent: show off the disasters (user, 2026-12-06)

**These dramatic, documented failures are the events the user wants.** Railroad history is full of recorded damage (boiler explosions, wrecks, break-in-twos, runaways), and none of the rival games really show it off; this is a chance to stand out. The aim is failures that come out of the physics and the parts' real strengths, not scripted effects, so a worn boiler hit hard enough really does go.

**Reference event: the Crash at Crush** (Texas, 15 September 1896): a publicity stunt in which two uncrewed 35-ton Baldwin 4-4-0s were run into each other head-on at high speed. The railroad's mechanics had said the boilers would not burst; both exploded on impact, throwing iron into the crowd, killing two (three by some accounts) and injuring many (Texas Historical Commission marker text; Wikipedia; Trains, 2021). One modern estimate puts the impact at 1 to 2 million lb. For scale, the whole-train test's 6 mph coupling hits past draft-gear solid already reach 1.3–1.8 million lb in the model, so the impact model works in the right range for such events.

## Material strengths (period figures, for part ratings)

| Material or rule | Figure | Source |
|---|---|---|
| Boiler plate steel | tensile strength **55,000–62,000 psi** | period engineering specification (archive.org, *Engineering Contracts and Specifications*) |
| Wrought iron (bolts, nuts, other wrought iron) | at least **52,000 psi** tensile, elastic limit **26,000 psi** | same |
| Shell plates of unknown strength | **50,000 psi** steel, **45,000 psi** wrought iron | US locomotive boiler rules, 49 CFR 230.26 |
| Boiler working pressure | **P = TS × t × E ÷ (R × FS)**: tensile strength × plate thickness × seam efficiency ÷ (inside radius × factor of safety) | ASME locomotive boiler code L-21 (National Board) |
| Factor of safety | stress not over **¼ of ultimate tensile strength** (safety factor at least **4**; 4.5 for new construction under the later ASME code) | 49 CFR 230.30; ASME |

**Suggested use (not decided; for the wear chat):**
- **Boiler explosion:** a healthy boiler bursts at about **4 × its working pressure** (the safety factor). Tie the boiler's Durability Units to that margin: as plates thin and corrode the effective safety factor slides from 4 toward 1, and **at 1 normal working pressure bursts it**. A collision adds a shock on top through the shared impact measure, so a worn boiler goes first; low water over the firebox crown and stuck safety valves are the other classic causes to consider.
- **Other parts the same way:** rods, crankpins, axles, wheels and couplers each get a strength from their material and size, and the real force (impact, overspeed stress, overload) is checked against it, as already decided for impacts (one ruler, the real force). Worn parts carry a lower effective strength.
- **Show it:** flying debris, steam and scalding water, the wreck staying on the map until cleared; presentation for the art and effects work.
- **How it is shown (direction, user 2026-12-06):** damage is deformed and broken at run time, not hand-modeled: Chaos Destruction for fractures (per-cluster damage thresholds set from the part strengths above), a runtime deformation method for permanent dents, Niagara for debris and steam; the host decides the event, every machine applies it. Details in [[05-Technical/Technical Design Document|Technical Design Document]], "Damage visuals".

## Derailment checks (not wear, for reference)

Rule-based, per truck: **sideways ÷ downward above 0.8 derails, held for 50 ms of game time** (curve force, coupler pull inward, push outward); also tipping and a vertical lift check. Physics on a fixed clock; the host alone decides derailments in multiplayer. The whole-train curve test (Pending Decisions Log) shows uniform trains are safe in ordinary running; an empty car among heavy loads and hard couplings on tight curves can derail.
