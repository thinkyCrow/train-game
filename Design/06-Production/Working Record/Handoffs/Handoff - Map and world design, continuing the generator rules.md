---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Map and world design
for: Map and world design
tags: [gdd/production, gdd/handoff, gdd/world, gdd/levels]
created: 2026-12-13
---

# Handoff: Map and world design, continuing the generator rules

From the **Map and world design** chat of 2026-12-12 to 13 to the next **Map and world design** chat, 2026-12-13. The user works through items one at a time, with options and a recommendation for each, and wants only what they decide recorded; everything else is labeled a suggestion.

**Decided** items are recorded in the design notes and the Decision Log; everything else here is a suggestion for the receiving chat to settle with the user.

## Decided (for context)

| Item | Where recorded |
|---|---|
| Map sizes: square, 4 / 16 / 32 km (63 / 250 / 500 chunks), picked by a setting; 16 km in 1.0; 32 km a stretch goal | [[03-Content/Level and Content Design\|Level and Content Design]], "Map sizes and terrain" |
| Terrain a setting of its own, heights scaled to size; levels Gentle / Rolling hills (default) / Mountainous with starting height ranges | Same section |
| Prototype 2 sandbox map: 4 km Landscape stand-in, hub and branches, 1 / 2 / 4 / 6% grades, test-placeholder industries | Level and Content Design, "Prototype 2 sandbox map" |
| In-game map editor: a mode of its own on map files only, solo for 1.0, everything in the map data editable, exact tools for players, a save's map copyable into it | Level and Content Design, "Map editor" |
| Transfer stations: two, on opposite edges, at every size | Level and Content Design, "Map generator" |
| Towns per map: 3–4 / 6–8 / 10–12 | Same table |
| Settlement footprints: Village 200 m, Town 450 m, City 1,000 m across | Same table |
| One supplier per input; feeder ratios set rates only, not placement; one of each industry for now | Same table |

## For you to decide

In the order the user was working. Item 4 of the claim prompt ("the generator's rules") was split into 4a (towns, industries, spacing, presets), 4b (pads and water) and 4c (scenic areas, trees and rocks that matter).

| Item | Notes (suggestions unless marked) |
|---|---|
| **Geological zones (the user's ask, 2026-12-13)** | Come up with zones that decide which industries sit near one another (for example forest, coal measures, ore-bearing hills, farmland, river flats), and add them to the map explorer below. Inputs: the families and goods tree, "fiber regions" (Cotton in the South, Flax in the North) and "one fuel route per smelting area" in the Production and prices handoff; stamp mills by flowing water (Pending log, directions from the user) |
| Settlement footprints in the explorer | Replace the single town slider with the decided Village / Town / City sizes. Open: whether the generator keeps the City footprint clear from the start (reserved plots sized for the largest stage, brainstorm handoff) |
| 4a, still open | (2) spacing minimums (town to town 1.5 km, town to industry 500 m, industry to industry 400 m, 200 m from the edge, transfer station 1 km from a town were offered); (3) producer to consumer distance (a floor of 1.2 km and a band of 0.3–0.6 × the side were offered); (4) presets, and industries per map size. **The user's direction (2026-12-12):** every map has enough industries to supply every growth step of its towns and industries. It clashes with the Starter preset (3 chains); options put to the user: A coverage on every map, presets add chains on top; B presets limit growth; C coverage only from Standard up. Not yet answered |
| 4b, not started | Which placed things get a graded pad and how big (industries, settlements, yards, transfer stations; footprints for Large industries are Industries' to give); the user's idea that the generator finds a flat-enough spot for each transfer station; rivers and lakes (where, how many by size; stamp mills by flowing water) |
| 4c, not started | Scenic areas: at least three on every map is decided; how many more, how big, where (Pending log row "Scenic areas", Audit W-01). Which trees and rocks matter to play. Possible conflict: the starting kit's axe clears trees, brush and bushes from track paths, while Terrain puts small bushes in PCG dressing |
| Not yet recorded | The user's word of 2026-12-12 that players get a map generator in the game alongside a few curated maps (UE 5.9 plugins handoff). Asked twice in this chat, not answered |
| Other open items | Whether a map comes with track already laid; trip times against Progression's level curve; see [[06-Production/Working Record/Open Items/Map and world design - Open Items\|Map and world design – Open Items]] |

## The map explorer

A rough planning tool built in this chat: `06-Production/Working Record/Scripts/map_explorer_2026-12-12/` (`map_explorer_widget.html` and a README). It is an HTML fragment for the chat visualizer; re-show it, then change it. Nothing in it is a decided rule unless Level and Content Design says so. The user asked for these features along the way, all in the current version: chains picked one by one or by preset; one of each industry per industry set (raise the industry-sets slider for more); rough terrain, lakes and rivers; a "cover every growth step" option with a coverage panel; zoom and pan with labels; hover info.

## Replies

Written by the receiving chat, dated.

- 2026-12-13, Map and world design: claimed. Decided: geological zones, option B (six zones); the map generator in the game with curated maps and the editor, 1.0 or later; Village to Town widths by step (+50 / +50 / +150 m). Recorded in Level and Content Design, "Map generator", and the Decision Log.
