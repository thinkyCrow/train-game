---
type: topic
status: claimed
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/prototype]
created: 2026-12-09
---

# Prototype 1

**Kind:** Production and technical

**Scope:** Building Prototype 1 (checkpoints 1a and 1b) in the Unreal project at `N:\RailroadGame\Game`: checking the design against what the build needs, listing what is missing, setting up the project and building it. It decides nothing another topic owns. What the build tests belongs to [[06-Production/Working Record/Topics/Roadmap|Roadmap]] (Prototype 1 Scope); the architecture and decisions T1–T12 to [[06-Production/Working Record/Topics/Technical design|Technical design]]; cab controls and screens to [[06-Production/Working Record/Topics/Accessibility, UI and controls|Accessibility, UI and controls]]; co-op rules to [[06-Production/Working Record/Topics/Multiplayer|Multiplayer]]; the driving, loading and content values to their own topics. What this topic finds missing goes on its Open Items list with the owning topic named.

**Needed by:** Prototype 1.

## Start reading

- [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]: what the build tests, the test layout, what is in and out
- [[06-Production/Prototype Log|Prototype Log]]: the two questions the build answers, and the prototype rules
- [[05-Technical/Technical Design Document|Technical Design Document]] ("Architecture overview", "Major modules", "Train physics", "Track data model", "Train and track contract") and [[05-Technical/Networking|Networking]]: modules, authority model, replication, message schema, sessions
- [[05-Technical/Data and Save Systems|Data and Save Systems]] (static game data, item IDs, the save) and [[05-Technical/Tools and Pipeline|Tools and Pipeline]] (build script, engine-free test build, reference results, debug tools)
- [[02-Design/Mechanics|Mechanics]] (the hub), then these system notes: [[02-Design/Systems/Driving controls|Driving controls]] (force model), [[02-Design/Systems/Train simulation, wheel slip and sanding|Train simulation, wheel slip and sanding]], [[02-Design/Systems/Braking|Braking]], [[02-Design/Systems/Firebox, steam and water|Firebox, steam and water]], [[02-Design/Systems/Fuel and water supply|Fuel and water supply]], [[02-Design/Systems/Track|Track]], [[02-Design/Systems/Derailments and rerailing|Derailments and rerailing]] (rolling resistance, couplers and draft gear, wheel climb), [[02-Design/Systems/Loading, unloading and payment|Loading, unloading and payment]] (E2c, and the platform cranes in E2b). Derailments and rerailing has a "Prototype 1" section (checks, stop and reset, the wreck after 1a); Firebox, steam and water has the fire and boiler formulas (A2b) and the firewood values
- [[03-Content/Engine Data|Engine Data]] (*Eureka*'s rows, Cole's method; *Eureka* replaced Bell's Gap No. 1 for Prototype 1 on 2026-12-10), [[03-Content/Purchase Prices|Purchase Prices]] (its tender), [[03-Content/Car Prototypes|Car Prototypes]] and [[03-Content/Rolling Stock|Rolling Stock]] (Flat 5; Logs), [[03-Content/Hauling Benchmarks|Hauling Benchmarks]]
- [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]], Replies: the answers since Prototype 1 Scope was written (2026-12-06), which Scope does not yet show
- `06-Production/Working Record/Scripts/`: the calculations the values rest on, usable as reference results for the build

## Handoffs

- [[06-Production/Working Record/Handoffs/Handoff - Technical design (prototype 1)|Handoff - Technical design (prototype 1)]]: written for Technical design; read for the fixed constraints, T1–T12, the test layout and the tester setup
- [[06-Production/Working Record/Handoffs/Handoff - Market research for Technical design|Handoff - Market research for Technical design]]: section 1, content loaded through the mod path from the first prototype
- [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]] (written by this topic, 2026-12-10)

## Open items

- [[06-Production/Working Record/Open Items/Prototype 1 - Open Items|Prototype 1 – Open Items]]

## Rules

- [[06-Production/Working Record/Working Rules|Working Rules]]
- [[00-Index/Conventions|Conventions]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-09: row added to Start Here and claimed (the user opened this chat for Prototype 1; no existing topic covers building it). Readiness check done: the driving, loading and content values are ready; the full build waits on the items in Open Items, first of all decisions T1–T12 and the cab controls.
- 2026-12-10: row moved to Start Here – Technical (the user's decision).
- 2026-12-10: Train solver and Track and test oval rows added to Start Here – Technical (the user's decision); the other build parts listed in Open Items.
- 2026-12-13: claim taken over by a new Prototype 1 chat (the user's request); date reset to 2026-12-13. Open Items rewritten against current decisions (answered: D1 with T1–T12, D3, D4, D6, D7, D9, D10, D11, D16, most of D17, the contract and the modules; left: D2, D5, D8, D12, D13, D14, D15, the ghost train, the switch throw, the 1b coal engine); the readiness handoff given a status table; lines left in Roadmap and Train solver – Open Items. Start Here – Technical's "Waits on" cells left as they are (the user).
