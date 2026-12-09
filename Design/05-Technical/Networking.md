---
type: technical
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/technical, gdd/networking]
created:
---

# Networking

## Topology
- [ ] Listen server / host: the plan until 2026-12-04 (one player's game is the server). Superseded by the dedicated server below. **Single player runs a local server** (decided 2026-12-06, user's idea): set to single player, it can pause; a setting toggle turns it into a multiplayer server without restarting.
- [x] **Dedicated server from day 1** (decided 2026-12-04, Roadmap chat): players host and run a server build themselves, Minecraft-style, on their own machine or rented hosting. Maximum 16 players. Note from the earlier plan: running it on a home network doesn't raise upload bandwidth.
- [ ] Offline / none
- [ ] Peer to peer
- [ ] Backend services only (async)

## Authority model
- **The host simulates every moving train** (per-car masses along the track; see Mechanics A1d) and is the authority. Parked trains skip simulation until woken.
- **Server-authoritative with interpolation (decided 2026-11-29):** one reliable state everyone shares (players can operate the same levers on the same train). Clients draw trains between updates; no client-side physics prediction (it would break shared control).
- **Cosmetic prediction for controls:** the lever, wheel or valve a player is operating **moves instantly on their screen**; the **actual value is the server's**. When the server's value arrives, the visual eases to it (e.g. if another player moved the same lever, or the input was refused). Two players may briefly see a lever in different spots, but the value used by the physics is always the server's. Gauges (pressure, water, speed) show server values. Sounds and hand animations start locally.
- **Control locks (decided 2026-11-29):** any player can operate any shared control, but **not while someone else is using it**: grabbing a control locks it to that player until they let go (the server grants the lock; if someone else got there first, the grab is refused and the hand lets go).
- **Client-side pre-checks:** actions the client can already see are invalid (e.g. throwing a switch with a train on it) are refused locally and never animate. The server still has the final say: if the client's view was out of date (a train entered the switch on the server at the same moment, or another player got there first), the animation reverses.
- **Other actions follow the same rule:** the animation plays at once on the acting player's screen, but it only counts when the server confirms (e.g. a crate is seen being loaded but only registers as loaded once the server says so).
- Player characters on foot: standard Unreal character movement prediction.

## Replication (decided 2026-11-29)
- **Clients already know** the track layout, switch positions and each train's car order, so live updates only say where along the track things are; 3D positions come from each client's track lookup.
- **Adaptive update rates (decided 2026-11-29):** **10/s** for steady running or trains far from the client (less when far away); **20/s** when starting, stopping, braking hard, during slack action, or near the client; **20–30/s** for tumbling derailed cars. Physics runs at its own rate on the host regardless.
- **Compressed per-train updates:** lead car position and speed plus one small value per coupler gap; clients rebuild every car by walking back along the track (car length + gap). **Only changed gaps are sent**, with a **full keyframe every ~2 s** so missed packets can't cause drift.
- **Nearby-only updates:** detailed updates only for trains near or visible to each client, with a **buffer zone beyond the visible range** so cars don't look wrong when they first come into view. Distant trains get occasional updates. The host still simulates everything that moves.
- **Loose cars** are one-car trains: updates while moving, one "at rest" message when they stop, nothing while parked.
- **Derailments:** a reliable derailment event, then the affected cars send packed 3D transforms (~30/s) while tumbling, then one final "at rest" transform each.
- **Joining players** get one full snapshot (all trains, parked ones included, loose cars, track and world state), then live updates.

### Message schema (draft)
**Reliable**

| Message | Contents (bytes) | Sent when |
|---|---|---|
| TrackChanged | segment IDs, geometry | Track built or removed |
| SwitchSet | switch ID (2), position (1) | Switch thrown |
| TrainFormed | train ID (2), car count (2), each car: car ID (2), type (2) | Train created or bought |
| TrainMerged / TrainSplit | train IDs (2+2), split index (2) | Coupling or uncoupling |
| CarState | car ID (2), load (2), brake state (1), wear/damage flags (1) | Loading, brakes set, damage |
| Derailed | train ID (2), first/last car (2+2), cause (1) | A derailment rule triggers |
| CarAtRest | car ID (2), 3D transform (~14) | A wrecked or loose car settles |
| Rerailed | car ID (2), segment (2), distance (3) | Car put back on the rails |
| Ownership / Purchase / Payout | IDs and amounts | As they happen |

**Unreliable (newest wins)**

| Message | Contents (bytes) | Rate |
|---|---|---|
| TrainKeyframe | train ID (2), lead segment (2), lead distance (3, mm), speed (2, cm/s + direction bit), every coupler gap (1 each, ±127 mm) | Every ~2 s and after big changes |
| TrainDelta | train ID (2), lead position + speed (7), changed-gap bitmask (cars ÷ 8), changed gaps (1 each) | 10–20/s while moving (adaptive) |
| LooseCar | car ID (2), segment (2), distance (3), speed (2) | 20/s while moving |
| WreckCar | car ID (2), position relative to derailment point (6, cm), packed rotation (6) | 20–30/s while tumbling |
| Player | player ID (1), position/facing (~10), state (1) | 20/s |

### Unreal Engine notes
- **One replicated actor per train** (not per car) with a **custom serializer** packing the fields above, inside Unreal's normal replication. One actor per car with full transforms would be ~1 MB/s per client.
- **Net dormancy** for parked trains and loose cars; **relevancy / Replication Graph** (or Iris) for nearby-only updates and priorities; per-client **rate limits** let low-priority updates thin out under load.
- Likely no custom networking library needed; confirm specifics against the engine version's docs.

## Latency and bandwidth targets
Estimate (2026-11-29) for 16 players, sixteen moving 100-car trains, 100 loose cars, two simultaneous 20-car derailments:

| Case | Per client | Host upload (15 clients) |
|---|---|---|
| Typical (changed gaps only, ~10 loose cars moving) | ~23 KB/s | ~345 KB/s (~2.8 Mbps) |
| Worst burst, every client sees everything | ~80 KB/s | ~1.2 MB/s (~9.5 Mbps) |
| Worst burst, nearby-only updates | ~27 KB/s | ~0.4 MB/s (~3.2 Mbps) |

- Client upload (controls only): ~1–2 KB/s. Join snapshot: trains and cars ~25–30 KB plus track and world state (map-dependent, one time).
- Rule of thumb: keep the game under about half the host's upload. US median fixed upload was ~68 Mbps (Q1 2026); 5G home internet ~10–18 Mbps; so nearby-only updates keep a full server within almost any modern home connection.
- At a flat 10/s these would be roughly halved (typical host upload ~1.5 Mbps; worst burst nearby-only ~1.6 Mbps); adaptive rates land between the two.
- Fallbacks for weak hosts: lower player cap, fewer trains, lower update rate; rented hosting for the dedicated server.

| Metric | Target | Worst acceptable |
|---|---|---|
| Round-trip | | |
| Tick rate | Adaptive: 10/s steady, 20/s during slack, braking and near the client | |
| Host upload, full 16-player server | ~3 Mbps (nearby-only, worst burst) | ~10 Mbps (everything visible) |

## Sessions and matchmaking

## Backend services
Auth, accounts, storage, leaderboards, telemetry.

## Hosting and cost
Provider, scaling plan, cost per CCU. Tie to [[Game Projects/Railroad Game/07-Business/Budget and Schedule|Budget and Schedule]].

## Security
Cheating threat model, DDoS, account takeover.

## Test plan
Simulated latency and packet loss, soak tests. See [[Game Projects/Railroad Game/06-Production/QA Test Plan|QA Test Plan]].

Related: [[Game Projects/Railroad Game/02-Design/Multiplayer and Social Design|Multiplayer and Social Design]], [[Game Projects/Railroad Game/05-Technical/Technical Design Document|Technical Design Document]]
