---
type: open-items
status: claimed
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/prototype]
created: 2026-12-09
---

# Prototype 1 – Open Items

Topic note: [[06-Production/Working Record/Topics/Prototype 1|Prototype 1]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Rewritten 2026-12-13 by the Prototype 1 chat on claiming the topic, against the Decision Log, the design notes and the readiness handoff's Replies. It replaces the readiness check of 2026-12-09. Nothing below is decided unless it says so; "Suggestion" marks this chat's suggestions.*

**The design the first code needs is in place.** T1–T12 are all answered (Technical design – Open Items), and so are the track data model (T6), the [[06-Production/Working Record/Topics/Train and track contract|Train and track contract]], the module split with its names, folders, habits and engine-free test build ([[05-Technical/Technical Design Document|Technical Design Document]], "Major modules"; [[05-Technical/Tools and Pipeline|Tools and Pipeline]], "Build and CI"), the test layout (D7) and D3, D4, D6, D9, D10, D11 and D16. Project setup, the track system and test oval, the train solver and the boiler can start now. What is left blocks later parts of 1a, the pass or fail call, and 1b.

**What changed since [[06-Production/Prototype 1 Scope|Prototype 1 Scope]] was written (2026-12-06), for anyone building from it** (Scope is Roadmap's and still gives the old values; lines are in Roadmap – Open Items): two trains, both *Eureka*, fired on firewood, each with 0 to 5 Flat 5s set by a debug command; one passing siding with a No. 6 switch at each end, thrown by a player at the switch, and no coupling; the layout as decided in D7 (a lap of about 1,690 m, 200 m flat stations, 46 m end curves, the east curve eased and banked 3°, the west curve eased and level, 500 m vertical curves, cut into 21 segments); a firewood stack in place of the coal bin; Logs of one size for 1b, three to a Flat 5, no stakes; the goals grouped as Train ops, Track ops, Network ops and Players (Decision Log, 2026-12-11); stop and reset in 1a, then a server-run Chaos wreck as Prototype 1's end goal; a coal engine added in 1b; Steam for online services; a Mac build at the end of Prototype 1.

### Design information the build still waits on

Each item's detail is in [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness|Handoff - Prototype 1 readiness]]. Remove a row here when its topic has answered.

| Item | Still missing | Blocks | Waiting on |
|---|---|---|---|
| D2 | Keyboard and gamepad inputs for the regulator, reverser, Brakes, firebox door and shovel, sand and the brake wheels; entering and leaving the engine; which gauges sit on the cab model and which on screen; the debug readout layout. Decided already (Decision Log, 2026-12-11): the mouse motions for levers and wheels and the wheel's 50-point window; the pressure gauge's mark at 30% of rated; brake wheels worked on foot from within reach, the tender's included | The cab, controls and player part | Accessibility, UI and controls |
| D8 | The cab camera; how entering and leaving the engine works; god mode in or out; what the second player sees while the first drives. Decided already: car-relative movement on vehicles, standard character movement on the ground, the movement logic in plain functions of our own (Technical Design Document, "Train physics"); the Players goals (on foot, entering and leaving the cab, walking the cars to the brake wheels) | The cab, controls and player part | **No owning topic:** the user to place it (Conventions, rule 2) |
| D14 | Which display is the default (gallons and pounds proposed). The imperial or metric setting is decided (Technical Design Document, "Units") | Gauge and readout labels | Accessibility, UI and controls |
| Switch throw | The interaction for throwing a switch at the switch; whether the throw shows at once or only once the server confirms (the user's leaning differs from Networking, "Authority model") | Switches in 1a | Accessibility, UI and controls, with Technical design |
| D13 | Pass lines and a time-box for 1a and 1b, still "suggested" in Prototype 1 Scope. The Prototype Log's rules ask for both before building | Calling 1a or 1b passed; by the Prototype Log's rules, the start of building | Roadmap |
| D5 | Running low within one session; whether the engine starts hot or cold. *Suggestion:* the T10 debug commands (set fire, water and fuel) may be the answer | Calling 1a passed | Roadmap |
| D15 | Sound in or out | Calling 1a passed; Audio's part only if in | Roadmap; Audio |
| D12 | The spacing of the two cranes. The 60 m platform and the 60 m drop-off zone are placed as stand-ins (D7 part 6) | 1b | Industries (Open); a stand-in if the user agrees |
| 1b coal engine | Which coal engine is added in 1b (that one is added was decided 2026-12-11) | 1b | Roadmap |
| Ghost train | What a ghost train shows (the returning player is decided, T11) | Only if 1a tests a dropped driver | Multiplayer |

**Technical design's items that touch the build** (Technical design – Open Items): the exact shape of the pull contract between Steam power and Train, declared in `CrowCore`, which no chat owns yet; the order in which the clock steps its modules; Networking's draft message table (segment and switch sizes, the lead position's 8 bytes and 1 bit, no entry for the train path); the per-client data rate cap; Iris replication switched on in the project's config; the Catch2 version written into "Third-party dependencies" when the copy is added.

**Start Here – Technical:** the "Waits on" cells for Prototype 1 (T1–T12) and Train solver (T2, T5, T7) are out of date, since every T decision is answered. They are left as they are on the user's word (2026-12-13; that file's rule 7 allows only claims, releases and new rows).

### Build breakdown

Agreed with the user on 2026-12-10, with the modules decided on 2026-12-12 (Technical Design Document, "Major modules"). The parts without a row stay here until the user opens a chat for one; then each gets a row, a topic note and an Open Items file.

| Part | What it covers | Modules | Waits on | Row |
|---|---|---|---|---|
| Project setup and putting the parts together | Folders and plugins, build targets, the build script, the engine-free test build, the data export, graybox models, the debug tools, the game module's wiring | `RailroadGame`; `CrowCore`, `CrowData`, `CrowStepClock` | Nothing in the design; the installs under "Resources to set up" | This topic |
| Track and test oval | The contract's header in `CrowCore` (written first), the track system and the test layout as data | `CrowTrackCore`, `CrowTrack` | Nothing; its own small items (Track and test oval – Open Items) | [[06-Production/Working Record/Topics/Track and test oval\|Track and test oval]] (Claimed) |
| Train solver | The per-car simulation in code and the contract's test track, tested against the vault's scripts | `CrowTrainCore`, `CrowTrain` | The contract's header (Track and test oval); which point of a vehicle its position marks (its own) | [[06-Production/Working Record/Topics/Train solver\|Train solver]] (Open) |
| Boiler and firing | Fire, pressure and water, and turning pressure and the controls into pull (A2b), checked against a reference script written first | `CrowSteamPowerCore`, `CrowSteamPower` | The pull contract's shape, to join it to the solver | Not yet |
| Train networking | One actor per train on Iris, control locks, switch settings, two clients on a dedicated server, joining through Steam | `CrowTrain`, `CrowSessions`, `RailroadGame` | The solver; Technical design's networking items above | Not yet |
| Cab, controls and player | Levers and gauges, entering the engine, standing on a moving train, brake wheels on foot, throwing a switch | `CrowAboardCore`, `CrowAboard`, `RailroadGame` | D2, D8, D14, the switch throw | Not yet |
| Loading and payout | Checkpoint 1b: the platform's two hand cranes, the logs, pushing off at the drop-off, cash | `RailroadGame` | 1a; D12 | Not yet |
| Wreck | After 1a passes: the server-run Chaos wreck for derailments and touching trains ([[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]], "Prototype 1") | `RailroadGame` (module not yet placed) | 1a | Not yet |

### Found in the Unreal project

`N:\RailroadGame\Game\RailroadGame`. Read on 5.8.1 by this chat (2026-12-09) and again on 5.9 by the Technical design chat (2026-12-12, read-only; details in Technical design – Open Items).

| Item | State |
|---|---|
| Engine | UE 5.9.0, a source build at `N:\UnrealEngine`. The empty Third Person template project was recreated in 5.9 (the user, 2026-12-11) and opens in the 5.9 editor |
| Code | Only the one game module; no plugins of our own and no Prototype 1 code yet |
| Template variants, project name, build targets | Not read again since the recreation. On 5.8.1: the Combat, Platforming and Side Scrolling variants, the name "Third Person Game Template", Game and Editor targets only |
| Linux | 5.9 asks for `v26_clang-20.1.8-rockylinux8`, not installed yet (the user is installing it) |
| Mac | Not buildable from Windows; the Mac with Xcode is needed for the build at the end of Prototype 1 |
| Online | Steam's online plugin and the Steamworks SDK are in the engine. The Iris plugin is on, but Iris replication is not (`net.Iris.UseIrisReplication` is not set) |
| Movement | Standard character movement; Mover not used |
| Rendering | On 5.8.1, the template's defaults (Lumen, virtual shadow maps, ray tracing, Substrate, the "Maximum" preset); not read again. The lighting plan is decided ([[05-Technical/Terrain\|Terrain]], "Lighting") and not yet applied |
| Source control | The git repository sits at `N:\RailroadGame`. The repository files do not yet match Tools and Pipeline, "Version control" (half of `.gitattributes` saved as UTF-16, no `lockable` flag, `.gitignore` gaps); the user is bringing them in line (Technical design – Open Items) |

### Resources to set up

| Resource | For | State |
|---|---|---|
| Linux cross-compile toolchain v26 (clang 20.1.8) | The Linux dedicated server and Linux client, built from Windows | The user is installing it |
| WSL2 with Ubuntu 22.04, clang 20 (apt.llvm.org, 20.1.8), CMake and Ninja; CMake and Ninja on Windows | The engine-free tests on both systems; the Linux server for the two-client test (T4) | The user is installing them |
| Server and Client targets, and the PowerShell build script (Windows client, Windows and Linux dedicated servers, Linux client; the engine-free tests first; `-TestsOnly`, `-SkipTests`) | 1a | Decided (T4; Tools and Pipeline, "Build and CI"); to build |
| `Plugins\Crow\` with one plugin folder per system, the `.uplugin` files and the build settings for modules ending in `Core` | Every module | Decided (Technical Design Document, "Major modules", "Folders" and "Build settings"); read in the 5.9 source, not built, so the first build tests them |
| The CMake test build: a `CMakeLists.txt` at each Crow plugin's root, the top one and `CMakePresets.json` in `Game\RailroadGame\CoreTests\`, Catch2 version 3 as a pinned copy in `CrowCore\CoreTests\ThirdParty\Catch2\` | The engine-free tests | Decided; to build |
| Template variants removed and the project renamed | A clean base | To check in the recreated project |
| The repository files fixed, then a one-time `git add --renormalize .` | Everything | The user is bringing them in line (T3) |
| Iris replication switched on in config | Train networking | Technical design's |
| Steam on Valve's shared test app ID; Steam's client library from SteamCMD for a Linux server at first run, if needed | Sessions | Decided (T12, T9); the dedicated-server details are checked by running one |
| The export script: the vault's tables as JSON in `Packs\base\` (`engines/eureka.json`, `tenders/eureka_tender.json`, `cars/flat_5.json`, `goods/logs.json`, and in `tables/` Cole's speed factors, the Davis coefficients, the grip table, braking ratios and the shoe friction curve, coupler and draft gear values, the firewood values) | The data path | Decided (T7, D16). **Yours:** write each kind's field list into [[05-Technical/Data and Save Systems\|Data and Save Systems]] as the script is built (the user's decision) |
| How a packaged build ships `Packs\base\` as plain files | Packaging | To set up |
| The vault's scripts writing reference files into `Game\RailroadGame\CoreTests\Reference\` with a fingerprint: `bench.py`, `speed_model.py`, `cutoff.py`, `descent_test.py`, `train_slack_sim.py`, `curve_train_sim.py`, `endurance.py`, `airdrag.py` (in `06-Production/Working Record/Scripts/`), and the boiler's A2b reference script, not yet written | Checking the code against the design | Decided (Tools and Pipeline, "Build and CI", row "Reference results") |
| Graybox models at real dimensions: *Eureka* with a cab interior (levers, gauges, firebox door) and its tender (brake wheel at the front), modelled so engine and tender do not touch at 29 ft radius; the Flat 5; track at 3 ft gauge; the 60 m platform with two hand cranes; the 60 m drop-off zone; a water column; a firewood stack; the 2 ft × 17 ft log; throwaway terrain under the humps (fill or sculpted, to ask with Track and test oval) | 1a, 1b | Cab detail waits on D2, the cranes' spacing on D12 |
| The debug tools: commands, readouts and the session log | 1a | Decided (T10; Tools and Pipeline, "Debug and cheat tools") |
| A third-party notices file (nlohmann/json so far) | Shipping builds | Decided (Technical Design Document, "Major modules") |
| A second machine and one tester; a Linux machine or Steam Deck; the Mac with Xcode | The 1a pass line; platforms; the Mac build | – |

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.
