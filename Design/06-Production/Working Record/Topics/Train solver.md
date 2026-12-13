---
type: topic
status: open
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/technical]
created: 2026-12-10
---

# Train solver

**Kind:** Technical (build)

**Scope:** The per-car train simulation in code: each car a mass moving along the track, couplers with slack, draft gear and damping, the forces on each car (the regulator and reverser force model, grade, curve resistance, rolling resistance and air drag, brakes, grip, wheel slip and sanding), the fixed physics clock and substeps, and the rule-based derailment checks. Checked against the vault's calculation scripts. It decides no values: they belong to [[06-Production/Working Record/Topics/Operation and physics|Operation and physics]]. The architecture it follows (T2, T5, T7) belongs to [[06-Production/Working Record/Topics/Technical design|Technical design]]. Track data and the car's 3D position from the track lookup are with [[06-Production/Working Record/Topics/Track and test oval|Track and test oval]]; replication, the boiler and fire, and the cab are later build work listed in [[06-Production/Working Record/Open Items/Prototype 1 - Open Items|Prototype 1 – Open Items]].

**Needed by:** Prototype 1 (checkpoint 1a).

## Start reading

- [[02-Design/Systems/Train simulation, wheel slip and sanding|Train simulation, wheel slip and sanding]]: the per-car model (A1d), wheel slip (A1e), the grip table (A1c)
- [[02-Design/Systems/Driving controls|Driving controls]]: the force model (lever to cutoff, push from cutoff, regulator, speed factor, steam use)
- [[02-Design/Systems/Braking|Braking]]: shoe friction curve, braking ratios, the automatic air model, brakes travelling along the train
- [[02-Design/Systems/Derailments and rerailing|Derailments and rerailing]]: rolling resistance and air drag (Davis), starting resistance, couplers and draft gear (C3), wheel climb with its 50 ms hold, impacts
- [[02-Design/Systems/Track|Track]]: curve resistance, curve limits, tipping
- [[02-Design/Systems/Firebox, steam and water|Firebox, steam and water]], "Power at speed": Cole's speed factors and the fade
- [[03-Content/Engine Data|Engine Data]] (Bell's Gap No. 1 rows, Cole's method, braking ratios), [[03-Content/Hauling Benchmarks|Hauling Benchmarks]], [[03-Content/Car Prototypes|Car Prototypes]] (Flat 5)
- [[05-Technical/Networking|Networking]]: what the server simulates and what clients draw
- Reference results in `06-Production/Working Record/Scripts/`: `bench.py`, `b2.py`, `new.py`, `speed_model.py`, `cutoff.py`, `airdrag.py`, `descent_test.py`, `train_slack_sim.py`, `curve_train_sim.py`

## Handoffs

- [[06-Production/Working Record/Handoffs/Handoff - Technical design (prototype 1)|Handoff - Technical design (prototype 1)]]: section 2, "Train model" and "Physics clock"; T5
- [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]]: D3, D6, D9, D10 (owned by other topics; the solver needs their answers)

## Open items

- [[06-Production/Working Record/Open Items/Train solver - Open Items|Train solver – Open Items]]

## Rules

- [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]]
- [[06-Production/Working Record/Working Rules|Working Rules]]
- [[00-Index/Conventions|Conventions]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-10: note created by the Prototype 1 chat on the user's word; not yet claimed.
