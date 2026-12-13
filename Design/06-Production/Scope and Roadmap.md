---
type: production
status: draft
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/scope]
created: 2026-11-26
---

# Scope and Roadmap

## Available capacity
Hours per week: about 20 to start (varies) | Calendar window: Early Access about Dec 2027, 1.0 about Dec 2028 (**under review**) | Team: solo, with AI assistance

## Release plan (decided 2026-12-04, Roadmap chat)
| Item | Decision |
|---|---|
| Release path | Demo → Early Access → 1.0; the demo has less content than Early Access |
| Engine | In [[05-Technical/Technical Design Document\|Technical Design Document]], "Engine and tooling" (moved there 2026-12-09) |
| Platforms | In [[05-Technical/Technical Design Document\|Technical Design Document]], "Platforms and target specs" (moved there 2026-12-09) |
| Multiplayer | From day 1; dedicated servers hosted by players, Minecraft-style |
| Core loop | Driving and delivering; track building is supplementary |
| Prototypes | Prelaid track; track building is likely the last system built |
| Early Access scope | About 25% of the assets, with placeholders for the rest; stops at the lower levels |
| Stage names (2026-12-09) | Prototype 1 → Prototype 2 → Vertical slice → Demo → Early Access → 1.0. "MVP", "tech prototype", "first playtest", Alpha and Beta are retired (Working Record/Decisions.md, decision 5) |

Open items and suggestions: [[06-Production/Working Record/Roadmap - Planning Record|Roadmap – Planning Record]] (Working Record).

## Milestones
| Milestone | Goal | Exit criteria | Target date | Status |
|---|---|---|---|---|
| Prototype 1 | Drive it together (1a), then one haul (1b), on a prelaid oval | See [[06-Production/Prototype 1 Scope\|Prototype 1 Scope]] | | Scoped 2026-12-06 |
| Prototype 2 | The full core loop on prelaid track: load, haul, deliver, get paid, buy | Playable [[02-Design/Core Loop\|Core Loop]], 3 external playtests | | |
| Vertical slice | One polished representative slice | Slice looks and plays like final | | |
| Demo | Public demo; less content than Early Access | | | |
| Early Access | About 25% of the assets, lower levels | | | |
| 1.0 | Full release | [[06-Production/Release Checklist\|Release Checklist]] green | | |

## Features by release stage

**Decided (user, 2026-12-06):** features are sorted into release stages rather than cut. Every system keeps being designed in the notes, accepting that some designs will be reworked or scrapped later; the game is built so systems can be added after launch. New ideas go to **After 1.0** by default unless the user moves them up.

**The stage placements below are a draft by the Roadmap chat (2026-12-06), for the user to adjust.** The test for each: does it make load–drive–deliver better at that stage?

| Feature | Stage (draft) | Owner chat | Why that stage |
|---|---|---|---|
| Driving model, firing and water by hand, real fuel pools | Prototype 1 | Operation and physics; Engines and tenders | The core feel; prototype 1 tests it |
| Dedicated server, two clients, Steam or EOS hooks | Prototype 1 | Technical design; Multiplayer | Decided for prototype 1 |
| One platform (H1 hand cranes), one drop-off, cash | Prototype 1 | Loading equipment | Prototype 1b |
| Content loaded from data through the mod path | Prototype 1 | Technical design | Costly to retrofit |
| 2–3 production chains, pay per delivery, simple shop, coupling and switching | Prototype 2 | Economy and growth; Production and prices | The full core loop |
| All four starters and the level 1–2 cars | Prototype 2 | Engines and tenders; Freight cars and loads | Choice at the start of the loop |
| XP, levels and unlocks (lower levels) | Demo | Progression | A reason to keep hauling |
| Cargo minigame: chutes, spouts, mixed loads, balance view | Demo | Cargo Mini Game; Loading equipment | One of the clearest unique features |
| Small prebuilt map | Demo | Map and world design; Industries | Something to show |
| Tutorial, core HUD and controls, Steam Deck readability | Demo | Accessibility, UI and controls | First-time players |
| Difficulty presets (cozy to punishing) behind a simple setup screen | Demo | Difficulty dial and settings | Keeps it "pick up and drive" |
| Basic audio (chuff, whistle, brakes, couplers) | Demo | Audio | Driving feel |
| Crane tiers H2–H5 and the steam upgrade | Early Access | Loading equipment; Progression | Progress through the lower levels |
| One full prebuilt map; more industries and chains | Early Access | Map and world design; Industries | Room for the loop |
| About 25% of the roster, with placeholders for the rest | Early Access | Art direction | Decided 2026-12-04 |
| Industry growth up to **Medium** (Small → input store → output store → Medium) | Early Access (**decided 2026-12-06**) | Economy and growth | Proves the mechanic with one stage of growth buildings per industry |
| Full multiplayer: permissions, ownership, companies | Early Access | Multiplayer | Multiplayer from day 1 |
| Wear and damage, basic (Durability Units, derailments, repairs) | Early Access | Wear and damage | Stakes for the punishing end of the dial |
| Buildings and prices; caboose desk and waybills | Early Access | Buildings; Freight cars and loads | Supports the loop |
| Track building (basic placement, no terraforming) | Early Access launch or an early EA update (open) | Track building and terrain | Decided: the last system built |
| Mac build | Early Access, or 1.0 at the go / no-go checkpoint | Technical design | Decided: lowest platform priority |
| All 30 levels and the full roster | 1.0 | Engines and tenders; Freight cars and loads; Art direction | Assets fill in after EA |
| Industry growth to **Large** (the steps after Medium) | 1.0 (decided 2026-12-06) | Economy and growth | Second stage of growth buildings |
| Settlement growth up to **Town** (Village → Town, with the steps between; the combination depot splits into freight and passenger depots) | Early Access (**decided 2026-12-06**) | Economy and growth; Passengers and mail | Mirrors industry growth to Medium; basic passengers feed it |
| Settlement growth to **City** and beyond (city depot stages, the hub) | 1.0 or later (decided 2026-12-06) | Economy and growth; Passengers and mail; Buildings | Largest buildings and stations |
| Basic passengers | Early Access (**decided 2026-12-06**) | Passengers and mail; Freight cars and loads | Needed for settlement growth (user). What "basic" covers is a draft: coaches carrying passengers between stations at the base fare, boarding at the decided 1.5 s each |
| Passengers beyond basic: fare tiers, parlors and observation bonus, mail, living-cargo losses | 1.0 (draft) | Passengers and mail; Freight cars and loads | Builds on basic passengers |
| Weather and spoilage risk by car type | 1.0 | Cargo Mini Game; Freight cars and loads | Depth for min-maxers |
| Catastrophic events (boiler explosions, break-in-two) | 1.0 | Wear and damage | Builds on basic wear |
| Wreck monuments: the stand-in (sunk in the ground under a dust cloud) | 1.0 | Wear and damage | User: the stand-in will do for launch |
| Customization: wood and stain presets, text slots, parts swaps, weathering | 1.0 | Presentation and customization | Polish and identity |
| Lived-in world, levels 1–2 | 1.0 | Presentation and customization | Atmosphere |
| Several curated maps | 1.0 | Map and world design | Replay value |
| Full accessibility options | 1.0 | Accessibility, UI and controls | Release quality |
| Wreck monuments: dynamic wrecks, memorial sites, craters | After 1.0 | Wear and damage; Track building and terrain | Flavor, not focus |
| Terrain deformation from track: cuts, fills and tunnels the track generates (not terraforming, which stays out) | After 1.0 (stretch goal) | Track building and terrain | User's aim |
| Livery editor; Steam Workshop | After 1.0 | Presentation and customization; Technical design | User's aim |
| Lived-in world, level 3 | After 1.0 | Presentation and customization | — |
| Map generator | After 1.0 | Map and world design | Large job |
| Train cranes, wrecking cranes included | After 1.0 | Loading equipment; Wear and damage | Decided 2026-12-05 (loading) and 2026-12-09 (recovery): not slated for 1.0 |
| VR; consoles; scenario / career mode; diesels expansion | After 1.0 | Business and launch; Technical design | Decided or stated as later |
| Signals and dispatching, timetables, other parked ideas | After 1.0 (parked) | — | Parked |

## Slip list
Draft (Roadmap chat, 2026-12-06). When time runs short, these move to the next stage first, in this order:
1. Wreck monument stand-in (1.0 → after 1.0)
2. Customization beyond presets (1.0 → after 1.0)
3. Settlement growth to City (1.0 → after 1.0); to Town (EA → 1.0) only after industry growth has moved
4. Passengers beyond basic (1.0 → after 1.0)
5. Industry growth to Medium (EA → 1.0)
6. Track building (EA launch → EA update)
7. Mac (EA → 1.0)

## Scope guardrails
- New features require removing something of equal size, or a [[06-Production/Decision Log|Decision Log]] entry.
- Anything not serving a pillar goes to the "later" list.

## Later / maybe list
(Ideas parked, not rejected.)

## Estimates vs actuals
| Task | Estimate | Actual | Lesson |
|---|---|---|---|

Full task list toward Prototype 2: [[06-Production/Road to Playtest|Road to Playtest]]

Related: [[06-Production/Risk Register|Risk Register]], [[07-Business/Budget and Schedule|Budget and Schedule]]
