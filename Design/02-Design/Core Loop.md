---
type: design
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/loop]
created: 2026-11-26
---

# Core Loop

The game has two modes of play that feed each other: **Driving** (in the cab) and **Building** (over the table). Money is the bridge between them.

## Moment-to-moment (seconds)
**Driving:** reading speed, grade and the cab gauges; nudging the regulator, reverser and brake; shoveling fuel and watching the water glass (the injector is automatic); judging when to start braking for a curve, a junction or the platform; blowing the whistle; throwing a switch.
**Building:** laying freehand track or entering precise length/radius segments; bridging gaps; placing a switch. Track is free.
**On foot or in god mode:** throwing switches, working couplers, using water and fuel spouts.

## Short loop (minutes): one haul
```
Couple the right cars → pull up to a producing industry and load until full (or it runs out) → drive the run, keeping fire, water and pressure up → unload at an industry or town that buys it → get paid
```
Action (drive) → feedback (speed, sound, gauge readings, a clean or rough stop) → reward (payment, maybe a small bonus for undamaged cargo) → decision (next load, or go build?).

## Mid loop (a session)
The player sets a goal like "connect the lumber camp", "reach level 5 for the bigger engine", "get the sawmill producing" or "start a passenger run between two towns", then:
1. Hauls loads to earn money and XP.
2. Switches to building: lays the new line (free), builds an engine house, buys stock they've unlocked.
3. Drives the first run on the new line, which is a test of their own engineering. Was that grade too steep?
4. Optionally juggles trains: sets one running unattended on a long straight while tending to another.

## Long loop (days / weeks / whole save)
The network grows across the whole table, linking production chains and towns. The player levels up, unlocking a roster of engines and cars suited to different cargo and terrain, reaches harder areas (mountains, rivers, far corners), and masters driving heavier trains. See [[02-Design/Progression and Economy|Progression and Economy]].

## Diagram
```mermaid
flowchart LR
  subgraph Drive["Driving (in the cab)"]
    A[Load at an industry] --> B[Couple & drive the run]
    B --> C[Deliver & get paid]
  end
  subgraph Build["Building (over the table)"]
    D[Lay track - free / build engine houses]
    E[Buy unlocked engines & cars]
  end
  C -->|XP: unlocks| E
  C -->|money| D
  C -->|money| E
  D -->|new routes & terrain| A
  E -->|bigger / new cargo| A
```

## Why is each loop fun?
| Loop | Fun source | Risk of getting stale |
|---|---|---|
| Moment | Tactile skill: feeling a heavy train respond to your hand; a perfect stop | Long flat runs with nothing to do; repeated identical routes |
| Short | Clear goal, satisfying payoff, smooth/rough delivery feedback | All hauls feel the same; payment feels arbitrary |
| Mid | Self-set goals; testing your own track design by driving it | Building is fiddly; goals don't change the driving |
| Long | Watching the layout grow; a roster of engines with distinct personalities | Nothing new to buy or reach; network gets too big to drive alone |

> [!warning] Design risk: "too big to drive alone"
> With no automation (Pillar 1), a large network could feel empty or tedious. Things to explore: keeping the economy rewarding *quality over volume* (longer, harder, better-paid hauls instead of many small ones), and making the unattended "set it and step away" tool useful for long runs. Log in [[06-Production/Risk Register|Risk Register]].

## Tension and release
- **Tension:** cresting a grade with a heavy load and the pressure needle falling; the water glass creeping down between towers; braking distance on a downhill into a station; a train left running unattended while you're elsewhere.
- **Release:** the train settling at the platform; the payment chime; pulling the camera up to see the finished line across the table.

## Fail state and recovery
Scales with difficulty (see [[01-Concept/Design Pillars|Design Pillars]], Pillar 3):
| Difficulty | What going wrong looks like | Recovery |
|---|---|---|
| Cozy | Stalling, overshooting the loading spot, running low on water. | Back up and try again. |
| Normal | Wear; damaged cargo pays less; derailments. | Re-rail with the rerailer tool or the wrecking crew (wrecking cranes after 1.0); take another load. |
| Punishing | Boiler explosions, component failures, derailments, total cargo loss, repair costs on (could lose everything). | No loans or debt. |


## Prototype status
Not started. This is **Prototype 1** ([[06-Production/Prototype 1 Scope|Prototype 1 Scope]]): **one engine on a prelaid oval**: cab levers, train physics, and stopping at a platform. See [[06-Production/Prototype Log|Prototype Log]]. **Stage names:** [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan".

Related: [[02-Design/Mechanics|Mechanics]], [[01-Concept/Design Pillars|Design Pillars]]
