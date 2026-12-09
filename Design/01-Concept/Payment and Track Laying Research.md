---
type: concept
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/market]
created: 2026-12-05
---

# Payment and Track Laying Research

Market research, 2026-12-05, answering the brainstorm chat's requests 3 and 8. Nothing here is decided. Related: [[Game Projects/Railroad Game/01-Concept/Competitive Analysis|Competitive Analysis]], [[Game Projects/Railroad Game/01-Concept/Feature Comparison|Feature Comparison]].

## How tycoon games pay by distance and delivery time

| Game | Distance used | Time or speed | Notes |
|---|---|---|---|
| OpenTTD | Manhattan distance between pick-up and delivery stations | Each cargo has two day thresholds (fast / medium / slow); slower delivery pays less | Payment = rate × amount × distance × time factor. On very long routes the time decay wins (about 600 tiles at 100 km/h for passengers). Transfers pay on the final A-to-C distance, not the route taken |
| Transport Fever 2 | Straight line between loading and unloading stations, small bonus for climbing | The vehicle's top-speed rating, not the speed achieved | Paid per leg, so unloading and reloading along a zig-zag pays each leg (a known exploit) |
| Transport Fever 3 | Straight line, plus 8 m for every metre climbed | Each cargo has a delivery window | A long detour doesn't raise pay, only adds time and upkeep. Transfer legs earn nothing until final delivery, then the payment is split. Reviewers say the economy is much tighter than TF2's |
| Railway Empire 2 | Freight: none, a flat 2,000 per wagon | Freight: none | Passengers and mail pay by distance and time. Players explain the flat freight rate: distance pay would reward shipping corn across the country instead of to the nearest town |

Lessons (market research suggestions, not decided):
- Pay by straight-line distance between where the good was loaded and where it's delivered, never by track length (stops detour padding).
- Pay once, on final delivery, for the whole trip (stops TF2's zig-zag exploit).
- Cap or taper distance pay per good, e.g. an industry pays full price only within a set range (a Simutrans player proposal), so goods aren't hauled across the map just for distance.
- Any time factor should follow the difficulty dial: cozy players drive in real time with no automation, so a strict delivery window would punish them.
- On a tabletop diorama the distance range is small; a distance term may matter less than the price per good and car-type modifiers (ideas 3 and 5).

## How each rival lays track

| Game | How track is laid | Switches and curve limits | What players say |
|---|---|---|---|
| Railroads Online | Groundwork (grade) splines first, then track on top. The 2022 Spline Update added a freehand mode that adjusts the grade to the terrain; copying a curve keeps its radius | Switches link from any of their three points; placement grid from 1 cm to 1 m. Players' rule of thumb: about 40 m radius minimum on a 3% grade | Split. The new splines are faster, smoother and derail less. But a misaligned piece means deleting the whole section; small precise yard work is slow; parallel track is tedious; premade switches don't sit on the same grid; the early curve tool was unreliable |
| Century of Steam | Track tools unfinished (Aug 2025), "new track items" in the works | Not shown | — |
| Iron Trails | Surveyed track following the ground, 3% ruling grade, measured curves, cut-and-fill tools | Not detailed | Out Dec 20, 2026 |
| Rolling Line | Model-railway table layouts; track groups (preset slips and ladders); side-snapping for parallel track with a set separation | Preset groups | Long-lived Workshop of layouts |
| NIMBY Rails (tycoon) | Shows curve radius and length while laying; curves blend smoothly from straight track | — | Often cited as clear |
| Trainz (sim) | Spline points with height; a smoothing tool reshapes terrain under the track | — | Players ask to lock a spline to a set radius |
| Railroader, Derail Valley | No player track building | — | — |

Lessons (suggestions, not decided):
- Show radius, grade and length live while laying, and warn when a curve is tighter than the design's 30 ft limit or what a chosen engine can take.
- Offer "lock radius" and "hold grade" tools, plus a parallel-track offset tool (Railroads Online's most-requested fix).
- Let players edit or delete one segment without losing the whole run.
- Turnouts as preset geometry on the same grid as plain track, so yards line up.
- Easements (spiral transitions) where curves meet straights; this matches the brainstorm suggestion of surveyed straights, arcs and spirals with standard turnouts.
- Keep track elevation independent of the ground (see gap #11), so later terrain deformation fits.
