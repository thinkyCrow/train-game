---
type: topic
status: open
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/technical]
created: 2026-12-12
---

# Terrain and map generation

**Kind:** Technical

**Scope:** How the ground is built and drawn in Unreal: the terrain system (Landscape, Mesh Terrain, or a terrain mesh of our own built from the map's height data), World Partition for game maps, PCG for generating and dressing maps, whether maps are generated in the editor or inside the game, water, destructible world props (trees and buildings woken by fields), and the technical path for track-made tunnels, cuts and broken rock after 1.0. It decides no map content: size, towns, industries and the generator's rules are with [[06-Production/Working Record/Topics/Map and world design|Map and world design]]. How track is laid, and which tunnels and cuts the track makes, are with [[06-Production/Working Record/Topics/Track building and terrain|Track building and terrain]]. The ground-height function and the track data model stay with [[06-Production/Working Record/Topics/Technical design|Technical design]] and [[06-Production/Working Record/Topics/Track and test oval|Track and test oval]].

**Needed by:** Prototype 2 (its sandbox map; One-Pager, "Content for Prototype 2 and the demo").

## Start reading

- [[05-Technical/Terrain|Terrain]]: this topic's design note. The terrain system as decided, what was checked in the 5.9 source, and the runtime options looked at
- [[05-Technical/Technical Design Document|Technical Design Document]], "Track data model", row "Ground height": one function, and the plan for the map's own height data plus edit layers
- [[02-Design/Progression and Economy|Progression and Economy]], "Map direction": 16 km² minimum, curated maps plus a generator
- [[03-Content/Level and Content Design|Level and Content Design]], "Map generator" (blank)
- [[02-Design/Systems/Track|Track]], D1: the grading allowance, and cuts and tunnels for when they ship
- [[05-Technical/Data and Save Systems|Data and Save Systems]], "Save data": maps shared in the game and through the Workshop later (T11)
- [[05-Technical/Networking|Networking]], "Topology": the dedicated server
- [[01-Concept/Design Pillars|Design Pillars]], Pillar 2 (the diorama) and the terraforming row
- [[06-Production/Working Record/Open Items/Map and world design - Open Items|Map and world design – Open Items]]: the map's height data
- [[06-Production/Experiments/2026-12-12 Runtime terrain|Runtime terrain]]: the planned test of the runtime terrain route (not built)

## Handoffs

- [[06-Production/Working Record/Handoffs/Handoff - UE 5.9 plugins, terrain and wreck physics|Handoff - UE 5.9 plugins, terrain and wreck physics]] (sections "Terrain" and "Wreck physics and cargo"; the user's word on maps, PCG and digging)

## Open items

- [[06-Production/Working Record/Open Items/Terrain and map generation - Open Items|Terrain and map generation – Open Items]]

## Rules

- [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]]
- [[06-Production/Working Record/Working Rules|Working Rules]]
- [[00-Index/Conventions|Conventions]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-12: note created by the UE 5.9 plugin review chat on the user's word; not yet claimed.
- 2026-12-12: claimed. First: Option A or B and Landscape Patch with the user, then the runtime terrain options on UE 5.9.
- 2026-12-12: released, Open. Decided with the user and recorded in Terrain and the Decision Log: a terrain mesh of our own for every map (Option B), Landscape Patch dropped with pad grading a generator step, Landscape stand-in test maps until the generator exists, and the lighting plan (Lumen on software tracing as the baseline; the terrain hands Lumen its heights). The runtime terrain test is planned, not built. What is left is in Open Items.
- 2026-12-12: claimed. First: the experiment's draft checks and figures and the in-game map editor's needs with the user, then the open items that do not need the Unreal project (height data, where the generator computes heights, PCG, World Partition, water).
- 2026-12-12: released, Open. Decided with the user and recorded in Terrain, the experiment note and the Decision Log: the terrain test's checks and figures (6 days, an editing step, a slope-aware detail check), curated maps hand-edited in the in-game editor, the lookup's diagonal, slope-and-height ground with a paint layer, the height data, maps rebuilt from the seed with tile checksums and rules for identical math, scatter and PCG, no World Partition, our own water; full voxel terrain not pursued. Lines left for Map and world design and Technical design. What is left is in Open Items.
