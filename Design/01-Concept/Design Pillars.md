---
type: concept
status: draft
stage: concept
solo-essential: true
tags: [gdd/concept]
created: 2026-11-26
---

# Design Pillars

Pillars are decision tools. A good pillar lets you say no to a feature.

## Pillar 1: Your hand on the regulator
- **What it means:** Trains move because the player drives them. There's no route automation, no AI drivers and no scheduling. Each player drives one train at a time. The most a train does on its own is keep running with whatever regulator, reverser and brake settings the player left it at.
- **Feels like in play:** Feeling the weight of a heavy consist on a grade, judging the brake so you stop right at the platform, and the small nervous moment of leaving one train chuffing along while you run back to another.
- **We will:** Build a detailed, interactive cab where the levers are the real controls. Offer a shortcut mode (enter the engine with a key) for comfort. Make "set it and step away" a real, readable tool with real consequences.
- **We will NOT:** Add routes, timetables, autopilot, "go to station" commands, or anything else that drives the train for the player.
- **Test question:** "Does this feature keep the player's hand on the controls, or take it off?"

## Pillar 2: A diorama that feels real
- **What it means:** The world is an 1871–1920s frontier model layout on a giant table. The table edge is the edge of the world, but everything on the table is treated as real at train scale: materials, lighting, physics, sound.
- **Feels like in play:** Pulling the camera up and seeing your whole railroad laid out like a prized layout in a basement; dropping into the cab and forgetting it's a model.
- **We will:** Use the tabletop as the frame (world bounds, menus, the build-mode camera). Keep everything inside it period-correct in spirit. Make track laying feel like craft.
- **We will NOT:** Show modern elements or a cartoon/toy art style inside the diorama, or break the "real at train scale" illusion during play (no giant hands or visible scale props while driving).
- **Test question:** "Does this make the layout feel more like a lovingly built, believable world?"

## Pillar 3: Difficulty is a dial
- **What it means:** One game serves both the cozy hobbyist and the punishing-sim player. Physics, damage, economy and assists are each tunable, and presets bundle them.
- **Feels like in play:** On cozy, you can't really fail; you build and drive at your own pace. On hard, an overloaded train on a steep grade stalls, a derailment spills your whole load, and with repair costs on you could lose everything.
- **We will:** Design every system with its cozy and harsh ends defined from the start. Expose individual settings as well as presets. **As a rule, most system values get a slider** (decided 2026-11-29): **Normal is the set of values we're defining**, cozy can switch whole systems off (e.g. no derailments, no fuel use), and the punishing end can go to realistic values or past them. **"Game settings" means the settings of a game instance or world**, which can differ from game to game; global options such as audio, graphics and controls are **universal game settings**.
- **We will NOT:** Build a system that only works at one end of the dial, or make cozy players sit through punishing systems they turned off.
- **Test question:** "What does this feature do on cozy, and what does it do on punishing? Are both fun?"

## Pillar 4: Every haul grows the railroad
- **What it means:** Money and XP come from deliveries (and passenger fares). Money buys engines, cars and engine houses; levels unlock the right to buy better ones. Track is free, so the limit on growth is what you can run, not what you can build. Growing the network should always create new and more interesting runs to drive.
- **Feels like in play:** "One more lumber haul and I hit level 5, and then I can buy an engine that'll make it up the grade to the mining town."
- **We will:** Tie each unlock to a new driving situation: new terrain, heavier loads, new cargo, new towns.
- **We will NOT:** Add income that doesn't come from driving (passive income, idle earnings, automated revenue).
- **Test question:** "Does this make the player want to go drive another load?"

## Pillar conflicts
When two pillars collide, which wins?
1. **Your hand on the regulator** beats everything. If a convenience removes driving, cut it.
2. **Difficulty is a dial** beats **A diorama that feels real**. Realism (e.g. damage, physics) can be turned down for cozy players; the *look* stays.
3. **Every haul grows the railroad** beats pure sandbox freedom on normal and above. A "free build / unlimited money" option is fine as a dial setting.

## Feature vetting checklist
| Feature | P1 Regulator | P2 Diorama | P3 Dial | P4 Haul | Verdict |
|---|---|---|---|---|---|
| Route scheduling / AI drivers | ✗ | – | – | ✗ | **cut** |
| Interactive cab levers | ✓ | ✓ | – | – | **keep** |
| Key-to-enter shortcut driving | ✓ | – | ✓ | – | **keep** |
| Leave a train running unattended | ✓ | – | ✓ | ✓ | **keep** |
| Derailments + cargo damage (both can be turned off) | ✓ | ✓ | ✓ | – | **keep** |
| Re-railing: rerailer tool, wrecking crew, wrecking train | ✓ | – | ✓ | – | **keep** (the wrecking train after 1.0, decided 2026-12-09) |
| Track maintenance (special engines/stock) | ✓ | ✓ | – | – | **later** (advanced) |
| Diesel-steam engines | – | – | – | ✓ | **later** (end game / DLC) |
| Economic disasters (panics, closures, washouts) | – | – | ✓ | ✓ | **later** (scenario/career mode) |
| Terraforming (players sculpting terrain freely) | – | ✗ | – | – | **cut** (lets players cheese terrain); cuts, fills and tunnels made by the track itself are a separate stretch goal after 1.0 (2026-12-09) |
| Loans / debt | – | – | ✗ | – | **cut** |
| Online co-op (player-hosted) | – | – | – | – | **keep** (first release) |
| Mod support (engines, stock, systems) | – | – | – | – | **keep** |
| Passengers | ✓ | ✓ | – | ✓ | **keep** |
| Per-component wear + "Repair all" | ✓ | – | ✓ | – | **keep** |
| God mode camera | – | ✓ | ✓ | – | **keep** |
| Scenarios / career mode | – | – | – | ✓ | **later** (separate mode) |
| Editable saves (creative / full sandbox) | – | – | ✓ | – | **keep** |

Related: [[01-Concept/One-Pager|One-Pager]], [[06-Production/Scope and Roadmap|Scope and Roadmap]], [[06-Production/Decision Log|Decision Log]]
