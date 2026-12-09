---
type: technical
status: draft
stage: pre-production
solo-essential: true
tags: [gdd/technical]
created:
---

# Technical Design Document

## Platforms and target specs
| Platform | Min spec | Target FPS | Resolution |
|---|---|---|---|

## Engine and tooling
- Engine / version:
- Language(s):
- Key plugins / middleware:
- Source control and branching:
- Build system / CI:

## Architecture overview
```mermaid
flowchart TD
  Input --> GameLogic --> Rendering
  GameLogic --> Audio
  GameLogic --> Data
```

## Major modules
| Module | Responsibility | Interfaces | Owner | Status |
|---|---|---|---|---|

## Damage visuals
**Damage shown by runtime mesh deformation (direction, user 2026-12-06):** damaged engines and cars are deformed and broken at run time by the engine's tools instead of hand-modelled damage states, to take full advantage of the disaster events. What Unreal offers (checked 2026-12-06): **Chaos Destruction** breaks Geometry Collections (pre-fractured static or skeletal meshes) with per-cluster **damage thresholds**, hands break and collision events to Niagara for debris, steam and sparks, and can cache and replay a destruction; it breaks, it does not dent. **Permanent dents** have no built-in tool: options are a marketplace runtime-deformation component (e.g. one on Fab with replication) or our own vertex deformation (Geometry Scripting dynamic meshes or a mesh deformer). Chaos Flesh is soft-body and springs back, so it does not fit metal. **Ties to the physics:** the impact force, place and direction from the slack and collision model drive the dent depth; the fracture thresholds come from each part's real strength (Wear and Damage handoff, "Material strengths"), lowered as the part wears. **Multiplayer:** the host decides the damage event and sends its parameters; every machine applies the same deformation (no mesh data over the network). Engine version (UE 5 or 6) still open.

**Notes for the art and tech work (2026-12-06, user's ideas with Claude's suggestions):**

| Topic | Plan |
|---|---|
| **Dents (planned approach, user's idea)** | Runtime vertex offsets, not authored morph targets. Per hit: the impact point, direction and force come from the physics; a **falloff** ("heat map") spreads it around the point, its radius growing with force; a painted **material resistance** map (boiler shell, frame, cab sheet, car siding) sets how much each area gives; only force **past yield** leaves a permanent dent: depth ≈ (force − yield) ÷ stiffness × falloff, along the impact direction, capped. Hits accumulate over a career. Build options, cheapest first: material offset in the shader (visual only), a GPU mesh deformer, or CPU dynamic-mesh edits (also collision; fine because hits are rare). Work to plan for: normals, levels of detail, Nanite limits by engine version, saving the impact list (point, direction, force) and replaying it on load and in multiplayer. Rough effort: days to two weeks for a one-engine prototype; several weeks for every engine and car with save, multiplayer and levels of detail. |
| **Partial breaks (Chaos Destruction)** | Clusters stay joined until a hit overstresses their joints, so one corner can break off while the rest holds; several fracture levels and per-cluster damage thresholds (set from the part strengths); kinematic parts keep the frame attached. Breaks follow lines cut in advance by the artist; broken pieces are rigid; pre-fracture only parts that can fail dramatically (cab, tender, car bodies, boiler jacket, wheels). |
| **Neglect shown step by step** | Driven by the part's Durability Units, not physics: rust and grime grow (material setting); at set thresholds Chaos pre-breaks minor clusters (a loose cab panel, a missing step, a bent pilot); a cracked wheel or worn axle gets a procedural **wobble** (the wheel's axis tilts, growing with wear), a crack texture and a rhythmic clunk, so trouble is seen and heard before it fails. At failure the real event takes over. |
| **Parts coming loose** | Wheels, axles and similar parts are separate components locked in place; when one fails it is unlocked and ordinary physics takes it (rolls, bounces). Chaos is for metal breaking into pieces; detaching is for whole parts. |
| **Boiler bursts** | The "spaghetti" is the **boiler tubes (flues)** of the fire-tube boiler spilling out of the torn shell; tube counts and sizes per engine are in Engine Data, so the tangle can match each engine. Tubes as **bendable curves** (spline meshes with a simple rope-like simulation) that whip, sag and tangle. Shell plates tear along their riveted seams (Chaos) and get a **one-time curl** from the dent system at the instant of the break (the banana peel), then fly as rigid pieces. Fallback: a few pre-made burst pieces per boiler size swapped in. Pieces only need one deformation pass at the break, which keeps several wrecks affordable. |

## Data model
Where do game rules live: code, data assets, spreadsheets? See [[Game Projects/Railroad Game/05-Technical/Data and Save Systems|Data and Save Systems]].

## Networking
[[Game Projects/Railroad Game/05-Technical/Networking|Networking]]

## Performance
[[Game Projects/Railroad Game/05-Technical/Performance Budget|Performance Budget]]

## Tools and pipeline
[[Game Projects/Railroad Game/05-Technical/Tools and Pipeline|Tools and Pipeline]]

## Third-party dependencies
| Library | Purpose | License | Risk |
|---|---|---|---|

## Technical risks
Link specific risks in [[Game Projects/Railroad Game/06-Production/Risk Register|Risk Register]].

## Build and release
Branch strategy, versioning, packaging, store submission. See [[Game Projects/Railroad Game/06-Production/Release Checklist|Release Checklist]].

## Coding standards and conventions

Related: [[Game Projects/Railroad Game/02-Design/Game Design Document (GDD)|Game Design Document (GDD)]]
