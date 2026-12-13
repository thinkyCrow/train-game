---
type: open-items
status: claimed
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/world, gdd/levels]
created: 2026-12-09
---

# Map and world design – Open Items

Topic note: [[06-Production/Working Record/Topics/Map and world design|Map and world design]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Confirmed 2026-12-12 by the claiming chat.*

- Spacing between industries and route lengths. Map sizes and the terrain setting are decided ([[03-Content/Level and Content Design|Level and Content Design]], "Map sizes and terrain", 2026-12-12). Terrain levels and transfer stations decided the same day. Towns per size decided the same day. Left: how many industries each size holds (the user's direction: enough to supply every growth step of towns and industries), spacing minimums, producer–consumer distances and presets by size, to be compared on map diagrams first (the user, 2026-12-12).
- The prebuilt map for the demo and Early Access: layout, where industries sit, grades against the 1 / 2 / 4 / 6% benchmarks, reference descents by map size. (Prototype 2's sandbox map, a Landscape stand-in, is decided: [[03-Content/Level and Content Design|Level and Content Design]], "Prototype 2 sandbox map", 2026-12-12.)
- Trip times: Progression's 40-hour level curve rests on guessed trip times. On the 4 km map a typical haul is about 4–7 min one way and corner to corner 12–20 min; the 30–60 min mountain runs fit only the 16 km map (2026-12-12; track 1.4 × the straight line, 15–25 mph).
- Map rules: stamp mills by flowing water (Pending log, directions from the user).
- Geological zones: six zones decided 2026-12-13 (Level and Content Design, "Map generator"). Left: how much of the map each zone covers; whether a plan of plains, hills and mountains shapes the heights (the user's idea); named deposits later. Presets against the user's direction that every map can supply every growth step: [[06-Production/Working Record/Handoffs/Handoff - Map and world design, continuing the generator rules|the handoff of 2026-12-13]].
- Settlement widths: Village to Town by step decided 2026-12-13; Town to City (450 → 1,000 m) open.
- Industry footprints: redefined 2026-12-13 (buildings, storage, platforms, track and upgrade plots only); the sizes and growth steps are to be re-stepped, by size class. Placement against settlements and settlement size by ground decided 2026-12-13. Open: the rule against short trips, same-industry spacing, the 4 km Mountainous map (the user's comment was cut off). Two City-capable settlements and one settlement a quarter on the 4 km map decided 2026-12-13; 16 and 32 km open. Taller mountains (400 / 750 / 1,300 m) and landforms (basins, gorges, benches, mesas, saddles) under trial in the map explorer; above 655.35 m needs a change to Terrain's height data.
- From Economy and growth: at least three scenic areas on every map; reserved upgrade spots at industries and settlements. (Transfer stations settled 2026-12-12: Level and Content Design, "Map generator".)
- From Freight cars: scenic areas picked at map generation; hazards the cupola view flags (suggestion).
- Whether a map comes with any track already laid (a starting yard, say); track is otherwise saved with each game, not with the map (raised 2026-12-12 with the map editor).

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-09: Pending Decisions Log, "Handed on by the Freight cars chat (2026-12-06)", row "Scenic areas": at least three on every map is decided, but it still holds how many beyond three, how big and where. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-10: the map's height data. Every ground-height query now goes through one function (Technical Design Document, "Track data model"; Decision Log, 2026-12-10). For prototype 1 Unreal's landscape answers it; later it is meant to read the map's own height data plus edit layers, with the original never changed. What that height data is, and its format (with T7), are yours to settle. Found by the Track and test oval chat.
- 2026-12-12: from Terrain and map generation, decided by the user ([[05-Technical/Terrain|Terrain]], "Terrain system"; Decision Log, 2026-12-12): every map, curated ones included, is generator output on one terrain mesh of our own; pad grading is a generator step (Landscape Patch is dropped), so the generator's rules need to say which placed things get a graded pad and how big; until the generator exists, test maps may be Landscape stand-ins. Suggestion, not decided: pick the map's grid to match a Landscape size (4,033 points a side at 1 m is 4.032 km, 16.26 km²), so stand-in and hand-edited maps go in and out of the editor without resampling. Found by the Terrain and map generation chat.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From the branch table, "Open items it inherits"

Row heading: Map and world design (NOT STARTED; **next pick**, user's preference 2026-12-06)

Brainstorm ideas 12–15 touch this row: see *Brainstorm Record – Ideas Only*. From the One-Pager and Road to Playtest: a tabletop diorama of 16 km² minimum with several towns and cities; a few curated maps plus a generator; rolling hills for mixed grades; map size, spacing and route lengths (open); map rules (stamp mills by flowing water, Pending log). The prebuilt map for the demo and Early Access: layout, where industries sit, grades against the 1 / 2 / 4 / 6% benchmarks, reference descents by map size, a prototype test loop. Map size and trip times also feed Progression (the 40-hour curve rests on guessed trip times). Needed well before track building. Layouts of the industries themselves are in Industries. World Bible, Narrative Outline, Characters Index and Level and Content Design are blank templates that fit here (setting and places, not story). Roadmap order: before the vertical slice
