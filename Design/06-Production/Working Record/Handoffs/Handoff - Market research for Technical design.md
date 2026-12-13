---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Market research
for: Technical design
tags: [gdd/production, gdd/handoff, gdd/technical, gdd/market]
created: 2026-12-04
source: copied 2026-12-09 from the claude.ai project doc of the same name
---

# Technical Handoff – From Market Research

Started 2026-12-04 by the market research chat, for the **technical design chat** (not yet opened). Nothing here is a design decision: items are the user's stated aims (marked) or market research suggestions. Decided technical items live in *Roadmap – Planning Record* (engine, platforms, dedicated servers, cross-play); this doc adds what the market research found that the technical design should account for from the first prototype.

Related: *Roadmap – Planning Record*, *Market Research – Brainstorm Handoff*, vault notes 01-Concept/Competitive Analysis, Feature Comparison, Century of Steam Profile.

## 1. Mods from day one (user's stated aim, 2026-12-04)

- **User's aim:** design and build the game with mods in mind, so players can add their own assets and systems. Mods and multiplayer are seen as the core of the game's longevity (customization and community). Steam Workshop itself can come after launch.
- **Why it matters (evidence):** GameDiscoverCo's 2025 UGC study (commissioned by mod.io; about 1,200 Steam games with at least $1M in their first month) found games with official UGC support had a 31% revenue advantage after five years (8% in year one), and 75% higher concurrent players after two years and 115% after five on PC. Note the commissioner sells mod tooling.
- **Prototype 1 implication:** if the first prototype is "drive a train from A to B and load and unload a good", its engine, car, good and industry definitions should already load from data files through the same path a mod would use, rather than being hard-coded. Retrofitting this later is far more expensive.

### Can only one player have a mod?

Partly. It depends on the kind of mod. Suggested tiers (not decided):

| Tier | Example | Who needs it | Precedent |
|---|---|---|---|
| Server-only logic | Economy rules, payout tweaks, admin tools | Only the host, if the simulation is server-authoritative (the roadmap's suggestion) | Minecraft server plugins: players join with an unmodified client |
| Content delivered by the server | New engines, cars, goods, maps | Every player, but the server sends it on join so players don't install anything by hand | Hytale's announced approach: join a modded server and receive its content |
| Client-only | Personal UI tweaks, local sound or visual options | Only the player using it | Minecraft client-side mods such as shaders |

Content mods must exist on every machine, because every client has to draw and simulate the new things. The practical answer is automatic delivery from the server, plus strict version matching on join (already in the roadmap's cross-play suggestions).

### Things the mod design needs early

- Versioned formats for saves, mods and maps, so shared content keeps working across updates.
- A clear line between data (tables, assets) and code (systems); decide what code mods can do and how they are sandboxed.
- Mod content must flow into the in-game encyclopedia automatically (the encyclopedia is meant to be generated from the game's own data; user's aim from gap #1).
- Server delivery of content mods must work on all target platforms (Windows, Linux, Mac; Steam Deck).

### Mod tier refinements (from the discussion, 2026-12-04)

- Server-only mods work as long as the client already knows how to show the result (new prices or rules using existing things). Anything that needs new things on screen, new UI or new kinds of data must also reach the client. If clients predict physics locally for smoothness, server-side rule changes to physics will cause visible corrections.
- Client-only mods work as long as they only change what that player sees or hears and send nothing new to the server. Hosts may still want to block some, e.g. ones that reveal information the design hides (the maximum safe speed is deliberately not shown).
- Content (assets) must be on every machine; deliver it automatically on join.

### DLC in multiplayer (question raised by the user, 2026-12-04)

How other games handle paid content in multiplayer:

| Model | Example | Trade-off |
|---|---|---|
| Host's DLC defines the session | Paradox grand strategy games; Sins of a Solar Empire II | Friends play together easily; fewer people buy (players say so) |
| Everyone must own the DLC that is active | Anno 1800 (the host picks which DLC are active) | Splits groups by ownership |
| Assets in everyone's install, ownership gates buying or using | Common pattern for cosmetics and vehicles | Fits our profile rule: unlocks affect buying, not use, and a player can share stock with others |

Suggestion (not decided): ship DLC assets in every install so every player can see and drive them, and gate only the in-game purchase by ownership. This matches the existing rule that unlocks affect buying, not use, and avoids paid assets ever needing server delivery.

**User's stated aim (2026-12-04, not decided):** this third model fits best ("someone will break it, but whatever"). Keep the game and its paid content inexpensive; no prices set. Rival price points are in vault note 07-Business/Market Analysis (build-and-drive games $30–40, tycoons $50, small newcomers $14–20).

Railroads Online's DLC history: the Pioneer DLC (Bell's Gap 0-6-0, a depot building, a skin) went free to Early Access players; the $4.99 Explorer DLC at 1.0 drew complaints that it should have been folded in.

## 2. Shareable content (user's ideas, 2026-12-04)

- Maps could be shareable. A full map editor is not committed; it's an idea.
- Liveries: to be revisited. The user is wary of moderation. Market research note: moderation only becomes necessary when designs reach strangers (public server lists, Workshop sharing, consoles); private games among friends need none, whatever the drawing technique. The simple vector-layer idea and decal slots carry the same moderation question once shared publicly.
- If liveries are built, sync the layer list (shapes, colors, positions), not finished images.

## 2b. Terrain deformation later (user's stated aims, 2026-12-05)

- **User's aims:** launch with basic track placement like Railroads Online (track follows or bridges the ground). Terrain deformation with tunnels, restored when track is removed, is a stretch goal or post-launch feature; design for it from the start. No placeable terrain unless a full map editor happens.
- Suggested approach (not decided):
  - The map's original heightmap stays untouched (it is part of the map file).
  - Each track piece carries its own spline and elevation profile, independent of the ground.
  - Later, each track generates its cuts and fills as a separate edit layer from that profile (with caps on depth and height so mountains can't be flattened). Final ground = original + edits; removing a track removes its edits and recomputes the area. Overlaps need one order-independent rule (e.g. recompute from all remaining tracks).
  - Only track data is saved and sent over the network; every client regenerates the same earthworks, so no heightmap sync is needed.
  - Tunnels: heightmaps can't overhang, so portals need terrain holes plus a separate tube mesh. Derail Valley's hand-placed tunnels still showed "caved in" portals and terrain collisions until reworked; player-built tunnels need this done automatically and in sync.
  - To verify: how far Unreal's Landscape can be changed at runtime and replicated (its edit layers are mainly an editor feature); a custom heightfield or a plugin may be needed.
- Launch implications: store track elevation independently; keep track at or above ground at launch; route every ground-height query (physics, placement, foliage) through one function so the edit layer can be added later.

## 2c. Other power types later (user's stated aim, 2026-12-05)

- Diesels are planned much later, probably as an expansion pack with engines and their industries; wood and coal are the focus now. The physics and formulas should let a new power type plug in (its own force-at-speed curve, fuel, controls and sounds) without reworking the train model. This also fits the mod and DLC plans above.

## 2d. VR after 1.0 (user confirmed, 2026-12-05)

- VR comes after 1.0 (matches the Roadmap). Design-for-later suggestions: every cab control usable by direct grab as well as by key (the One-Pager already allows grabbing the real levers); comfort options for riding moving trains and flying in god mode; UI that can live in the world (cab gauges, in-world catalogue) rather than only on a flat screen. Rivals with VR: Derail Valley, Rolling Line; Century of Steam says maybe later.

## 3. Multiplayer lessons from rivals

- Railroads Online's co-op failed on sync: switch state, car positions and fuel/water refills disagreed between players; the publisher then stopped large updates. Make these a release gate (multiplayer is required for 1.0, Decision Log 2026-12-04).
- Century of Steam needs an internet connection for Steam authentication even in single-player; Railroads Online supports up to 16 players. Our plan: 16 players, player-hosted dedicated servers.

## 4. Other technical inputs from the walk-through

| Topic | Input |
|---|---|
| Audio | User prefers generated sound over recorded clips. Keep the whistle source swappable (Century of Steam has a patent application on its pressure-and-cord whistle synthesis). Unreal's MetaSounds supports runtime synthesis driven by gameplay. Budget CPU for many engines with 16 players |
| Performance | Century of Steam spent dev vlogs on VRAM and frame rate; a review of Railroader cites frame drops from smoke and foliage |
| Switching | Three ways to throw a switch (cab, on foot, map click) must sync like any other world state |
| Customization | Parts swaps and weathering (user's aims, levels 1–3) need per-engine model variants and a wear-driven material |
| Platforms | Only Railroader and Transport Fever 3 ship on Windows, Mac and Linux among rivals; Century of Steam is Windows only and won't do consoles |

## 5. From the Loading equipment chat (2026-12-06)

Added by the Loading equipment chat for the technical design / development chat. The design rules are decided (vault: 02-Design/Mechanics, E2b and the summary E2c, *Loading and Unloading – How It Plays*); the algorithm is left to you.

| Topic | Decided (user) | For the technical chat |
|---|---|---|
| Balanced load placement | Loads are spread to balance weight across a car's deck; placement is re-evaluated quickly each time goods are added (mixed loads included), and goods are shown in that balanced layout | The placement / sorting algorithm. Suggested rules (not decided): heavy goods low and central; weight even front to back and side to side; loose bulk leveled across the floor; partial loads centered rather than filled from one end; keep it fast enough to rerun on every added piece |
| Center of gravity in the physics | The physics uses each car's laid-out center of gravity, **as long as it stays cheap** | Compute it only when the load changes or shifts (a sum of masses × positions), not every tick; it feeds the existing tipping and wheel-climb checks and the "shifted loads keep the center of gravity off-center" rule (Mechanics E3) |
| Related loading rules worth knowing early | Bulk loads by amount (continuous), countable goods as items; logs cut to the car's length with random diameters (1–3 ft, lopsided mix) drawn at loading; a car view showing weight and volume bars and a live "fits N more" count per good | Data model: a car holds a list of goods with mass, volume and placement; counts are computed from remaining weight and volume, not stored |

## 6. Wrecks and crashes (market research chat, 2026-12-06)

Ties brainstorm idea 13 (wreck monuments; *Brainstorm Record – Ideas Only*) to sections 2b and 3 above. Nothing here is decided.

- **User's aim (2026-12-06):** crash states can be dynamic, especially with free-body modeling of flying stock; outcomes come out of the physics rather than from set damage states.
- Suggestion (not decided), from the historical accident reports in the *Market Research – Brainstorm Handoff*: model an engine's boiler as its own body joined to the frame by a joint that breaks in an explosion, and apply the explosion's push to the boiler, not the whole engine. Real low-water explosions threw the boiler (150 ft to 709 ft in ICC reports) while the frame and tender stayed derailed near the track; partial failures blew steam into the cab with the boiler staying put. This avoids the whole engine being launched "like a kicked ball", which the user disliked in Century of Steam.
- **User's aim (2026-12-06), what gets recorded as a monument (landmark disaster), stated with strong emphasis:** only dramatic wrecks, where a train of several hundred tons is thrown off the track in a terrifying way. A boiler explosion is a disaster but not a landmark criterion (a boiler can blow with the train standing still). The bar must be high so the map isn't littered. The wreck log therefore needs whole-train measures (tonnage thrown clear of the rails, the biggest hits, airtime and tumbles), not just one engine's or the boiler's.
- Idea 13 already allows the crash to play out differently on each machine, as long as the host records the final resting pose and every machine freezes the same monument.
- **Terrain:** idea 13 extends section 2b's edit layer with wreck craters: final ground = original + track edits + wreck edits, track taking priority. At launch, the stand-in is the wreck sunk into the ground under a dust cloud.
- **Performance:** "permanent wreck" mods in other games warn that many wrecks cost frame rate and block roads; a host cap on monuments (besides the off toggle) and wrecks that never block track are suggested in the record.
