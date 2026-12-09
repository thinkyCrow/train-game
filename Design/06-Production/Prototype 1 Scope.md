---
type: production
status: draft
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/prototype, gdd/scope]
created: 2026-12-06
---

# Prototype 1 Scope

Written 2026-12-06 by the Roadmap chat. **Decided** items are the user's choices (Decision Log, 2026-12-06); **suggested** items are the Roadmap chat's and still open. Release plan and wider context: [[Game Projects/Railroad Game/06-Production/Scope and Roadmap|Scope and Roadmap]] and the claude.ai project doc *Roadmap – Planning Record*.

## What it has to answer
Write the question before building ([[Game Projects/Railroad Game/06-Production/Prototype Log|Prototype Log]] rules).

| Checkpoint | Question | Passes when (suggested) |
|---|---|---|
| 1a. Drive it together | Does hand-driving a steam engine feel good, firing and water included, and do two players on a dedicated server agree on where the train is and what the controls are set to? | You and one tester can run the oval both ways, climbing and descending, firing by hand, without running out of steam or water by surprise; both clients show the same train position, lever settings, pressure and water level; control locks hold |
| 1b. One haul | Does one load-haul-deliver-get-paid run feel worth doing? | A full run (load, climb, descend, deliver, get paid, run back empty) takes a sensible time and testers want to do another |

## Decided (2026-12-06)

| Item | Decision |
|---|---|
| Track | A basic prelaid oval, driven forwards and back; **no switches** (switches come later) |
| Grades | Grades on **both sides** of the oval, so loaded and empty trains both climb and descend |
| Haul | **One loading platform and one drop-off**, on opposite sides of the oval |
| Driving | The decided force model (Mechanics); **fire and water worked by hand** |
| Engine | **Bell's Gap No. 1** only (Baldwin 0-6-0 with tender, coal). An engine carrying its own fuel and water works the same way with smaller capacities, so one engine is enough; other starters come later from data |
| Multiplayer | Dedicated server with two clients from the start (follows the 2026-12-04 decision) |
| Track system | Prelaid track uses the runtime track system the laying tool will later drive (Roadmap conditions) |
| Test layout | A stretched oval: platform and drop-off on the flat ends at the same height; a **2% hump** (about 300 m up and down) on one side and a **4% hump** (about 150 m up and down) on the other, both about 6 m high; 46 m (150 ft) end curves; about 100 m of flat track at each station; about 1.4 km a lap; Bell's Gap, tender and **3–4 Flat 5** cars (a 4th loaded car puts the train over the 32 t Bell's Gap keeps moving on 4%); one water column and one coal bin |
| Online hooks | **Steam's or Epic's (EOS) online hooks** from prototype 1, to learn the process and have it ready; which one is the Technical design chat's decision (T12) |

## Bell's Gap No. 1 at a glance (from the content notes; they are the authority)

| Figure | Value | Note |
|---|---|---|
| Cylinders, drivers, pressure | 11 × 16 in, 36 in, 125 psi | Engine Data |
| Tractive effort, weight | 5,714 lbf; 33,000 lb (15.0 t) | Engine Data |
| Speeds | Practical 44 mph, integrity 64 mph | Engine Data |
| Hauling benchmark (tonnes kept moving at 5 mph) | 147 t on 1%, 77 t on 2%, 32 t on 4%, 15 t on 6% | Hauling Benchmarks |
| Tender | 750 gal water, 1.35 t coal (estimate) | Purchase Prices |
| Curve limits | Advised 113 ft, practicable 90 ft radius | Engine Data |
| Lengths | Engine ~21 ft 6 in; tender 14 ft 6 in | Engine Data, Purchase Prices |

## In scope

**1a. Drive it together**
- The oval with its grades and curves (curves no tighter than 113 ft radius on the main run)
- Bell's Gap and its tender as separate vehicles on the track; 2–3 cars (suggested)
- Cab controls: regulator, reverser, engine and train brakes, firebox door and shovel, water glass (injector automatic), pressure gauge (direct grab and keyboard / gamepad, per the One-Pager)
- Boiler and fire: Cole's method output, firing by hand, water level, pressure, running low
- Refills (suggested): one water column and one coal bin on the oval, refilled by interacting, no fuel logistics
- Dedicated server (Linux build) and two clients (Windows, and Linux or the Steam Deck); server-authoritative trains with interpolation; control locks (Networking)
- Debug readouts: speed, forces, pressure, water, coupler gaps

**1b. One haul**
- One loading platform with an **endless supply** of one good (suggested; no recipes until prototype 2)
- H1 platform loading (two hand cranes, one-click) from *Loading and Unloading – How It Plays*
- One drop-off that **unloads by button**, paying when goods land in the zone
- A cash counter

## Out of scope for prototype 1
Switches and sidings; track laying; the shop; XP, levels and unlocks; crane tiers above H1 and steam cranes; production and recipes; fuel logistics (Coal deliveries, coaling stations as industries); wear and damage; derailment wrecks beyond stopping the train; other engines and starters; passengers and mail; the map; final models (greybox at real dimensions is enough).

## Suggested, not decided

| Item | Suggestion |
|---|---|
| Two checkpoints | Build 1a first, then 1b on top: networked train physics is the riskiest part |
| Good | One crane-loaded countable good on the Flat 5 cars (to choose with Loading equipment and Freight cars and loads) |
| Models | Greybox shapes built to the real dimensions above |
| Test setup | Run the Linux server build on your own PC (WSL2, Docker or a virtual machine). The online hooks don't host the server, and relaying to dedicated servers is limited, so a home-hosted server still needs one port forward or a private virtual network (e.g. Tailscale or ZeroTier). Zipped builds for invited testers; Steam Playtest once there is a store page |
| Time | Roughly 2–3 months at about 20 h a week, mostly in 1a (rough estimate) |

## Inputs (where to look)
- Driving: [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]] (force model, brakes, curves, sanding); [[Game Projects/Railroad Game/03-Content/Engine Data|Engine Data]]; [[Game Projects/Railroad Game/03-Content/Hauling Benchmarks|Hauling Benchmarks]]
- Loading and unloading: Mechanics E2c (also in the claude.ai project as *Loading and Unloading – How It Plays*)
- Networking: [[Game Projects/Railroad Game/05-Technical/Networking|Networking]] (authority model, replication)
- Not yet designed and needed for 1a: the Technical design chat's architecture, data pipeline and track data model; the cab control layout (Accessibility, UI and controls)

Related: [[Game Projects/Railroad Game/06-Production/Road to Playtest|Road to Playtest]] (written 2026-12-01; being reconciled with the decisions above), [[Game Projects/Railroad Game/02-Design/Core Loop|Core Loop]]
