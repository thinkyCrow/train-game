---
type: open-items
status: open
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/technical]
created: 2026-12-12
---

# Terrain and map generation – Open Items

Topic note: [[06-Production/Working Record/Topics/Terrain and map generation|Terrain and map generation]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Confirmed and rewritten 2026-12-12 by the claiming chat. Decided that day and recorded in [[05-Technical/Terrain|Terrain]], "Terrain system", and the Decision Log: a terrain mesh of our own for every map (Option B); pad grading is a generator step and Landscape Patch is dropped; Landscape stand-in maps for testing until the generator exists.*

- **Next:** the terrain test, planned as [[06-Production/Experiments/2026-12-12 Runtime terrain|Runtime terrain]] and not built. Its checks, figures and time box were confirmed by the user on 2026-12-12, with an editing step (step 4) added. It is not needed for Prototype 1 and waits until the Unreal project is free (the user, 2026-12-12). It first has to prove that the terrain can hand Lumen its height data ([[05-Technical/Terrain|Terrain]], "Lighting"), then settles how the terrain mesh is built: collision, drawing and detail levels. The minimum spec is open (with Technical design).
- The height data is decided ([[05-Technical/Terrain|Terrain]], "Height data"). Left: which module holds it (suggested `CrowTerrainCore` and `CrowTerrain`; Technical design's), and the compression library for its tiles.
- Where the generator computes its heights is decided ([[05-Technical/Terrain|Terrain]], "Generator: where the heights are computed"). The generator's rules are Map and world design's; its module, and sending tiles to joining players, are Technical design's.
- **An in-game map editor (the user's word, 2026-12-12; an idea, not yet a decision):** editing maps inside the game, feeling like the player is working on their own diorama, in keeping with the model-diorama-builder look. What the editor does and how it feels are Map and world design's and UI's (a line is in Map and world design – Open Items). For this topic: brush edits to the height data, undo, and speed enough to sculpt by hand (step 4 of the terrain test measures it). Decided 2026-12-12: curated maps are hand-edited in this editor ([[05-Technical/Terrain|Terrain]], row "Curated maps"), so a developer version is needed even if players never get it; it needs exact tools for curating (suggestion).
- Which test maps are Landscape stand-ins, starting with Prototype 2's sandbox map, and when the terrain mesh is built.
- PCG and scatter are decided ([[05-Technical/Terrain|Terrain]], "Scatter and PCG"). Left: how the things that matter are drawn, and tree collision at full map scale (with the scatter work).
- Water is decided ([[05-Technical/Terrain|Terrain]], "Water"). Left: switching the Water and Landmass plugins off in `RailroadGame.uproject` when the Unreal project is free (Landscape stays).
- Tunnel portals and interiors, and pick-axe rocks in a track's path, with Track building and terrain (the user's word, 2026-12-12: the only digging is track tunnels; cuts made by track are not terraforming).
- Destructible trees and buildings woken by fields, and saving and syncing their broken state, with Technical design.
- The diorama's table edge.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-12: [[05-Technical/Terrain|Terrain]], "Height data", row "Size" (written for a map of about 4 km), and "Runtime options looked at" (Memory: "the heights stay loaded"). The user decided the map sizes ([[03-Content/Level and Content Design|Level and Content Design]], "Map sizes and terrain"; Decision Log): square, 4 km (63 chunks), 16 km (250 chunks, 16,001 points a side; in 1.0) and 32 km (500 chunks, 32,001 points; a stretch goal). Their heights in 16-bit are 33 MB, 512 MB and 2.05 GB, so keeping all of them loaded holds only for 4 km, and the runtime terrain test covers only 4 × 4 km. *Suggestion from Map and world design, not decided:* full-detail tiles only near players (a train on track needs no ground; walking, wrecks, track laying and scatter happen near players), the lowest detail level of the whole map always loaded (about 8 MB at 32 km), tiles compressed on disk as decided, and a generator that works out the whole map coarsely (say 8 m) and adds the 1 m detail one tile at a time from the seed, so unchanged tiles can be rebuilt instead of stored. Found by Map and world design.
- 2026-12-12: this Open Items file, "Which test maps are Landscape stand-ins, starting with Prototype 2's sandbox map". The user decided Prototype 2's sandbox map ([[03-Content/Level and Content Design|Level and Content Design]], "Prototype 2 sandbox map"; Decision Log): a Landscape stand-in on the 4 km grid, 4,033 points a side, so its heights carry over to our own height data (Z scale 128 per Terrain, "Height data"). The creek is suggested as a plain water plane, the Water plugin being switched off. Found by Map and world design.
- 2026-12-12: this Open Items file, "An in-game map editor (the user's word, 2026-12-12; an idea, not yet a decision)", and [[05-Technical/Terrain|Terrain]], "Terrain system", row "Curated maps" ("Whether players get the editor, and where map editing is allowed ... is Map and world design's"). Decided by the user ([[03-Content/Level and Content Design|Level and Content Design]], "Map editor"; Decision Log): players get the editor, as a mode of its own on map files only (never inside a game), solo for 1.0, editing everything in the map data, with the exact tools in the players' editor; a save's map can be copied in to make a new map. The item can be restated as decided. Found by Map and world design.
