---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Roadmap
for: Technical design
tags: [gdd/production, gdd/handoff, gdd/technical, gdd/prototype]
created: 2026-12-06
---

# Handoff: Technical design for Prototype 1 (from the Roadmap chat)

Written 2026-12-06 by the Roadmap chat for the **Technical design** chat (not yet started). It gathers what the first build needs from the technical side. **Decided** items are recorded in the Decision Log or the design notes; **suggested** items are the Roadmap chat's and are yours to settle with the user. The vault notes are the authority where they differ.

Read with: 06-Production/Prototype 1 Scope.md (what the build tests), 05-Technical/Networking.md, 02-Design/Mechanics.md (driving model), 03-Content/Engine Data.md and Purchase Prices.md (Bell's Gap and its tender), and the vault notes *Technical Handoff – From Market Research* (`Working Record/Handoffs/Handoff - Market research for Technical design.md`) and *Roadmap – Planning Record* (`Working Record/Roadmap - Planning Record.md`).

## 1. What prototype 1 has to prove

| Checkpoint | Question |
|---|---|
| 1a. Drive it together | Does hand-driving a steam engine feel good, firing and water included, and do two players on a dedicated server agree on where the train is and how its controls are set? |
| 1b. One haul | Does one load-haul-deliver-get-paid run feel worth doing? |

Networked train physics is the riskiest part of the whole project (Railroads Online's co-op broke on switch state, car positions and refills disagreeing between players). 1a exists to retire that risk first.

## 2. Fixed constraints (decided)

| Area | Decision | Where |
|---|---|---|
| Engine | Unreal Engine source build (needed for dedicated servers); UE 5 or UE 6 still to choose | Decision Log 2026-12-04 |
| Servers | Dedicated server from day 1, hosted by players (Minecraft-style); 16 players maximum | Decision Log 2026-12-04; Networking |
| Platforms | Windows, Linux and Mac built from the start (priority in that order; Linux covers Steam Deck); cross-play; VR after 1.0 | Decision Log 2026-12-04 |
| Authority | Server-authoritative trains with interpolation; **no client-side physics prediction** (it would break shared control); cosmetic prediction for the lever a player is moving; control locks (one player per control) | Networking (2026-11-29) |
| Physics clock | Physics on a fixed clock (fixed-size game-time steps), so a frame hitch catches up in normal steps; the host alone decides derailments | Multiplayer and Social Design (2026-12-05) |
| Train model | Per-car 1D masses along the track joined by coupler springs with slack and damping; substeps for stiffness; Cole's method boiler; regulator / reverser force model; power at speed; air drag; brakes; curve limits; wheel-climb check held 50 ms of game time | Mechanics |
| Replication | One replicated actor per train with a custom serializer; lead car position and speed plus one value per coupler gap; only changed gaps sent; keyframe about every 2 s; adaptive 10–20/s; nearby-only updates | Networking |
| Content | Mod-friendly: engines, cars and goods load from data through the same path a mod would use (user's aim) | One-Pager; *Technical Handoff – From Market Research* |
| Track | Prelaid track for prototypes, placed with the same runtime track system a laying tool will later drive; track building is the last system built | Decision Log 2026-12-04 |
| Prototype 1 | Oval driven both ways, grades on both sides, no switches; one platform and one drop-off; fire and water by hand; Bell's Gap only; dedicated server with two clients | Decision Log 2026-12-06; Prototype 1 Scope |

## 3. Decisions the Technical design chat needs to make for prototype 1

| # | Decision | Notes from the Roadmap chat (suggestions) |
|---|---|---|
| T1 | UE 5.8 or the UE 6 development branch | Suggestion: 5.8 source for prototype 1; look again when UE 6 early access lands (targeted end of 2027) |
| T2 | C++ and Blueprint split | The train solver and its replication are hot paths; tuning values belong in data, not code |
| T3 | Source control and large files | Git with LFS or Perforce; backups; a branch for each checkpoint |
| T4 | Build pipeline | One script that builds the Windows client, the Linux dedicated server and a Linux client; a Mac build at each milestone as a smoke test only (Mac costs deferred: Roadmap record) |
| T5 | Physics architecture | Custom 1D solver along track coordinates rather than Chaos rigid bodies for running trains; fixed step rate and substep count; what runs on the server and what clients draw |
| T6 | Track data model | Segments in a graph with connections; grade, curvature and elevation stored per segment, independent of the ground; one function for all ground-height queries (terrain deformation later); shape representation kept swappable until brainstorm idea 8 is settled |
| T7 | Data pipeline | How vault tables (Engine Data, Purchase Prices, Rolling Stock, goods) become game data (CSV or JSON into data tables or data assets), loaded through the mod path; versioned formats |
| T8 | Firing and water model in code | Fire mass and heat, shoveling, injector, water glass, pressure; the decided active / passive tender pools and the "real fuel and water load" slider (Mechanics, fuel carried) |
| T9 | Network session for prototype 1 | Through the Steam or EOS hooks (decided: see section 5); direct connect kept as a debug fallback; version check on join |
| T10 | Debug tools | Spawn and reset the train, teleport, time scale, readouts for forces, coupler gaps, wheel-climb ratio, pressure, water and fire; a simple per-session log (load times, lap times, stalls) |
| T11 | Save | Minimal for prototype 1 (train state and cash), but in the versioned format the full game will use |
| T12 | Steam or EOS online hooks | Decided that prototype 1 uses one of them; which one is open (section 5) |

## 4. Test layout (decided by the user 2026-12-06)

| Item | Suggestion | Why |
|---|---|---|
| Shape | A stretched oval: platform on one flat end, drop-off on the other, at the same height; a hump on each side | Every trip, loaded or empty, climbs and descends in both directions |
| Grades | **2% side:** about 300 m up, 300 m down. **4% side:** about 150 m up, 150 m down. Both summits about 6 m above the stations | The direction chosen matters; both are hauling-benchmark grades |
| Curves | End curves of about 46 m (150 ft) radius; Bell's Gap's advised radius is 113 ft (34 m), practicable 90 ft | Comfortable margin; a tighter test curve can come later |
| Station tangents | About 100 m of flat, straight track at each station | Room for a short train to stop at a 60 m platform |
| Length | About 1.4 km a lap | A few minutes a lap at typical speeds |
| Train | Bell's Gap, its tender and 3–4 **Flat 5** cars (level 1; 4,000 lb empty, rated 5 tons) carrying one crane-loaded good | With 3 loaded cars the trailing load is about 27 t, under the 32 t Bell's Gap keeps moving on 4%; a 4th loaded car (about 33 t) passes that limit, so the 4% side becomes a real choice |
| Refills | One water column and one coal bin, refilled by interacting | Bell's Gap's tender holds only 750 gal and about 1.35 t of coal |

## 5. Tester setup

**Decided (user, 2026-12-06):** prototype 1 targets **Steam's or Epic's (EOS) online hooks** from the start, to learn the process and have it set up for later. Which one (or both) is decision **T12** for this chat.

| Item | Notes (suggestions unless marked) |
|---|---|
| T12: Steam or EOS | Steam is the planned store (demo, Early Access, Steam Playtest), so its hooks carry straight into release; Unreal's Steam online subsystem can run on Valve's shared test app ID until the game has its own Steamworks app (a one-time fee per app). EOS is free and cross-store. Unreal's online services layer can sit over either |
| What the hooks give | Player identity, a server list or sessions, friend invites and join-by-invite, the version check on join |
| What they don't give | Neither hosts the dedicated server, and relaying to dedicated servers is limited (Steam's dedicated-server relay is a beta not offered to all partners; Epic's relay is for peer-to-peer). A dedicated server on a home connection still needs a reachable port: one port forward, or a private virtual network (e.g. Tailscale or ZeroTier) as the fallback |
| Server | Run the Linux dedicated server build on the user's own PC (WSL2, Docker or a virtual machine): tests the Linux server without renting one |
| Builds | Zipped client builds shared with invited testers for prototype 1; Steam Playtest once the game has a store page |

## 6. Out of scope for prototype 1
Switches, track laying, the shop, XP and levels, crane tiers above H1, steam cranes, production and recipes, fuel logistics, wear and damage, derailment wrecks beyond stopping the train, other engines, passengers and mail, the map, final art (graybox at real dimensions is enough), store features (achievements, Workshop, Playtest).

## 7. Open technical items already noted elsewhere
- Whether single-player runs a local server in the background (Roadmap suggestion: yes, one code path).
- DLC model (suggestion in *Technical Handoff – From Market Research*: assets in every install, ownership gates buying).
- Damage visuals plan already in Technical Design Document, "Damage visuals" (not needed for prototype 1).
