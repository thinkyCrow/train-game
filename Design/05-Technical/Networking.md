---
type: technical
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/technical, gdd/networking]
created: 2026-11-26
---

# Networking

## Topology
- [ ] Listen server / host: the plan until 2026-12-04 (one player's game is the server). Superseded by the dedicated server below. **Single player runs a local server** (decided 2026-12-06, user's idea): set to single player, it can pause; a setting toggle turns it into a multiplayer server without restarting.
- [x] **Dedicated server from day 1** (decided 2026-12-04, Roadmap chat): players host and run a server build themselves, Minecraft-style, on their own machine or rented hosting. Maximum 16 players. Note from the earlier plan: running it on a home network doesn't raise upload bandwidth.
- [ ] Offline / none
- [ ] Peer to peer
- [ ] Backend services only (async)

## Authority model
- **The server simulates every moving train** (per-car masses along the track; see Mechanics A1d) and is the authority. Parked trains skip simulation until woken.
- **Server-authoritative with interpolation (decided 2026-11-29):** one reliable state everyone shares (players can operate the same levers on the same train). Clients draw trains between updates; no client-side physics prediction (it would break shared control).
- **Cosmetic prediction for controls:** the lever, wheel or valve a player is operating **moves instantly on their screen**; the **actual value is the server's**. When the server's value arrives, the visual eases to it (e.g. if another player moved the same lever, or the input was refused). Two players may briefly see a lever in different spots, but the value used by the physics is always the server's. Gauges (pressure, water, speed) show server values. Sounds and hand animations start locally.
- **Control locks (decided 2026-11-29):** any player can operate any shared control, but **not while someone else is using it**: grabbing a control locks it to that player until they let go (the server grants the lock; if someone else got there first, the grab is refused and the hand lets go).
- **Client-side pre-checks:** actions the client can already see are invalid (e.g. throwing a switch with a train on it) are refused locally and never animate. The server still has the final say: if the client's view was out of date (a train entered the switch on the server at the same moment, or another player got there first), the animation reverses.
- **Other actions follow the same rule:** the animation plays at once on the acting player's screen, but it only counts when the server confirms (e.g. a crate is seen being loaded but only registers as loaded once the server says so).
- Player characters on foot: standard Unreal character movement prediction. **On a train, car-relative movement (decided 2026-12-11, T5 part 5):** the player is held as the vehicle plus a position in its own space and placed on the vehicle wherever each machine draws it ([[05-Technical/Technical Design Document|Technical Design Document]], "Train physics", row "Players on a train"). Ground movement stays on the standard system for now (decided 2026-12-12); Mover can be looked at again later.

## Replication (decided 2026-11-29)
- **Clients already know** the track layout, switch positions and each train's car order, so live updates only say where along the track things are; 3D positions come from each client's track lookup.
- **Adaptive update rates (decided 2026-11-29):** **10/s** for steady running or trains far from the client (less when far away); **20/s** when starting, stopping, braking hard, during slack action, or near the client; **20–30/s** for tumbling derailed cars. Physics runs at its own rate on the server regardless.
- **Compressed per-train updates:** lead car position and speed plus one small value per coupler gap; clients rebuild every car by walking back along the track (car length + gap). **Only changed gaps are sent**, with a **full keyframe every ~2 s** so missed packets can't cause drift.
- **Nearby-only updates:** detailed updates only for trains near or visible to each client, with a **buffer zone beyond the visible range** so cars don't look wrong when they first come into view. Distant trains get occasional updates. The server still simulates everything that moves.
- **Loose cars** are one-car trains: updates while moving, one "at rest" message when they stop, nothing while parked.
- **Derailments:** a reliable derailment event, then the affected cars send packed 3D transforms (~30/s) while tumbling, then one final "at rest" transform each.
- **Joining players** get one full snapshot (all trains, parked ones included, loose cars, track and world state), then live updates.

### Message schema (draft)
Type numbers in these messages (a car's type, for example) are small numbers the server matches to item IDs in a table sent when a player joins; files use the readable IDs ([[05-Technical/Data and Save Systems|Data and Save Systems]], "Item IDs"; decided 2026-12-12).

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
- **Replication system: Iris, from prototype 1 (decided 2026-12-10, the user's choice; Technical design chat, T5).** Unreal's newer replication system is turned on for the project in place of the older default one. Chosen for the long term: the full game has many more moving pieces than prototype 1's one train, trains grow, and the older system may not carry into UE 6. **No Replication Graph**: it belongs to the older system. To check once UE 5.9 is built: Iris's status in 5.9, and whether Mover works with it ([[05-Technical/Technical Design Document|Technical Design Document]], "Train physics").
- **One replicated actor per train** (not per car) with a **custom serializer** packing the fields above, inside Unreal's normal replication. One actor per car with full transforms would be ~1 MB/s per client. **Decided 2026-12-10 (Technical design chat, T5):** the serializer is a custom Iris serializer, and it only calls packing code that lives in the plain C++ core, so the bit layout is tested without the engine. The packing code is part of the Train library, not a module of its own (decided 2026-12-12; [[05-Technical/Technical Design Document|Technical Design Document]], "Major modules"). Iris filtering does nearby-only; a prioritizer of ours sets the 10/s and 20/s rates from distance and from what the train is doing. **Fallback** if the Iris serializer stalls the build: the same packed bytes sent as plain unreliable messages, which also work under Iris.
- **Keyframes under Iris (to confirm against the UE 5.9 source):** Iris sends changes against the last update a client confirmed, which solves the drift the ~2 s keyframe was written for. The keyframe rule above stays until that is confirmed.
- **Net dormancy** for parked trains and loose cars; **Iris filtering and prioritization** for nearby-only updates and priorities (2026-12-10; was "relevancy / Replication Graph (or Iris)"); per-client **rate limits** let low-priority updates thin out under load.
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

**Data rate cap per client (decided 2026-12-10):** the engine's per-client cap is set from the table above and kept as a data value (the figure is not yet chosen). At the cap, Iris sends the highest-priority objects first and the rest wait, so a connection is never overrun. Estimate of 2026-12-10, not measured: Iris adds a few bytes of labelling per train per update; if its change tracking sent every gap on every update, sixteen moving 100-car trains near one client at 20/s would be about 35 KB/s per client (about 4 Mbps of host upload).

## Sessions and matchmaking
**Online service for prototype 1: Steam (decided 2026-12-12, the user; T12).** Player identity, the server list and sessions, friend invites and the version check on join go through Steam's online services, on Valve's shared test app ID until the game has its own Steamworks app (needed for the store page anyway). Steam is the planned store, so the work carries into release; Unreal's online layer sits between the game and the service, so EOS can be added later for other stores (for example through Epic's "EOS Plus", which pairs EOS with Steam). Neither service hosts the server. To check on 5.9: forum reports of setup trouble with Steam dedicated servers on recent versions (an Epic staff reply on 5.8 pointed to a fix; a plugin seller lists three snags on 5.6–5.8). **A plugin of its own (decided 2026-12-12, the user):** the sessions code (server list, invites, joining a friend, direct connect, the check on joining) is its own Unreal plugin for reuse in other games; the game hands it the build version and pack list ([[05-Technical/Technical Design Document|Technical Design Document]], "Major modules"). **Joining the prototype 1 server (decided 2026-12-12, the user; T9).**

| Step | How |
|---|---|
| Server | The dedicated server signs in to Steam on the test app ID and appears in the server list. Which platform it is built for (Windows or Linux) is T4 |
| Finding it | From the Steam server list in the game, from a friend invite, or by **right-clicking a friend in Steam and choosing to join their game** (the user's addition), which takes the player to the server that friend is on |
| Fallback | Direct connect by address and port, as a debug command, for when Steam is what is being debugged |
| Version check | Before the player enters, the client sends its game build version and its pack list (each pack's ID, pack version and file format version). They must **match the server's exactly**, or the join is refused **with a message naming what differs**. Prototype 1's rule; Multiplayer may relax it later (fetching a missing mod, for example) |
| After the check | The join snapshot and live updates ("Replication") |

What a returning driver finds (the ghost train's details) is D17, Multiplayer's.

## Backend services
Auth, accounts, storage, leaderboards, telemetry.

## Hosting and cost
Provider, scaling plan, cost per CCU. Tie to [[07-Business/Budget and Schedule|Budget and Schedule]].

## Security
Cheating threat model, DDoS, account takeover.

## Test plan
**Decided 2026-12-10:** bandwidth is measured at checkpoint 1a with Unreal's network profiler and compared with "Latency and bandwidth targets" before the Iris approach counts as proven.

Simulated latency and packet loss, soak tests. See [[06-Production/QA Test Plan|QA Test Plan]].

Related: [[02-Design/Multiplayer and Social Design|Multiplayer and Social Design]], [[05-Technical/Technical Design Document|Technical Design Document]]
