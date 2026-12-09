---
type: concept
status: draft
stage: concept
solo-essential: true
tags: [gdd/concept]
created: 2026-11-26
---

# One-Pager: Railroad Game (working title)

## Elevator pitch (2 sentences)
Lay track across a huge tabletop diorama of the American frontier (1871 to the late 1920s), then climb into the cab and drive your steam engines yourself (regulator, reverser, brake) to haul cargo between the industries that produce and need it. Every delivery earns money and experience toward better engines and rolling stock, and you can carry passengers between towns too. Play solo or in online co-op. Play it as a relaxing model-railroad hobby or as an unforgiving sim with real physics, damage and economic disaster.

## Genre / platform / perspective
- **Genre:** Sandbox railroad building + hands-on train driving, with a light business layer
- **Platform:** Windows, Mac, Linux and Steam Deck, cross-play from the start; VR after 1.0 (decided 2026-12-04, Roadmap chat)
- **Perspective:** 3D. An on-foot character who walks the layout, climbs into cabs, throws switches and works couplers. First-person in the cab for driving. **God mode** is a noclip mode: same view, no gravity, character hidden, and the player can still interact with everything.
- **Map:** 16 km² minimum, with several towns and cities, laid out as a giant table.

- **Controller support is required**, even on PC.
- **Console release** would be nice; if it happens, the game should be **cross-platform**. That's further down the road (requires agreements with platform holders).

## Core fantasy
**You are both the railroad builder and its engineer.** You surveyed the grade, laid every rail and bought every engine, and now you're the one at the regulator, easing a heavy freight up the hill you were afraid you'd built too steep.

## Design pillars
See [[Game Projects/Railroad Game/01-Concept/Design Pillars|Design Pillars]].
1. **Your hand on the regulator.** Trains move only because the player drives them.
2. **A diorama that feels real.** A miniature 1871–1920s world on a table, treated as real at train scale.
3. **Difficulty is a dial.** The same game from cozy to punishing.
4. **Every haul grows the railroad.** Deliveries earn money and XP; those buy and unlock engines and cars that open new runs to drive.

## Core hook
Most railroad games make you either the **tycoon** (build and schedule, trains run themselves) or the **driver** (a fixed route someone else built). This game makes you **both, with no automation**: there are no route schedules or AI drivers, so your network can only be as busy as you can personally keep it. The tabletop-diorama framing and the cozy-to-punishing difficulty dial set it apart from closer comps (see [[Game Projects/Railroad Game/01-Concept/Competitive Analysis|Competitive Analysis]]).

## Core loop (one sentence)
Pull up to an industry with the right cars and load up → drive the haul (tending fire, water and pressure) → get paid when you unload at a buyer → spend it on track, engines and cars that open up bigger and better hauls.
See [[Game Projects/Railroad Game/02-Design/Core Loop|Core Loop]].

## Key mechanic
**Running a steam engine by hand.** You work the regulator, reverser and brake, and keep the fire fed, the boiler full and the pressure up, either by grabbing the actual levers in the cab model or with keyboard/gamepad shortcuts after pressing a key to "enter" the engine. You can also set the controls and step away, and the train keeps running on its own: useful, and on harder difficulties, dangerous.

## Look and feel
- A model-railroad diorama on a giant table: the edges of the world are the edges of the table.
- Inside the table everything is treated as real: realistic materials and lighting at train scale, an 1871–1920s American frontier look with timber trestles, water towers, wooden depots, mining towns and farmland.
- Tone: warm, nostalgic, craftsmanlike. Moments can be tense, but the game is never grim.
- References: model railroad layouts and exhibition dioramas; period railroad photography (1870s–1920s); comps listed in [[Game Projects/Railroad Game/01-Concept/Competitive Analysis|Competitive Analysis]].

## Audio references
Chuff, hiss, bell and whistle as the stars. Rail clack, couplers banging, brake squeal, creaking trestles. Quiet ambient period music (fiddle, harmonica, parlor piano) that steps back while you drive.

## Controls and interface notes
- Two control modes for the same engine: **direct** (mouse-grab the levers in the cab) and **shortcut** (enter the engine with a key; keys/triggers move the controls).
- Minimal HUD while driving, so the player reads the cab gauges and the world. Difficulty settings can add assist overlays.
- Details: [[Game Projects/Railroad Game/02-Design/Controls and Input|Controls and Input]].

## Target player
Train and model-railroad fans who want to *drive* what they build; sandbox builders; sim players who want punishing physics on demand. See [[Game Projects/Railroad Game/01-Concept/Player Personas|Player Personas]].

## Scope
Solo developer. **MVP:** one sandbox map, one engine type, 2–3 car types, 2–3 cargo types, 3–4 industries (producer, processor, buyer), track laying (freehand + precision), water tower, fueling station, depot, on-foot character + god mode, driving with firing/boiler, deliveries, money, buying stock, one difficulty preset plus the settings that make up the dial. Scenarios/career come later as a separate mode. See [[Game Projects/Railroad Game/06-Production/Scope and Roadmap|Scope and Roadmap]]. **Scope labels (decided 2026-12-01; wording may be revisited):** three stages: the **tech prototype** (Core Loop), the **first playtest** (Road to Playtest) and the **MVP** (One-Pager). Working description (user): "A physics based train game where you operate a train to pick up and deliver goods to different industries."

## Non-goals
Things this game is deliberately **not**:
- **Not a scheduling/logistics tycoon.** No routes, timetables, signals-as-automation or AI drivers.
- **Not a study-level sim.** Controls are simplified to a handful of meaningful levers, not every valve in a real cab.
- **Not a city builder.** Towns and industries are part of the diorama. Players grow them indirectly through their deliveries; they never place buildings or choose what gets built (reworded 2026-12-06).
- **No terraforming.** Track follows or bridges the terrain.
- **No loans, no debt, no stock market, no in-game clock.** The day/night cycle is just for immersion.
- **No economic disasters in the sandbox.** Those belong to the later scenario/career mode.
- **Not a history lesson.** Period-*flavored*, not a recreation of real railroads or events.
- **No campaign/career at launch.** That comes later as a separate mode.

**Multiplayer:** single player or online co-op in the first release, on player-hosted servers. Player unlocks carry between games via a (local) profile. See [[Game Projects/Railroad Game/02-Design/Multiplayer and Social Design|Multiplayer and Social Design]].

**Modding:** mod friendly. Players can add engines, rolling stock, and gameplay features/systems.

## Biggest unknown
**Does hand-driving a steam engine feel good and stay readable for a cozy player and a hardcore one alike?** Prototype the cab, levers and train physics on a single loop of track before anything else. A close second is **track laying on diorama terrain** (grades, curves, bridges) feeling satisfying instead of fiddly. Log both in [[Game Projects/Railroad Game/06-Production/Risk Register|Risk Register]].

Next: [[Game Projects/Railroad Game/01-Concept/Design Pillars|Design Pillars]] → [[Game Projects/Railroad Game/02-Design/Core Loop|Core Loop]] → [[Game Projects/Railroad Game/02-Design/Game Design Document (GDD)|Game Design Document (GDD)]]
