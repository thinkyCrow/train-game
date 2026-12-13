---
type: archive
status: superseded
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/archive]
created: 2026-12-11
---

# Train cranes – section as written 2026-12-01

Moved here word for word on 2026-12-11 (the user, Loading equipment chat) from [[02-Design/Systems/Loading, unloading and payment|Loading, unloading and payment]], E2b, where a pointer stays. Train cranes are not slated for 1.0 (decided 2026-12-05). Levels are the old 27-level list and per-car times use the old M and L car sizes.

**Train cranes (purchasable)**

> **Train cranes are not slated for 1.0 (decided 2026-12-05; on pause since 2026-12-02).** This section is the 2026-12-01 state: its levels belong to the old 27-level list and its per-car times use the old M and L car sizes. The Gold Mine now loads Gold Ore by tipple like the other ores (decided 2026-12-05), so it needs no train crane. The Model C needs a 30 ft flat as its host ($7,800; decided 2026-12-02). The AH&D Model E, if it returns, is a car-top loader, not a pass-through.

| Crane | Group | Level | Rating | Hoist | Turn | Units per lift | Per M car (1 t / logs) | Per L car (1 t / logs) | Price |
|---|---|---|---|---|---|---|---|---|---|
| Barnhart (Marion, Model 10) | Car-top | 8 | 12.5 short tons | 150–250 ft/min | 4 rpm | 3 | 63 / 32 s | 110 / 48 s | $4,800 (with M flat) |
| AH&D Traveling Derrick | Own wheels (recovery) | 12 | 20 short tons | 50–70 ft/min at the hook (2-part line) | 2.5 rpm | 4 | 98 / 66 s | 163 / 66 s | $9,000 |
| Lidgerwood loader | Pass-through | 16 | 12 short tons | 160–200 ft/min | 2.5 rpm | 4 | 63 / 43 s | 106 / 43 s | $8,500 |
| AH&D Model C | Car-top | 17 | 12 short tons | 150–180 ft/min | 3 rpm | 4 | 59 / 40 s | 98 / 40 s | $7,550 (with M flat) |
| Clyde Universal | Pass-through | 21 | 15 short tons | 160–200 ft/min | 3 rpm | 4 | 57 / 38 s | 95 / 38 s | $10,000 |
| Derrick OZ (whip line) | Own wheels (recovery) | 24 | 10 short tons (main hoist 70 t at 16 ft) | 122 ft/min, no slowdown under load | 2 rpm | 4 | 87 / 58 s | 144 / 58 s | $16,000 |

For comparison, one platform crane per car: H2 hand 90 / 54 s (M car); steam 2 per lift 85.5 / 43.5 s (M) and 142.5 / 58 s (L); S2 100 / 43.5 s (L).
- **Values are real, with no speed factor** (decided 2026-12-01). The levers used were the high end of ratings, turn rates within each real range, and **units per lift as a per-crane stat, capped at 4** (multi-log lifts are wire-bound bundles; 5 looks like too much).
- **Compare only within a group:** car-top, pass-through, own wheels. **A later crane in a group must beat the earlier one on overall loading performance**, not necessarily on every speed (like engines trading speed for power). Train cranes are compared **per car against one platform crane**, since a platform has several cranes working at once.
- **Perks and limits:** car-tops ride a host car and winch along the train; pass-throughs are cars themselves and need a run-around; the Traveling Derrick and OZ reach only the cars in front of and behind them and are **recovery cranes first, loaders second** (a backup to the platforms, not a replacement).
- **Train cranes turn 90°** (boom forward is 0°, the goods sit beside the car), a normalized value for comparison; platform cranes turn 180°. **Hoist travel** comes from the pickup point: 8 ft from a platform, 12 ft from the ground.
- **Hook height** (pivot + boom × sin(45–60°) − block) is only a limit check; every crane reaches 22–36 ft, well over the 12 ft needed. Loaders likely have **fixed-angle booms** (~50–55°); the OZ (and probably the Traveling Derrick) luff, using real reach and rating data.
- **Tipping:** abstracted in automatic loading (clamped or blocked and within rating = no tipping); **simulated in manual control**, with a cheap **pendulum sway** mainly so swinging loads add to the tipping force. When a crane moves, the hook is drawn up and secured and the boom stowed automatically (cosmetic).
- **Lighter cranes** turn faster, fit smaller host cars where dimensions allow and use less fuel; crane weight informs tuning rather than setting turn rate by formula. Faster car-to-car winching by power-to-weight: later.
- **Parked:** the light pass-through **Surry Parker** and the light car-top loader **AH&D Model E** (corrected 2026-12-02: it is a car-top, not a pass-through) are out unless new information makes them relevant (raw values kept in Car Prototypes). A light-duty / heavy-duty tag for pass-throughs is an idea to revisit if they return.
