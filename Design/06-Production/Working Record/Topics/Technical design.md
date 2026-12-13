---
type: topic
status: claimed
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/technical]
created: 2026-12-09
---

# Technical design

**Kind:** Technical

**Scope:** Architecture: server-authoritative simulation and sync, single player as a local server, cross-play and version matching, content from data files through the mod path, save and mod versioning, the dedicated server package, the build pipeline, and the track data model for prelaid track. Shares ground with [[06-Production/Working Record/Topics/Multiplayer|Multiplayer]] and [[06-Production/Working Record/Topics/Track building and terrain|Track building and terrain]]: sync rules, the track data model.

**Needed by:** First (blocks prototype 1).

## Start reading

- [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]
- [[05-Technical/Networking|Networking]]
- [[05-Technical/Technical Design Document|Technical Design Document]] (blank apart from "Damage visuals")
- [[05-Technical/Data and Save Systems|Data and Save Systems]] (blank)
- [[05-Technical/Tools and Pipeline|Tools and Pipeline]] (blank)
- [[05-Technical/Performance Budget|Performance Budget]] (blank)
- [[06-Production/Road to Playtest|Road to Playtest]] (section 2: foundation tasks)
- [[06-Production/Working Record/Roadmap - Planning Record|Roadmap – Planning Record]]

## Handoffs

- [[06-Production/Working Record/Handoffs/Handoff - Technical design (prototype 1)|Handoff - Technical design (prototype 1)]] (start here: decisions T1–T12)
- [[06-Production/Working Record/Handoffs/Handoff - Market research for Technical design|Handoff - Market research for Technical design]]
- [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]] (section 1: D1, D6, D16, and D4, D7 and D17 with other topics)
- [[06-Production/Working Record/Handoffs/Handoff - UE 5.9 plugins, terrain and wreck physics|Handoff - UE 5.9 plugins, terrain and wreck physics]] (plugins off by default in 5.9; checks in the 5.9 source; Mover declined, the user's word; wreck physics, riding cargo as kinematic bodies and a 100-car cargo network estimate)

## Open items

- [[06-Production/Working Record/Open Items/Technical design - Open Items|Technical design – Open Items]]
- [[06-Production/Working Record/Pending Decisions Log#Handed on by the Wear and damage chat (2026-12-06)|Pending log: Handed on by the Wear and damage chat]]
- [[06-Production/Working Record/Pending Decisions Log#Economy and growth (Economy and growth chat, opened 2026-12-06)|Pending log: Economy and growth]]
- [[06-Production/Working Record/Pending Decisions Log#Loading and capacities (Loading equipment chat, 2026-12-05)|Pending log: Loading and capacities]]

## Rules

- [[06-Production/Working Record/Working Rules|Working Rules]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-06: claimed.
- 2026-12-10: row moved to Start Here – Technical (the user's decision; moved by the Prototype 1 chat). Still claimed.
- 2026-12-10: claim taken over by a new Technical design chat (the user's request); the chat that claimed it on 2026-12-06 decided nothing. Date reset to 2026-12-10.
- 2026-12-11: claim taken over by a new Technical design chat (the user's request), continuing toward Prototype 1. Date reset to 2026-12-11.
- 2026-12-12: claim taken over by a new Technical design chat (the user's request), continuing toward Prototype 1; subject: how the game's systems are split into modules and packaged. Date reset to 2026-12-12.
- 2026-12-12: claim taken over by a new Technical design chat (the user's request), continuing toward Prototype 1; subject: three items left by the module split (how the engine-free test program is built and its test framework, the pattern diagrams for the Technical Design Document, the exact form of the copyright line). Date stays 2026-12-12.
