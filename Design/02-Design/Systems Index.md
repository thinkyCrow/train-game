---
type: index
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/design, gdd/systems]
created: 2026-11-26
---

# Systems Index

One note per system, kept in `02-Design/Systems/` and started from the [[Templates/System Design Doc|System Design Doc]] template ([[00-Index/Conventions|Conventions]], "Templates").

The 18 notes below were split out of [[02-Design/Mechanics|Mechanics]] on 2026-12-09, text unchanged (Audit, move plan M-15). Their text keeps its Mechanics headings and has not yet been sorted under the template's headings (Purpose, Rules, Values and formulas and the rest); each section's own "Status" line says how far it is decided. "Depends on" names the other systems each note's own text refers to; "Owner" is the topic whose Scope line covers the system, and "None yet" means no topic's Scope line does (both filled 2026-12-09, Working Record/Decisions, row 38).

| System | Note | Mechanics sections | Status | Depends on | Owner |
|---|---|---|---|---|---|
| Driving controls | [[02-Design/Systems/Driving controls\|Driving controls]] | A1 | draft | Braking; Component maintenance | Operation and physics (control layouts: Accessibility, UI and controls) |
| Braking | [[02-Design/Systems/Braking\|Braking]] | A1b | draft | Component maintenance | Operation and physics |
| Train simulation, wheel slip and sanding | [[02-Design/Systems/Train simulation, wheel slip and sanding\|Train simulation, wheel slip and sanding]] | A1d, A1e, A1c | draft | Derailments and rerailing | Operation and physics |
| Derailments and rerailing | [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]] | A1f, C2, C3 | draft | Driving controls; Firebox, steam and water; Component maintenance; Cargo damage and loss; Loading, unloading and payment | Operation and physics (damage amounts: Wear and damage) |
| Firebox, steam and water | [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]] | A2, A2b, A3, A5 | draft | Driving controls; Component maintenance; Loading, unloading and payment | Operation and physics |
| Fuel and water supply | [[02-Design/Systems/Fuel and water supply\|Fuel and water supply]] | A4 | draft | – | Buildings (where they are generated: Map and world design) |
| On foot and god mode | [[02-Design/Systems/On foot and god mode\|On foot and god mode]] | B1 | draft | – | None yet |
| Component maintenance | [[02-Design/Systems/Component maintenance\|Component maintenance]] | C1 | draft | Driving controls; Train simulation, wheel slip and sanding; Derailments and rerailing | Wear and damage |
| Weather | [[02-Design/Systems/Weather\|Weather]] | C1b | draft | Calendar; Loading, unloading and payment | Weather |
| Calendar | [[02-Design/Systems/Calendar\|Calendar]] | from C1b | draft | – | Calendar |
| Random events | [[02-Design/Systems/Random events\|Random events]] | C1c | draft | – | Events |
| Track | [[02-Design/Systems/Track\|Track]] | D1 | draft | Train simulation, wheel slip and sanding; Derailments and rerailing; Engine houses and buildings | Track building and terrain |
| Engine houses and buildings | [[02-Design/Systems/Engine houses and buildings\|Engine houses and buildings]] | D2, D2b | draft | – | Buildings |
| Buying engines and rolling stock | [[02-Design/Systems/Buying engines and rolling stock\|Buying engines and rolling stock]] | D3 | draft | – | None yet |
| Industries | [[02-Design/Systems/Industries\|Industries]] | E1 | draft | – | Production and prices (layouts: Industries) |
| Loading, unloading and payment | [[02-Design/Systems/Loading, unloading and payment\|Loading, unloading and payment]] | E2, E2b, E2c | draft | Fuel and water supply | Cargo Mini Game (E2, E2c); Loading equipment (E2b) |
| Cargo damage and loss | [[02-Design/Systems/Cargo damage and loss\|Cargo damage and loss]] | E3 | draft | Derailments and rerailing | None yet |
| Passengers | [[02-Design/Systems/Passengers\|Passengers]] | E4 | draft | Loading, unloading and payment | Passengers and mail |

## Dependency notes
Which systems must exist before others can be tested?

## System interaction risks
Where do two systems fight or amplify each other unexpectedly? Log in [[06-Production/Risk Register|Risk Register]].
