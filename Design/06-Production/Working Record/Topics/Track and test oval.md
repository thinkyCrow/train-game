---
type: topic
status: claimed
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/technical]
created: 2026-12-10
---

# Track and test oval

**Kind:** Technical (build)

**Scope:** The runtime track system for prelaid track, and the Prototype 1 test oval built with it: track stored as segments in a graph with their connections; grade, curvature and elevation per segment, independent of the ground; one function for every ground-height query; the lookup that turns a distance along the track into a 3D position and rotation; saving and replicating track data. Built so the laying tool can later drive the same system (Roadmap conditions). The data model itself (T6) moved to this topic from [[06-Production/Working Record/Topics/Technical design|Technical design]] on 2026-12-10 (the user's decision); how players lay track and which shapes are allowed belong to [[06-Production/Working Record/Topics/Track building and terrain|Track building and terrain]]; the oval's figures belong to [[06-Production/Working Record/Topics/Roadmap|Roadmap]] (Prototype 1 Scope). Train physics is with [[06-Production/Working Record/Topics/Train solver|Train solver]].

**Needed by:** Prototype 1 (checkpoint 1a).

## Start reading

- [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]: "Test layout" and "Decided"
- [[02-Design/Systems/Track|Track]]: curve resistance, curve limits, tipping and superelevation, rail and railhead width
- [[06-Production/Working Record/Roadmap - Planning Record|Roadmap – Planning Record]]: "Conditions for prelaid track"
- [[05-Technical/Networking|Networking]]: clients know the track layout; live updates give positions along it
- [[03-Content/Engine Data|Engine Data]], "Curve limits" (Bell's Gap: advised 113 ft, practicable 90 ft), and [[03-Content/Car Prototypes|Car Prototypes]], "Curve limits" (Flat 5)

## Handoffs

- [[06-Production/Working Record/Handoffs/Handoff - Technical design (prototype 1)|Handoff - Technical design (prototype 1)]]: T6 and section 4, the test layout
- [[06-Production/Working Record/Handoffs/Handoff - Market research for Technical design|Handoff - Market research for Technical design]]: section 2b, terrain deformation later (elevation stored apart from the ground; one ground-height function)
- [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]]: D7 (owned by other topics; the oval needs its answer)

## Open items

- [[06-Production/Working Record/Open Items/Track and test oval - Open Items|Track and test oval – Open Items]]

## Rules

- [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]]
- [[06-Production/Working Record/Working Rules|Working Rules]]
- [[00-Index/Conventions|Conventions]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-10: note created by the Prototype 1 chat on the user's word; not yet claimed.
- 2026-12-10: claimed. T6, the track data model, is settled here with the user (moved from Technical design the same day).
