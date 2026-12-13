---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: UE 5.9 plugin review (a chat with no claimed topic)
for: Technical design; Terrain and map generation; Map and world design; Track building and terrain
tags: [gdd/production, gdd/handoff, gdd/technical]
created: 2026-12-12
---

# Handoff: UE 5.9 plugins, terrain and wreck physics

From a chat that claimed no topic (a review of UE 5.9 plugins against the vault, 2026-12-12) to the **Technical design**, **Terrain and map generation**, **Map and world design** and **Track building and terrain** chats. Findings were checked against the engine source at `N:\UnrealEngine` (5.9.0, read only) and `RailroadGame.uproject` as of about 01:30 on 2026-12-12. This chat changed no design note and wrote nothing to the Decision Log.

**Decided** items are recorded in the design notes and the Decision Log. "The user's word" below is what the user said in this chat, for the owning topic to confirm and record. Everything else is a suggestion.

## Decided (for context)

| Item | Decision | Where recorded |
|---|---|---|
| Players on a moving train | Car-relative movement | [[05-Technical/Technical Design Document\|Technical Design Document]], "Train physics", row "Players on a train"; Decision Log, 2026-12-11 |
| Trains on the rails | Our own solver; no Chaos rigid bodies or joints | Technical Design Document, "Train physics", row "Solver" |
| Wrecks after checkpoint 1a | A server-run Chaos wreck, drawn about 100 ms in the past | [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]], "Prototype 1"; Decision Log, 2026-12-11 |
| Ground height | One function; nothing else asks the landscape | Technical Design Document, "Track data model", row "Ground height" |
| Track-made cuts, fills and tunnels | A stretch goal after 1.0; free terraforming stays out | [[02-Design/Systems/Track\|Track]], D1; [[06-Production/Scope and Roadmap\|Scope and Roadmap]] |
| Online service | Steam (T12) | [[05-Technical/Networking\|Networking]], "Sessions and matchmaking" |

## The user's word in this chat (2026-12-12), not yet recorded

| Item | What the user said | For |
|---|---|---|
| Mover | Declined in favor of the custom system (car-relative movement), to reduce or remove offset errors from the ~100 ms drawing delay | Technical design (see "Found by other chats" in its Open Items) |
| Maps | Mostly generated maps. The "curated" maps will be generations the user likes, with different feature sets | Map and world design; Terrain and map generation |
| PCG | PCG preferred over Landmass for making maps | Terrain and map generation |
| Digging | The only digging is tunnels through hills and mountains. The closest players come is a pick axe to break rocks in a track's path. Cuts in the landscape made by track are not counted as terraforming | Track building and terrain; Terrain and map generation |
| Riding cargo | The Cargo damage note's "cargo stays locked to its car" was written before kinematic bodies were known about | [[02-Design/Systems/Cargo damage and loss\|Cargo damage and loss]] (no owning topic yet: Systems Index, Owner "None yet"); Technical design |
| Fields | The user likes fields that wake struck trees and buildings, for smashed forests and holes in walls | Technical design; Terrain and map generation |
| Cargo in a wreck (later the same night) | Tumbling cargo is simulated on each machine; the server sends only where each piece comes to rest, and dust hides the difference while pieces ease into place. Suggested with it: the cars themselves stay server-run, as decided, since the landmark wreck test and rerailing need their real motion and positions; the server still simulates the cargo to know where it rests | Technical design; Cargo damage and loss (no owning topic) |
| Landscape Patch | Taken, for auto-grading the ground around generated industries. Taken before the in-game generator was confirmed (next row); whether to keep it is part of the open decision in "Terrain" | Terrain and map generation; Map and world design; Industries |
| Map generator (the next morning, 2026-12-12) | Players get a map generator in the game, alongside a few hand-curated maps to pick from. A curated map can be a generated map the user liked, saved and edited by hand | Map and world design; Terrain and map generation |
| Explosive rocks (an aside) | Big rocks that players blow up with explosives to open shortcuts, making the terrain more interactive | Track building and terrain; Terrain and map generation |

## Checked in the 5.9 source (2026-12-12)

| Item | Finding | Where in the source |
|---|---|---|
| Plugins off by default | 963 plugin files under `Engine/Plugins`; 770 start switched off (`EnabledByDefault` false or not set) | `Engine/Plugins/**/*.uplugin` |
| Iris support for Mover | Network Prediction has Iris serializers (`FNetworkPredictionProxyNetSerializer`), which suggests Epic's change (CL 48858597) is in 5.9. Not built or run. Moot while Mover stays declined | `Plugins/Runtime/NetworkPrediction/Source/NetworkPrediction/Private/NetworkPredictionNetSerializers.cpp` |
| World Partition on a dedicated server | `wp.Runtime.EnableServerStreaming` defaults to 0: the server loads every cell and streams nothing; clients stream around themselves | `Engine/Source/Runtime/Engine/Private/WorldPartition/WorldPartition.cpp` |
| Landscape in a shipped game | `ALandscapeProxy::Import` is declared inside `WITH_EDITOR`, so a shipped build cannot create a Landscape. Epic's comment in the Landscape Patch plugin confirms runtime landscape editing is not supported (row below) | `Engine/Source/Runtime/Landscape/Classes/LandscapeProxy.h` |
| Landscape Patch | Off by default, no experimental or beta flag. Patch components attached to a mesh edit the Landscape under it as the mesh moves (circle height patch; texture patch for heights or paint layers), through their own edit layer, so the original is kept. Editor only: "we don't yet support runtime landscape editing"; patches are baked into the landscape and removed for runtime | `Engine/Plugins/Editor/LandscapePatch` (`LandscapePatchComponent.h`, `LandscapeTexturePatch.h`) |
| PCG on other surfaces | Besides Landscape data, PCG has Dynamic Mesh data and world ray-hit queries, so it can dress a terrain mesh of our own | `Plugins/PCG/Source/PCG/Public/Data/PCGDynamicMeshData.h`, `PCGWorldData.h` |
| Chaos smooth correction | Networked physics can move a body to a corrected spot while its drawn mesh eases there (`ErrorCorrectionDuration`, exponential decay). It is set up for bodies Chaos replicates itself; for cargo run on each machine, the same idea done by hand may be simpler | `Engine/Source/Runtime/Engine/Private/PhysicsEngine/NetworkPhysicsSettingsComponent.cpp` |
| Mesh Partition (Mesh Terrain) in a shipped game | Has runtime modules, but the game ships sections compiled per platform by an editor-side pipeline. No runtime editing path found (not read in depth) | `Plugins/Experimental/MeshPartition` |
| Field System | The runtime is in the engine (`FieldSystemEngine` and Chaos). The Field System plugin holds only the editor module `FieldSystemEditor` | `Engine/Source/Runtime/Experimental/FieldSystem`; `Plugins/Experimental/FieldSystemPlugin` |
| Dynamic State field | Sets any rigid particle static, kinematic, dynamic or sleeping, filtered to plain rigid bodies, destruction pieces or both. It acts only on bodies already in the physics scene | `Chaos/Public/PhysicsProxy/FieldSystemProxyHelper.h`; `Chaos/Private/PhysicsProxy/PerSolverFieldSystem.cpp` |
| Geometry Collections | Starting state is the component's `ObjectType` (kinematic, sleeping, dynamic); `ApplyKinematicField` switches it within a radius | `GeometryCollectionEngine/Public/GeometryCollection/GeometryCollectionComponent.h` |
| UMG Viewmodel | Internal name `ModelViewViewModel` (beta, off by default). Not in `RailroadGame.uproject` as of 01:30 | `Plugins/Runtime/ModelViewViewModel` |

## Plugins off by default worth a look (suggestions)

Already on in `RailroadGame.uproject` (01:30): ModelingToolsEditorMode, StateTree, GameplayStateTree, ControlRig, FullBodyIK, Iris, LiveDebugView, LiveDebugViewMcp, AudioModulation, Gauntlet, FunctionalTestingEditor, CQTest, UnrealCanvas.

| Plugin | Flag in its file | For |
|---|---|---|
| ModelViewViewModel (UMG Viewmodel) | beta | UI with Blueprints as presentation glue |
| CommonUI | – | Menus, controller and Steam Deck input |
| SubtitlesAndClosedCaptions; TextToSpeech; SlateScreenReader | beta; –; – | Accessibility |
| OnlineSubsystemSteam; SteamSockets | – | T12, Steam |
| OnlineServicesEOS; EOSShared | – | Other stores and cross-play later |
| GeometryCollectionPlugin; Fracture; FieldSystemPlugin | beta (Fracture and Field System are editor only) | The damage plan; wrecks; destructible world props |
| ChaosCaching | experimental | Recording and playing back a simulation |
| AudioMotorSim | experimental | Vehicle sound built from parts |
| MotoSynth | experimental; its own description says it is not supported | A granular engine-sound study, close to Audio's "short grains shaped by the physics" |
| PCGBiomeCore; PCGWaterInterop; PCGGeometryScriptInterop | experimental; experimental; beta | Maps (PCG itself is on by default) |
| Water; Landmass; WaterAdvanced | experimental; beta; experimental | Rivers and lakes on a Landscape |
| MeshTerrainMode; MeshPartition; MeshPartitionWater | experimental | Mesh Terrain |
| DynamicWind | experimental ("extremely experimental") | Foliage wind |
| SunPosition; DaySequence | –; experimental | Calendar; Weather |
| MassGameplay, MassAI, MassCrowd, MassCharacters, ZoneGraph; SmartObjects | experimental; – | Passengers and townsfolk |
| PythonScriptPlugin; EditorScriptingUtilities | beta | Editor scripting, including 5.9's Landscape editor subsystem |
| Agent toolsets (PerfToolset, PhysicsToolsets, MetaSoundToolset, CommonUIToolset, AutomationTestToolset and others) | experimental | Working with AI agents in the editor |

- **On by default, nothing to turn on:** PCG, EnhancedInput, Niagara, RiderSourceCodeAccess, ChaosVD, TraceUtilities.
- **Networking Insights** is a view in Unreal Insights, not a plugin: start the game instances with `-trace=net -NetTrace=1` (add `-tracehost=localhost` when running from the editor). Suggested for measuring bandwidth at checkpoint 1a. Not checked: how it shows data packed by a custom Iris serializer.
- **Left out on purpose:** ChaosVehiclesPlugin (our own solver), ReplicationGraph (Iris), GameFeatures (the content packs, Data and Save Systems), Mover (declined), GameplayAbilities (stats live in the core and the JSON files, wear is Durability Units in the core, and player actions are requests the server approves; worth another look only if the player character gets its own stats or timed abilities).

## Terrain (for Terrain and map generation, with Map and world design)

| Option | Fits the one-height ground function | Can be built in a shipped game | Runtime tunnels, cuts, broken rock | Maturity | Work |
|---|---|---|---|---|---|
| Landscape (with Landmass and Water) | Yes, a height field | No | Not officially; tunnels need a hole at each portal | Landscape production; Landmass beta; Water experimental | Least |
| Mesh Terrain (Mesh Partition) | Overhangs give a position two heights | No path found | None found | Experimental; Epic on its forum: much work left before production-ready. Needs a World Partition level | Middle |
| A terrain mesh of our own, built from the map's own height data | Yes | Yes | Yes, as our own edits (the plan behind the ground-height function) | Ours | Most: LOD, streaming, collision, materials |

Suggestions:
- **The deciding question is answered** (the user's word above): players generate maps inside the shipped game. A shipped build cannot create or reshape a Landscape, so generated maps cannot use it. **Open, for the Terrain and map generation chat to settle with the user first:**
  - **Option A, two terrain systems:** curated maps on Landscape with Landscape Patch, generated maps on a terrain mesh of our own. Two of everything (materials, wreck collision, ground-height backends, pad grading), and the two kinds of map can look and behave differently.
  - **Option B, one terrain system (suggested):** a terrain mesh of our own for every map; curated maps are generator output saved as finished files and edited by hand. Pad grading becomes a generator step in the height file, so the ground-height function sees it; track-made cuts, tunnels and blasted rock after 1.0 are edits to the same data; PCG dresses both kinds of map. Prototype 1's test terrain stays on Landscape, as decided. Under B, Landscape Patch has no use in the shipped game; its grading would live in the Landscape, not the height file, giving the ground two sources of truth.
  - **What B must build that Landscape gives free:** level of detail (chunks with a few detail levels and hidden seams; god mode's whole-table view depends on it; a 4 × 4 km map at a 1 m grid is 16 million points), collision for walking and wreck bodies (triangle collision per chunk, built at runtime; trains read heights from the height file and need none), terrain materials (the generator also writes a paint texture that one material blends, with slope and height) and streaming (chunks near each player; at 16 km² the whole map may fit in memory at low detail). Roughly several weeks of work for one developer before it matches Landscape's look; a third-party plugin may cover much of it.
- **Ways around Landscape's editor-only limit, and why they fall short:** shipping maps generated ahead of time in the editor (players never get a map not made in advance, the download grows with each map, the Workshop is limited to editor-made maps); changing our source-built engine to allow runtime Landscape edits (height texture, collision, detail levels and data stripped from shipped builds; carried through every upgrade, UE 6 included); a third-party runtime Landscape plugin (collision is usually the weak spot; none checked on 5.9). Epic's comment says runtime editing is not supported "yet", with no date.
- **Curating a saved map under B (suggested):** load the height file into a temporary Landscape in the editor, sculpt with Unreal's tools (Landscape Patch could help here), and export the heightmap back to the file (Landscape mode can export heightmaps; height range and grid size must match exactly). Or edit the file as a 16-bit heightmap in a tool such as Gaea or World Machine. Industry and town placements are JSON, edited directly or placed as actors in the editor and exported. Store a curated map as its finished files, not as a seed, so regenerating does not lose hand edits. The same tools could become the player map editor (Feature Comparison: a map editor is only an idea).
- **The pipeline (suggested):** the generator writes the heights to our own height file (the map's own height data behind the ground-height function); the heights become terrain (imported into a Landscape when maps are generated in the editor, a terrain mesh of our own when generated in the game); PCG dresses it. Only the middle step changes if the route changes. A deterministic generator lets a shared map (T11, the Workshop) be its seed and settings.
- **Landscape Patch (taken, the user's word above; keep or drop is open)** grades the pads of industries, stations and tunnel portals wherever they are placed, but only in the editor; it does nothing for maps generated in the game or for track-made cuts at runtime.
**Alternatives to Landscape (checked in the 5.9 source, 2026-12-12)**

| Alternative | Built in a shipped game | Collision | Status | Fit |
|---|---|---|---|---|
| Mesh Terrain (Mesh Partition) | No way found | Yes | Experimental | Editor-built; overhangs do not fit the one-height ground. Out |
| A terrain mesh of our own on Dynamic Mesh (the component is in the engine; the Geometry Scripting plugin, off by default with no experimental flag, builds and edits it) | Yes | Yes, built at runtime | – | The main Option B candidate |
| Procedural Mesh Component | Yes | Yes | On by default | Older and simpler, slower to update; fine for chunks built once |
| Third-party runtime mesh or voxel terrain plugins | Yes | Varies | Not checked on 5.9 | Some include detail levels and streaming; voxel ones also do tunnels and digging. Evaluate before writing our own |
| Virtual Heightfield Mesh | Draws from a height texture, which can be made at runtime | None; drawing only | Experimental | Could draw distant terrain cheaply beside simple collision near players. Niche |
| Static mesh tiles exported from the generator | No; made in the editor | Yes | Production | The ahead-of-time route with meshes; same limits |

- **Tunnels** leave the hill's surface as it is; they need a hole at each portal and an interior mesh. **Cuts** change heights. **Pick-axe and explosive rocks** can be separate breakable objects (Geometry Collections) sitting on the terrain, broken by a field; this works with any terrain system. Explosives are already a cargo, and explosive amounts for tunnels are open in Track building and terrain.
- **World Partition** for game maps, even at 16 km²: the dedicated server loads everything by default (above), clients stream, HLODs give god mode a cheap view of the whole table, and one file per actor suits Git LFS locking. Mesh Terrain needs it, so it keeps that door open. The prototype 1 test level does not need it.
- **PCG** places forests, rocks, fences and town clutter by rules, in the editor or at runtime, and can generate per World Partition cell. It dresses the ground; it does not make the heights. Scatter that matters to play (trees that can fall across the track) must match on every machine: generated on the server, or from the same seed everywhere.
- **The diorama's table edge** (One-Pager: the edges of the world are the edges of the table) can be a mesh around the map with any terrain system.

## Wreck physics and cargo (for Technical design)

- **Handing a car to Chaos** costs little CPU. Switching an existing kinematic body to dynamic is a state change. Creating a body at the moment of derailment is cheap for one car, since collision shapes are made at cook time; a long train derailing in one frame could hitch, so measure, and if it does, give cars kinematic bodies ahead of time. Geometry Collections cost more to set up than plain mesh bodies. Set each body's velocity and turn rate (speed ÷ radius) from the solver, and the real mass and centre of gravity, or it visibly jumps.
- **Riding cargo as kinematic bodies** (suggestion; see the user's word above): a third state between "no body" (the Cargo damage note's "locked to its car") and "dynamic". Releasing cargo becomes a state change, a wreck's field can wake every piece in its radius, and kinematic bodies touching kinematic or static ones produce no contacts. The cost is updating each riding body every physics step on the server: make the body the unit the securement rule releases (a bundle or stack, not each log) and measure. The securement rule stays in the solver; riding cargo needs no replication either way.
- **Fields for the world** (the user's interest above): buildings as Geometry Collections that start kinematic or anchored, woken by a field at the hit. Trees are likely foliage instances, which are not physics bodies, so swap the instances inside the field's radius for pooled physics trees first. Run it on the server for anything that can block the track; splinters and dust can run on each machine. Wreck sites become memorials, so the broken state must be saved and sent to players who join later; Chaos does not save it.

**Network estimate: 100 cars of cargo in one wreck** (estimate, not measured). Uses Networking's WreckCar message (14 bytes: car ID, position, rotation) at 20–30/s, plus up to 4 bytes of Iris labelling per object. Logs: 9–12 per car typical (1.1–2.4 t logs on log cars rated 13.6 t to Flat 20s at 18.1 t; Rolling Stock, "Logs by size"), so 1,000–1,500 for 100 cars.

| Case | Per client watching | Host upload, 15 clients watching |
|---|---|---|
| Networking's budget (worst burst, nearby only) | ~27 KB/s | ~3 Mbps (10 Mbps worst acceptable) |
| 100 cars tumbling (already in Networking's model) | ~42 KB/s | ~5 Mbps |
| 1,000–1,500 logs replicated while tumbling | ~280–810 KB/s (10–30× the budget) | ~34–97 Mbps |
| The same logs, final resting place only (reliable, once) | ~24 KB in total | ~360 KB in total |
| Coal, ore or grain as one shift value per car (2–3 bytes, changed cars only, up to 20/s) | up to ~4–6 KB/s | under 1 Mbps |
| Coal as rigid lumps (about 3,600 lumps of ~5 kg per 18 t car) | 360,000 bodies: beyond the server's CPU before the network | – |

Suggestions from the estimate:
- **Logs are the expensive cargo; bulk is cheap if it is not rigid bodies.** Each client runs the tumbling cargo itself, as a cosmetic simulation; the server sends only where each piece comes to rest, and clients ease their pieces there under the dust. Chaos is not deterministic across machines, so pieces differ while tumbling; their resting places, which matter for blocking the track and for the wrecking train's recovery, come from the server.
- **Bulk shifting** as one value per car (how far the heap has moved along and across the car), drawn locally with heap meshes and Niagara, plus one message per spilled heap on the ground.
- **Coupler forces do not come free from Chaos.** A dynamic load on a kinematic car cannot push back on it (a kinematic body has unlimited mass), so the couplers would never feel it; feeding Chaos contact forces back into the solver would couple two physics systems running at different rates. The Decision Log also rejected Chaos for trains (stiff coupler chains jitter; the step test needed 240–2,400 steps a second once the draft gear bottoms out). A cheaper route, suggested: one load-shift state per car in the solver, like the planned slosh pendulum (Cargo damage and loss, "Cargo causing derailments"), feeding the centre of gravity and the lengthwise surge into the couplers. The same value drives what players see and is the one small value sent per car. It adds to the solver rather than replacing anything: a load slides or sloshes slowly, so it can run in the 60-a-second step, about 6,000 small updates a second for 100 cars, negligible next to the coupler springs at 2,400 a second. Needed only if shifting loads should change handling.

## For you to decide

| Topic | Item | Notes (suggestions unless marked) |
|---|---|---|
| Technical design | Record Mover as declined (the user's word above) | Networking, "Authority model", already gives players on foot standard character movement |
| Technical design | How much of a wreck replicates while tumbling; the per-client data rate cap | The estimate above |
| Technical design, with Train solver | A per-car load-shift state in the solver | The estimate's last suggestion |
| Technical design | Riding cargo as kinematic bodies | Cargo damage and loss has no owning topic yet |
| Terrain and map generation | **First:** Option A or B, and keep or drop Landscape Patch; then evaluate the runtime terrain options (Dynamic Mesh, Procedural Mesh, third-party plugins) | Section "Terrain" |
| Terrain and map generation | World Partition; the PCG pipeline; water | Section "Terrain" |
| Terrain and map generation, with Technical design | Destructible trees and buildings: fields, saving and syncing the broken state | Section "Wreck physics and cargo" |
| Map and world design | Record the in-game generator and curated maps (the user's word above); map size; the generator's rules | |
| Track building and terrain | Pick-axe rocks in a track's path; explosive rocks that open shortcuts; tunnel portals | The user's word above |
| Terrain and map generation, with Map and world design and Industries | Record Landscape Patch for industry grading; which buildings carry patches | The user's word above |
| Technical design | Record cargo simulated on each machine with resting places from the server; change Networking, "Derailments", to match | The user's word above |

## Replies

Written by the receiving chat, dated.

- 2026-12-12, Terrain and map generation: topic claimed. **Decided by the user:** Option B, a terrain mesh of our own for every map; pad grading is a generator step and **Landscape Patch is dropped** (the generator has to handle it anyway), so the row "Record Landscape Patch for industry grading; which buildings carry patches" in "For you to decide" falls away; until the generator exists, test maps may be Landscape stand-ins. Recorded in [[05-Technical/Terrain|Terrain]], "Terrain system", and the Decision Log. The runtime options were evaluated and nothing is chosen yet: Terrain, "Runtime options looked at". Two things to read with section "Terrain" above: the track changes the ground before any after-1.0 work (Track, D1: the 0.3 m grading allowance, and the user's aim of cuts and fills in 1.0), which is one of the reasons for B; and a terrain mesh of our own gets no distance fields in 5.9, so lighting without hardware ray tracing is the main risk (Terrain, "Checked in the 5.9 source").
- 2026-12-13, Map and world design: **recorded on the user's word:** players get a map generator in the game, alongside a few curated maps and the map editor, in 1.0 or later ([[03-Content/Level and Content Design|Level and Content Design]], "Map generator"; Decision Log, 2026-12-13). The row "Record the in-game generator and curated maps" under "For you to decide" is done.
