---
type: open-items
status: open
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/mechanics, gdd/technical]
created: 2026-12-09
---

# Track building and terrain – Open Items

Topic note: [[06-Production/Working Record/Topics/Track building and terrain|Track building and terrain]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Rewritten by the owning chat 2026-12-11, after the user's opening list was settled.*

**The user's opening list is settled (2026-12-11).** Every item on it is decided in Track, D1, and every stand-in on the Prototype 1 test layout is replaced by a rule or figure (spacing 4.0 m, turnout No. 6, switch zones at the clearance point, easements by curve speed, 500 m vertical radius, bank from the twist limit). What is left is below.

**Left open (2026-12-11; Track, D1):**

- Flattest and Straightest as further choices for which found route wins: the user's idea, not decided (Shortest is decided as the start).
- Bridges, left open for now (not in Prototype 1; user): amounts of wood and steel; how materials and explosives reach the site; explosive amounts for tunnels; size caps (the user's figures so far: timber trestles up to 60 m long and 40 m tall; iron and steel viaducts up to 600 m long and 120 m tall); where each kind may be built (the chat's suggestions: timber for dry crossings only, or on ground or shallow water with iron and steel for deep water and wide gaps; a depth figure can be found later); bridges across huge spans as map landmarks. A later cost for track itself is the user's idea, not decided. Touches Economy and growth and Industries.
- The track build UI (inputs and screens for the tool) is "a separate chat" (user); a line is in Accessibility, UI and controls – Open Items.

**Carried from before:**

- The One-Pager MVP and Road to Playtest still put track laying in the early stages; the Roadmap chat is reconciling them with the prelaid-track decision. Also with Roadmap: whether cuts, fills and tunnels are in 1.0 (the user's aim).

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-10: "Open now", Track shape and storage (brainstorm idea 8). How track shape is stored is now decided in the track data model: a plan and a profile for each segment, each a list of elements, with straight, arc and constant grade as the first kinds, and kinds that can be added (Technical Design Document, "Track data model"; Decision Log, 2026-12-10). It is close to idea 8's option (c). Idea 8 itself stays open and yours: which shapes are allowed and how players lay them. Nothing outside the track system reads the elements, so a different answer changes only the inside of the track system. Found by the Track and test oval chat. **Answered in part 2026-12-11:** which shapes are allowed is decided (Track, D1, "Shapes track may be made of"; Decision Log): only the model's element kinds, no splines unless a reason is found where one must be used. The connecting piece and the no-kink rule are decided too (Track, D1, "Connecting to existing track, and no kinks"; Decision Log, 2026-12-11). Still to settle for idea 8: what each laying tool asks for and shows.
- 2026-12-10: "Open now", Terrain approach (tunnels). The user's take, said in the Track and test oval chat and **not decided**: there is one ground height (the surface) and the track has its own height, so a tunnel is found by comparing the two along a track, and a large enough difference with the track below the ground means a tunnel belongs there. Not needed for prototype 1. The ground-height function is decided (Technical Design Document, "Track data model"): one function for every query, answering for the surface only. Found by the Track and test oval chat.
- 2026-12-11: Track, "Tipping on curves" (superelevation). A stand-in on the prototype 1 test layout that is yours to replace (Decision Log, 2026-12-11): 3° of bank (about 2 inches of rail elevation on 3 ft gauge) on the east 46 m end curve only, rising and falling along its 20 m easements; balanced for about 11 mph. The west end curve has easements and no bank and the siding's turnouts have neither, so bank and easement can each be compared alone. Also from the user (not decided): a worry that auto-resolved track must never meet other track at a kink, as it can in Railroads Online. The track data model cannot store a kink inside a segment, and a file whose segment ends do not line up in direction at a node fails its load check. Found by the Track and test oval chat. **The kink worry is answered 2026-12-11** (Track, D1, "Connecting to existing track, and no kinks"; Decision Log): the builder never lays a piece that is not in line at both ends. The twist limit is decided (0.15° per metre) and sets the test layout's bank at 3.0° over its 20 m easements; the default and maximum bank are still to settle.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From the branch table, "Open items it inherits"

Row heading: Track building and terrain (NOT STARTED)

Brainstorm ideas 7 and 8: track shape and storage (surveyed straights, arcs and spirals with standard turnouts suggested), laying tools (live radius, grade and length; lock radius, hold grade, parallel offset), switches; terrain approach; deformation and tunnels as a stretch goal or post-launch, launch designed for it (narrows the "no terraforming" rule on purpose). Inputs in *Brainstorm Record* and *Technical Handoff*. Track is free (Core Loop). ⚠️ The One-Pager MVP and Road to Playtest still put track laying in the early stages; the Roadmap chat is reconciling them with the prelaid-track decision. Roadmap order: **last system** (decided); only the track data model is needed earlier, from Technical design, plus an earlier tech spike
