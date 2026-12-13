---
type: content
status: draft
stage: production
solo-essential: false
tags: [gdd/content, gdd/levels]
created: 2026-11-26
---

# Level and Content Design

Owned by the [[06-Production/Working Record/Topics/Map and world design|Map and world design]] topic (repurposed 2026-12-09, Working Record/Decisions.md, decision 6). The maps. **Started 2026-12-12** (map sizes and the terrain setting).

## Map list
| Map | Size | Towns and cities | Main grades | Release stage | Status |
|---|---|---|---|---|---|
| Prototype 2 sandbox (Landscape stand-in, test only) | 4 km (4,033 points a side) | One town with the main yard | 1, 2, 4 and 6% | Prototype 2 | Layout, industries and grades decided 2026-12-12 ("Prototype 2 sandbox map") |

## Map sizes and terrain

Decided 2026-12-12 by the user (Decision Log). The height grid each size follows (1 m, whole 64 m chunks plus one point) is in [[05-Technical/Terrain|Terrain]], "Height data".

| Item | Decision |
|---|---|
| Shape | **Square,** always (the user) |
| Sizes | **Three, picked by a setting when a map is made (the user's idea):** the table below. A side of exactly 4 km would be 62.5 chunks; 63 is the nearest whole-chunk size that keeps the 16 km² minimum ([[02-Design/Progression and Economy\|Progression and Economy]], "The map"), and it is also a standard Landscape size, so a stand-in test map's heights carry over without resampling |
| Terrain | **A setting of its own, separate from size, with the height range scaled to the map's size (decided 2026-12-12, the user; option D).** A rougher setting means steeper ground at every size, not only taller: the generator gives a small map less height than a large one at the same setting, so every pairing of size and terrain can be driven (switchbacks on small rough maps). Why: climbing 400 m at the default 4% steepest grade takes about 10 km of track, more than a 4 km map's side. Rejected: terrain tied to size (4 and 16 km rolling hills, 32 km mountains, as in the brake rule's examples); a free setting with the same heights at every size; the roughest setting only from 16 km. The levels, their names and their heights at each size are open (with the generator's rules); *suggestion:* Gentle / Rolling hills / Mountainous, Rolling hills the default, and the brake rule's 150 m and 400 m ([[02-Design/Systems/Braking\|Braking]], "Downhill reference descents") as the Rolling hills and Mountainous heights on the bigger maps |

| Size | Chunks a side | Grid points a side | Side | Area | Heights, 16-bit, uncompressed | Release stage |
|---|---|---|---|---|---|---|
| 4 km | 63 | 4,033 | 4.032 km | 16.26 km² | 33 MB | With the prebuilt maps ([[06-Production/Scope and Roadmap\|Scope and Roadmap]]) |
| 16 km | 250 | 16,001 | 16.000 km | 256 km² | 512 MB | **1.0** (the user) |
| 32 km | 500 | 32,001 | 32.000 km | 1,024 km² | 2.05 GB | **Stretch goal** (the user) |

**Terrain levels (starting values, decided 2026-12-12, the user):** three levels, Rolling hills the default. The height range is the highest point minus the lowest; all fit the 655 m the height data holds. The brake rule's 150 m and 400 m are the 16 km Rolling hills and Mountainous values.

| Level | 4 km | 16 km | 32 km |
|---|---|---|---|
| Gentle | 40 m | 80 m | 100 m |
| Rolling hills (default) | 100 m | 150 m | 200 m |
| Mountainous | 200 m | 400 m | 600 m |

How the bigger maps' heights are held (only the 4 km map's can all stay loaded) is Terrain and map generation's; a suggestion from this topic is in [[06-Production/Working Record/Open Items/Terrain and map generation - Open Items|Terrain and map generation – Open Items]].

## Prototype 2 sandbox map

Decided 2026-12-12 by the user, from this topic's suggestions (Decision Log). A **Landscape stand-in test map** ([[05-Technical/Terrain|Terrain]], "Terrain system", row "Landscape as a stand-in"): labeled as a stand-in and never shipped. Prototype 2 is the full core loop on prelaid track, with external playtests ([[06-Production/Scope and Roadmap|Scope and Roadmap]]). *Suggestion:* its layout may later be rebuilt in the map editor as a curated map.

| Item | Decision |
|---|---|
| Size | **The 4 km grid: 4,033 points a side (4.032 km),** so its heights carry over to our own height data without resampling (a Landscape at a Z scale of 128 matches the height step: Terrain, "Height data"), and the trip times measured on it are real 4 km figures. Rejected: a 2 km grid (1,985 points), less to build but not a game size |
| Layout | **Hub and branches:** the town and main yard near the middle of the west half, each route built around one grade, so playtest results read cleanly and trains switch and run around at the hub. Rejected: a large loop with the industries along it; one line end to end |
| Industries (test placeholders) | **Logging Camp** in the northeast hills, **Sawmill** by the creek southeast of the yard, **Coal Mine** in a side valley southwest of and below the yard, and the town's **Freight House** as the buyer. Goods: Logs, Lumber and Timber, Coal, all carried in level 1 cars. Chains: Logs → Sawmill → Lumber to the town; Coal to the town. A Small Coal Mine needs props, Timber or Logs ([[03-Content/Goods and Production\|Goods and Production]]), supplied from the camp or the Sawmill, so the coal chain closes on the map (the user raised the mine's inputs). For testing only (the user): which industries Prototype 2 has stays with Roadmap and Industries |

**Grades (decided):**

| Route | Track | Grade | Loaded trains | Loaded 5-ton cars a starter can pull (*Eureka* to *Bully Boy*) | One way |
|---|---|---|---|---|---|
| Town – Sawmill (Lumber) | 1.6 km | 1% | Lumber climbs to the town | 21–36 | 2–4 min |
| Sawmill – Logging Camp (Logs) | 3.2 km | 2%, in stretches of at most 0.8 km with level breaks; about 50 m in all | Logs come down | 10–20 | 5–8 min |
| Town – Coal Mine, direct | 1.2 km | 4% for 0.5 km (20 m) | Coal climbs | 3–9 | 4–5 min |
| Town – Coal Mine, bypass | 1.7 km | 2% for 1.0 km | Coal climbs; props come down | 10–20 | 3–5 min |
| Test spur from the yard | 0.3 km | 6% (18 m) | None | 1–5 | – |

Cars at about 6.4 t loaded (Flat 5, 1.8 t empty, plus 4.5 t), from [[03-Content/Hauling Benchmarks|Hauling Benchmarks]]; times at 15–25 mph. The rules behind the table:
- **Loaded trains go down grades of 2% or less only.** The level 1–2 cars have hand brakes only, and hand brakes hold 2% on the reference descents ([[02-Design/Systems/Braking|Braking]]). Each 2% stretch is at most 0.8 km, the reference descent on a 4 km map (0.2 × the side). So props for the Coal Mine go down the bypass.
- **4% is climbed loaded and descended empty.** Short and steep against long and gentle is the choice on the coal line, and the starters differ most there.
- **6% carries no loads:** a test spur for driving, wheel slip and braking, with empty cars.

*Suggestions, not decided:* a passing loop with a water tower halfway along the logging line (remote passing loops may have one: [[02-Design/Progression and Economy|Progression and Economy]], "The map"); at the yard a water tower, the pre-stocked coaling tower, a woodshed, an engine house and a wye, so wood and coal starters can both run; a wye at the camp; curves no tighter than every starter's advised radius; the creek as a plain water plane, since the Water plugin is being switched off.

## Map editor

Decided 2026-12-12 by the user, from this topic's options (Decision Log). The editor should feel like the player is working on their own diorama (the user's idea, 2026-12-12; [[01-Concept/Design Pillars|Design Pillars]], Pillar 2). Curated maps are hand-edited in it ([[05-Technical/Terrain|Terrain]], "Terrain system", row "Curated maps"). How it looks and is worked is Accessibility, UI and controls'; brushes, undo and speed are Terrain and map generation's.

| Item | Decision |
|---|---|
| Where editing is allowed | **A mode of its own, on map files only.** From the main menu a player opens a map, generated or curated, on the table and edits it; a game is started on a finished map, and from then on that map is fixed for the save. Editing a map before a game is making a different map, so nothing can be cheesed and the terraforming cut ([[01-Concept/Design Pillars\|Design Pillars]], feature table) stands; it also keeps the rule that the base map never changes in play (Terrain, "Height data", row "Layers"). Rejected: editing inside games with a creative or free-build setting on; editing anywhere |
| Solo or shared | **Solo, on the player's own machine,** for 1.0. Maps are shared afterwards as files (the Workshop after 1.0). Edits already travel as the seed plus the changed tiles, so shared editing could be added later without changing the file. Rejected for now: editing together on a server |
| What can be edited | **Everything in the map data:** heights, the paint layer, water, the trees and rocks that matter, and where towns, industries, yards, transfer stations and scenic areas sit. Moving a site re-grades its pad. Placement is checked against the generator's rules (spacing, every chain completable) with a warning, not a block. Track is not map data (it is saved with each game). Rejected: ground only (heights, paint and water) |
| Maps already in use | **A save's map can be copied into the editor to make a new map; the save itself never changes** (the user). A game in progress is never edited |
| Exact tools | **In the players' editor, one editor for everyone:** a height set to a number, a straight line graded at a set percentage, the grade shown. *Suggestion:* shown as period surveyor's tools (a level, grade stakes, a transit), perhaps in an advanced panel. Rejected: developers only |

## Map layout principles
Grades, route lengths, curves, scenic areas, and room for industries and settlements to grow. Follow the [[01-Concept/Design Pillars|Design Pillars]].

## Map generator
Rules, seeds and constraints (Road to Playtest: curated maps plus a generator). Where the generator computes its heights, and the rules for identical results: [[05-Technical/Terrain|Terrain]].

| Rule | Decision |
|---|---|
| Towns per map | **3–4 on a 4 km map, 6–8 on a 16 km map, 10–12 on a 32 km map (decided 2026-12-12, the user's figures),** after comparing densities on a rough map tool. Fewer towns than area alone would give, so the bigger maps keep wide open stretches |
| Settlement footprints | **Village 200 m across, Town 450 m, City 1,000 m (decided 2026-12-13, the user's figures),** in keeping with frontier settlements of the period. **A settlement widens as its growth steps fill (decided 2026-12-13, the user's figures), Village to Town: +50 m for the freight depot step, +50 m for the passenger station step, +150 m for the size step** (200 → 250 → 300 → 450 m; the steps are the slot pairs and the remaining slots in [[02-Design/Progression and Economy\|Progression and Economy]], "The steps between sizes"). Town to City (450 → 1,000 m) is open. Whether the generator keeps the bigger footprint clear from the start (reserved plots sized for a later stage) is open |
| Suppliers per input | **One supplier for each input is enough; the feeder ratios are not a placement rule (decided 2026-12-13, the user).** The ratios ([[06-Production/Working Record/Handoffs/Handoff - Production and prices updates for other chats\|Production and prices handoff]], "Feeder ratios") set input and output rates only: an industry that needs two suppliers for its full seasonal output runs below it with one. For now the generator places one of each industry; more copies come only from a deliberate count setting (how many per map size is open) |
| Industry footprints | **What a footprint holds (decided 2026-12-13, the user): the buildings, storage, platforms and the track they need, plus pre-claimed plots for the upgrade buildings to grow into, which the player cannot build over; no perimeter of empty land.** Kept trim so sites place easily. **The sizes are to be re-stepped under this definition (the user, 2026-12-13):** the figures first recorded the same day (works 250 / 400 / 550 m and mines 200 / 275 / 350 m across, +50 m and +25 m at each growth step) were whole-facility sizes and will shrink, and small buildings such as a printing house or brewery need far less than a steel works. The steps are the industry growth steps in [[02-Design/Progression and Economy\|Progression and Economy]]. How buildings sit inside a footprint is Industries' |
| Industries and settlements | **Where each industry sits against settlements (decided 2026-12-13, the user, from this topic's suggestion):** in town: Printing House, Brewery, Coach Works; at the edge: Foundry, Metalworks, Machine Shop, Cannery, Dairy, Brickyard, Automobile Works, Paper Mill, Soap Works; away from settlements: Sawmill, Smelter, Refinery, Stamp Mill, Charcoal Kiln, farms and ranches; by their resource (zones): the mines, Logging Camp, Limestone Quarry, Oil Field, Pumping Station, Seed House. Industries not listed are open. **Industries at the edge have their own platforms and never overlap a settlement's footprint or the ground kept for its growth (decided 2026-12-13, the user),** so they never encroach on the centre and their platforms stay in use. **In-town industries have no platform of their own: their inputs are delivered to, and their outputs dispensed from, the settlement's depots (decided 2026-12-13, the user);** a Brewery's Beer is shipped from the town's freight depot. How the depots take and hand out these goods is Production and prices' and Economy and growth's (handed on in their Open Items) |
| Settlement size by ground | **A settlement can grow only as large as the flat, dry ground around it allows (decided 2026-12-13, the user, from this topic's suggestion): mean slope across the footprint at most 3.5% for a City, 5% for a Town, 8% for a Village,** and no more than a little water inside it. A settlement on rough mountain ground stays a Village; cities sit in basins, on valley floors and at mountain feet. Measured on the map explorer's coarse grid; to check on real height data |
| Own products and growth | **A settlement gains nothing from a good it makes itself (decided 2026-12-13, the user's idea): delivering to a settlement a growth good that one of its own industries produces earns no pay, no experience and no growth progress there.** Example: a City with a Brewery gets nothing from Beer delivered to it, so its Beer has to go to another settlement. The generator therefore leaves every settlement able to fill its growth slots from goods made elsewhere. Open: whether an industry at the settlement's edge counts as its own (suggestion: yes, like one in town). The rule's wording in Progression and Economy is Economy and growth's (handed on in its Open Items) |
| Store goods by settlement size | **How many kinds of store goods a settlement's industries may make depends on the largest size its ground allows (decided 2026-12-13, the user's idea): none for a Village, 1 for a Town, 2 for a City.** The Village → Town step still takes 1 store-goods slot as decided ([[02-Design/Progression and Economy\|Progression and Economy]], "Industry and settlement growth", settlement growth slots), filled from elsewhere; Beer counts as food or store goods. *Consequence found by this topic, not decided:* with the rule above and the diversity minimum (Town → City needs two different store goods), a City making 2 kinds needs 2 more kinds from elsewhere, and Books, Soap and Beer make only 3; so on 16 and 32 km maps a City can make only 1 kind until the Distillery, Textile Mill or Furniture Works go in. Open: whether the Brewery counts as a store-goods maker for this limit |
| Cities on the 4 km map | **Two settlements on ground that lets them grow to a City, and each settlement in its own quarter of the map; the rest are sized by the ground where they land (decided 2026-12-13, the user).** The two cities can trade each other's own goods (row "Own products and growth"). 16 and 32 km maps: open |
| Logging Camp and Sawmill | **Always joined without a bridge (decided 2026-12-13, the user):** no river, lake or gap between them that would need a bridge or trestle, because bridges take Timber, which the Sawmill makes ([[02-Design/Systems/Track\|Track]], "Bridges"). Why: players are never soft-capped by rivers and gaps. The starting town need not be reachable at level 1 |
| Growth variety on the 4 km map | **On 4 km maps the growth steps need fewer different goods (decided 2026-12-13, the user's idea): 2 building supplies, 2 foods, 1 fuel, 1 store good, and Stagecoaches and Automobiles count as one transport category,** so a small map can supply every step without every chain. 16 and 32 km maps keep the diversity minimum as decided ([[02-Design/Progression and Economy\|Progression and Economy]], "Growth categories"), with both vehicles. The rule's wording in Progression and Economy is Economy and growth's (handed on in its Open Items) |
| Generator in the game | **Players get a map generator in the game, alongside a few curated maps and the map editor ("Map editor") (decided 2026-12-13, the user; the user's word of 2026-12-12, [[06-Production/Working Record/Handoffs/Handoff - UE 5.9 plugins, terrain and wreck physics\|UE 5.9 plugins handoff]]),** in 1.0 or later; which release stage each arrives in is Roadmap's. A curated map can be a generated map the user liked, saved and edited by hand |
| Geological zones | **Six zones decide where producers and mines sit (decided 2026-12-13, the user's idea; option B):** the table below. Works (Smelter, Foundry, Metalworks, the factory trades, the food works, the Refinery) have no zone and sit near their suppliers. Rejected: four broad zones (river flats, farmland and range, forest, highlands), which put coal and ore on the same ground; no zones. **Named deposits inside a zone** (a coal seam, a copper lode for each mine; option C) can be added later on top of these zones without changing them. Open: how much of the map each zone covers, and whether a plan of plains, hills and mountains comes first and shapes the heights (the user's idea, 2026-12-13); the map explorer's shares are suggestions |
| Transfer stations | **Two on every map, on opposite edges, at every map size (decided 2026-12-12, the user;** two on opposite edges was decided 2026-12-06 in Economy and growth, [[02-Design/Progression and Economy\|Progression and Economy]], "Off-map supply"). *The user's idea (2026-12-12), not yet decided:* the generator finds a spot on each edge flat enough for the station, to settle with the pad rules |

**Geological zones (decided 2026-12-13, option B).** Industries not named in Goods and Production's families are not placed by zone.

| Zone | Ground | Industries placed there |
|---|---|---|
| River flats | Flat ground beside the larger rivers and lakes | Pumping Station, Brickyard (clay), Sawmill or Paper Mill (or Forest) |
| Farmland | Plains | Seed House, Grain Farm, Orchard, Hop Farm, Produce Farm, Fiber Farm, Dairy, Chicken Farm, Hog Farm |
| Rangeland | Drier plains and low hills away from water | Cattle Ranch, Sheep Ranch |
| Forest | Hills and mountain slopes | Logging Camp, Charcoal Kiln, Sawmill, Paper Mill |
| Coal measures | Foothill basins (sedimentary rock) | Coal Mine, Limestone Quarry, Oil Field, Brickyard |
| Ore-bearing hills | Mountains | Iron, Copper, Silver-Lead, Zinc and Gold Mines; the Stamp Mill below them by water (the water rule is open) |

## Tutorial and onboarding
Owned by Accessibility, UI and controls; note here what the maps must provide for it.

## Content budget
Maps per release stage. Tie to [[06-Production/Scope and Roadmap|Scope and Roadmap]].
