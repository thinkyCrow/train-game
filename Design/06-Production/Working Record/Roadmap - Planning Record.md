---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/scope]
created: 2026-12-04
---

# Roadmap – Planning Record

**Vault copy, 2026-12-09:** copied in from the claude.ai project doc of the same name (audit decision 3). This vault note is the only copy since the project doc was removed on 2026-12-09 (Working Record/Decisions, row 35).

Started 2026-12-04 by the roadmap chat. This chat plans process, phases and milestones only; design and development happen in other chats. Only decided items are recorded as decisions; suggestions are labeled.

## Decided (2026-12-04)

| Item | Decision |
|---|---|
| Team | Solo developer with AI assistance |
| Hours | 20 h per week to start (varies) |
| Engine | Unreal Engine source build (needed for dedicated servers); UE 5 or UE 6 still to choose |
| Release path | Demo → Early Access → 1.0 |
| Core loop | Driving the trains and delivering goods. Track building is supplementary: it gives players freedom to drive where they want |
| Demo content | Less content than Early Access |
| Platforms wanted | Windows, Mac, Linux, Steam Deck; VR secondary. User has a Mac for development and testing |
| Platform build plan | Build Windows, Linux and Mac from the start. Priority: Windows, then Linux (also covers Steam Deck), then Mac lowest |
| Cross-play | Considered from the start, across all platforms |
| Multiplayer | From day 1, with dedicated servers |
| Server hosting | Players host and run dedicated servers themselves, Minecraft-style |
| Early Access content | About 25% of the assets, engines included: enough for variety, not the full range |
| Early Access roster display | Placeholders show what the full version will include, so the roster doesn't look shallow |
| Early Access levels | EA stops at the lower levels. Priority is hooking players with the gameplay loop ("no amount of content can fix a broken gameplay loop") |
| Prelaid track | Prototypes use prelaid track. Everything that can be tested on prelaid track is prototyped first |
| Track building | Deferred as long as possible; likely the last system prototyped and developed, because it depends on the map, terrain and other features |
| Release stages (2026-12-06) | Features are sorted into release stages instead of cut; every system keeps being designed, accepting rework; built so systems can be added after launch; new ideas default to after 1.0. Draft stage placements and slip list in the vault's Scope and Roadmap (for the user to adjust). Decided within it: industry growth up to Medium at Early Access, Large at 1.0; basic passengers at Early Access (settlement growth needs them); settlement growth up to Town at Early Access, City and bigger at 1.0+ |
| Target dates | Under review (2026-12-04): the demo → EA → 1.0 timeline may need adjusting. Earlier targets were EA about Dec 2027 and 1.0 about Dec 2028 |

## Open (suggestions, not decided)

| Item | Note |
|---|---|
| Timeline options | Suggestion. A: demo mid/late 2027, EA Dec 2027, 1.0 Dec 2028 (tight). B: demo about Dec 2027 (the "working release in a year"), EA about mid 2028, 1.0 about mid/late 2029. Variant of either: EA launches on a prebuilt map and track building arrives as an EA update. Demo timed to a Steam Next Fest |
| Demo with or without track building | Leaning without (follows from the core loop decision; to confirm): an operating demo on a prebuilt railroad |
| Loop gate | Because the core loop is driving and delivering, the "loop is fun" gate can be judged on prelaid track |
| UE 5.8 or UE 6 | UE 6 early access targeted end of 2027, full release 12–18 months later. Suggestion: build on 5.8 source, UE 6 checkpoint when its early access lands |
| Track building latest start | Suggestion: set a latest-start date counted back from EA (or from the first EA update that adds it), and check it at the go / no-go checkpoint |
| Track building tech spike | Suggestion: one short, throwaway technical test earlier (runtime track mesh generation, network sync, a terrain cut if idea 7 stays alive) to retire tech risk without committing to a design |
| Track cost in the economy | Withdrawn (2026-12-06): the vault's Core Loop already says track is free |
| Mac cost deferral | Suggestion. Early (cheap): engine compiles on the Mac, every plugin checked for Mac and Linux support, no Windows-only code, a Mac smoke-test build at each milestone. Deferred until the first public Mac build: Apple Developer account, signing and notarization pipeline, Metal bug fixing, Apple Silicon performance tuning, Mac controller and input checks, Mac Steam depot. Mac could join at EA rather than the demo |
| Mac at EA | Suggestion: Mac can still move to 1.0 at the go / no-go checkpoint if it costs too much. VR after 1.0 |
| Cross-play basics | Suggestion: one server build for every client, strict version match on join, server-authoritative simulation (train physics on the server), Steam accounts as the identity on all three platforms, plus a mixed-platform test session at every milestone |
| Single-player architecture | Suggestion: single-player runs a local server in the background (as Minecraft does), so there is one code path |
| Server package | Suggestion: headless server build on SteamCMD, config file, direct connect plus server list, admin commands, world saves on the server, version check on join |
| Go / no-go checkpoint | Suggestion: about six months in (around June 2027), check real progress against the targets |
| Design scope freeze | Suggestion: branch chats limit detail work to EA-scope content |

## Design readiness for prototyping (suggestion, 2026-12-04)

The tech foundation and a networked driving prototype can start now: the driving model (regulator and reverser force model, power at speed, air drag, brakes, curve limits) is already decided. Most open branch work is tuning data or content and can wait, provided numbers live in data tables.

| When | Design needed | Source |
|---|---|---|
| Before prototype 1 (train on prelaid track, replicated) | Player presence is mostly decided already (One-Pager: on-foot character, god mode, first-person cab, entering an engine; Multiplayer and Social Design: co-op driving rules; focus model 2026-12-05); details only. Network topology settled (dedicated servers; Networking updated 2026-12-06). Prototype 1 scope written (06-Production/Prototype 1 Scope.md). Track data model only: segments, switches, connections, grade and curve stored per segment | Multiplayer; Technical design (no chats) |
| Before prototype 2 (core loop: load, haul, deliver, get paid, on prelaid track) | Direction on Economy and growth (ideas 1, 3, 6, 14, 15) and Cargo by weight and volume (ideas 4, 5, 10); the loading minigame as the player does it (**done 2026-12-06**: *Loading and Unloading – How It Plays*, Mechanics E2c); a one-page loop definition with "is it fun" test questions | Brainstorm A and B; Loading equipment |
| Before track building (last system) | Map and terrain approach; terrain deformation yes / no / later (idea 7; user's aim: stretch goal or post-launch, launch designed for it); track shape and storage (idea 8); track-laying rules (switches, grade and curve limits in play; track is free per Core Loop) | Track building and terrain (not opened) |
| Deferrable | Engine and car sourcing details beyond the 2–3 prototype engines and a few cars; prices, XP curve, crane tier thresholds; levels past the EA cut; tank cars, passengers, mail, cabooses; building prices; most recipes; parked ideas; presentation and customization; VR | All seven branch chats |
| Before the vertical slice | The prebuilt map; industry layouts (platforms, tracks per platform, widths, chute spacing) | Map and world design; Industries (no chats) |
| Before the demo | Tutorial and onboarding; UI, controls and Steam Deck readability; accessibility basics; difficulty presets | Accessibility, UI and controls; Difficulty dial and settings (no chats) |

### Prototype 1 scope (user's choices 2026-12-06; written to the vault 2026-12-06: 06-Production/Prototype 1 Scope.md, Decision Log, Prototype Log)

| Item | Choice |
|---|---|
| Track | A basic prelaid oval, driven forwards and back; no switches (switches later) |
| Haul | One loading platform and one drop-off on opposite sides of the oval |
| Driving | The decided force model; fire and water worked by hand |
| Engine | Bell's Gap No. 1 (0-6-0 + tender, coal) only; the user's reasoning: an onboard engine works the same way with smaller fuel and water capacities. Other starters later from data |
| Grades and layout | Decided 2026-12-06: stretched oval, platform and drop-off on the flat ends at the same height; 2% hump (about 300 m up and down) on one side, 4% hump (about 150 m) on the other, both about 6 m high; 46 m end curves; about 100 m station tangents; about 1.4 km a lap; Bell's Gap, tender and 3–4 Flat 5 cars; one water column and one coal bin |
| Online hooks | Decided 2026-12-06: Steam's or Epic's (EOS) online hooks from prototype 1, to learn the process and have it ready; which one is T12 for the Technical design chat. Neither hosts the server, so a home-hosted dedicated server still needs a port forward or a private virtual network |
| Blockout models | Not now (user, 2026-12-06); graybox at real dimensions is enough. Reference rule: public-domain sources and vault dimensions; modern photos only to compare proportions and shape (Decision Log) |
| Multiplayer | Dedicated server with two clients from the start |
| Suggested (not decided) | Two checkpoints: 1a drive it together, 1b one haul; graybox models at real dimensions; endless supply at the platform and a paying drop-off (no recipes until prototype 2); a water column and coal bin for refills; one crane-loaded good in one level 1 car type |

### Conditions for prelaid track (suggestion)

- Prelaid track is placed with the same runtime track system the laying tool will later drive (whichever track shape idea 8 settles on, in a track graph), not baked static meshes, so nothing is thrown away.
- Track data is saveable and replicable from the start, even though early track never changes during play.
- Track elevation is stored independently of the ground, and ground height is read through one function (Technical Handoff, 2b), so terrain deformation can be added later.
- The test map includes a loop with 1 / 2 / 4 / 6% grades and a range of curves, matching the hauling benchmarks.
- The prototype terrain may be throwaway until the map, terrain and deformation decisions are made.
- The core loop (driving and delivering) can be judged on prelaid track.

## Vault conflicts this chat must reconcile (found 2026-12-06; not decided)

The vault's production notes were written on 2026-12-01, before this chat's decisions. They belong to this chat.

| Where | What the vault says | Conflicts with |
|---|---|---|
| Decision Log | **Done 2026-12-06:** 15 rows and 2 reversed decisions written; Networking topology, One-Pager and Home platform lines, and the Scope and Roadmap capacity and release plan updated | — |
| Road to Playtest | Track laying in the first playtest; listen server; dedicated server and mixed goods listed as "later"; several data gaps since closed | Prelaid track, track building last, dedicated servers; mixed loads decided 2026-12-05 |
| One-Pager; Core Loop; Scope labels (decided 2026-12-01) | Stages: tech prototype → first playtest → MVP; MVP includes track laying; platform PC | This chat's prototype 1 / prototype 2 / vertical slice / demo / EA / 1.0; track building last; Windows, Linux, Mac, Steam Deck |
| Pending log, "Scope order" | MVP (one engine type) is smaller than the first playtest (four starters) | Needs one ordering |
| One-Pager | Console release nice to have, cross-platform; scenario / career mode later | Not in the roadmap yet |
| Scope and Roadmap; Risk Register; Prototype Log; Playtest Plan | Blank templates | Owned by this chat |

## Chats not yet started (as of 2026-12-06)

**Next pick: Map and world design** (user's preference, 2026-12-06: the map has come up in many chats). Ten topics were still unselected that evening: Map and world design, Difficulty dial and settings, Industries, Audio, Passengers and mail, Buildings, Art direction and asset pipeline, Business and launch, Presentation and customization, Track building and terrain. The table below is from earlier in the day; see Start Here for which have since started.

Started so far (11): Operation and physics; Tank cars and liquids; Progression; Freight cars and loads; Engines and tenders; Loading equipment; Production and prices; Market research; Legal ("Game copyright and trademark issues"); Game design brainstorm; Roadmap. Checked against every project doc, chat and the vault on 2026-12-06. Branch lists that are now clear or nearly clear: Engines and tenders (only the SV No. 18 purchaser-index check), Loading equipment, Tank cars and liquids (waiting on Legal and Freight), Operation and physics (open list finished 2026-12-06; next is starting Wear and damage).

Owned by this Roadmap chat, not a new branch: the vault's empty production templates (Scope and Roadmap with the MVP and cut lists, Risk Register, Playtest Plan, Prototype Log).

"When needed" is a suggestion against the prototype plan above, not a decision.

| Chat | Named in | Holds | When needed (suggestion) |
|---|---|---|---|
| Technical design | Technical Handoff | Architecture, server authority and sync, data-driven content and mods from day one, save and mod versioning, build pipeline for three platforms | Before prototype 1 (first) |
| Multiplayer | Working Record; Networking topology updated 2026-12-06 | Player presence (on foot, cab, camera with the focus model), several players on one train, shared industry progress, 16-player sessions, sync release gates | Before prototype 1 |
| A. Economy and growth (renamed 2026-12-06) | Brainstorm Record; Brainstorm Handoff | Ideas 1, 3, 6, 14, 15: off-map supply or interchange, pay by price and distance, machinery deliveries, industry growth, settlement growth | Before prototype 2 (direction); growth stages weigh on EA scope and art |
| B. Cargo by weight and volume | Brainstorm Record | Ideas 4, 5, 10 (idea 2 already taken up by Loading equipment). May fold into the Loading equipment chat | Before prototype 2 |
| Wear and damage | Wear and Damage Handoff; Working Record | Wear rates, failure curve numbers, repair prices, couplers in or out, hot boxes | After the core loop works; before the demo if wear is in it |
| Accessibility, UI and controls | Brainstorm Record; market gaps #3, #4; vault UI-UX and Controls templates (blank) | HUD presets, colorblind rules, rebinding, controller and Deck layouts, cab controls (direct grab for VR later), switch heads-up, map switching, in-world catalogue and encyclopedia, tutorial | Starts during prototype 2; before the demo |
| Difficulty dial and settings | Design Pillar 3; One-Pager MVP | Presets from the sliders decided across chats, fail states by difficulty, assist overlays | Before the demo |
| Industries | Loading equipment chat; *Loading and Unloading – How It Plays* | Industry layouts, platforms per good, a track per platform, platform widths, chute spacing, stores in tonnes | Before the vertical slice, with Map and world design |
| Audio | Brainstorm Record (idea 9) | Generated sound, swappable whistle source, the common rival failures to beat | Basic sound before the demo |
| Buildings | Working Record (branch, no chat) | Building and engine house prices against $2,000 starter cash; possible lever tower | Before EA (prices only need placeholders earlier) |
| Passengers and mail | Working Record (branch, no chat) | Pacing, small passenger-line cars, caboose records desk | Before EA, if passengers are in EA scope |
| Presentation and customization | Brainstorm Record; gaps #2, #16 | Presets, parts swaps, weathering, livery editor stretch goal, lived-in world levels 1–3 | After the demo; parts of it for EA |
| Track building and terrain | Brainstorm Record (ideas 7, 8) | Track shape and storage, laying tools, terrain approach, deformation later | Last system; a tech spike earlier |

Suggested additions from planning:

| Chat | Why | When needed (suggestion) |
|---|---|---|
| Map and world design | The demo and EA need a prebuilt map well before track building. The vault already has map aims (One-Pager: 16 km² minimum diorama, several towns; Road to Playtest: curated maps plus a generator) and blank World Bible and Level Design notes | Before the vertical slice |
| Art direction and asset pipeline | Vault Art note is a blank template. Assets are the main remaining cost (25% for EA); style, level of detail, modular parts for swaps, buy or commission or make | Before asset production starts, after the loop is proven |
| Business and launch | 07-Business holds Market Analysis; the rest is blank. Store page, wishlists, Next Fest timing, price, DLC policy, community | Store page by mid-2027 |
