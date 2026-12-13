---
type: technical
status: draft
stage: pre-production
solo-essential: true
tags: [gdd/technical]
created: 2026-11-26
---

# Technical Design Document

## Platforms and target specs
**Decided (2026-12-04, Roadmap chat; moved here from [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan", 2026-12-09):** Windows, Linux and Mac built from the start (priority in that order; Linux covers Steam Deck); cross-play from the start; VR after 1.0

| Platform | Min spec | Target FPS | Resolution |
|---|---|---|---|

## Engine and tooling
- Engine / version: **Unreal Engine 5.9, built from source** (the source build is needed for dedicated servers: decided 2026-12-04, Roadmap chat). Decided by the user on 2026-12-10, the day 5.9 was released: it adds tools for working with AI agents (Unreal Canvas, Unreal Assistant, an expanded Unreal MCP). This replaces the same day's T1 decision to stay on 5.8, which rested on 5.8 being the last UE 5 release. **Upgrade done (the user's word, 2026-12-11):** the engine is upgraded to 5.9 and the empty Third Person template project recreated in 5.9. What is still to check in the new project (the Linux cross-compile toolchain version, Iris's status and whether Mover works with it) is in [[06-Production/Working Record/Open Items/Technical design - Open Items|Technical design – Open Items]]. 5.9 hotfix releases are taken as they come. Looked at again when UE 6 early access lands (Epic's target: end of 2027, full release 12–18 months later) (Technical design chat, T1)
- IDE: JetBrains Rider, not Visual Studio (stated by the user, 2026-12-10)
- Language(s): **C++ for every system that simulates or syncs**: the train solver, boiler and fire, the track graph, the per-train replication serializer, data loading, saves and control locks. **Blueprints for presentation glue only**: UMG widgets, cab lever and gauge animation hookups, sound and VFX triggers, and test-level scripting. No tuning value lives in code or in Blueprint defaults; all come from data ("Data model") (decided 2026-12-10, Technical design chat, T2)
- Key plugins / middleware: Iris, Unreal's newer replication system, from prototype 1 (decided 2026-12-10): [[05-Technical/Networking|Networking]], "Unreal Engine notes"
- Source control and branching: Git with LFS and a GitHub remote; a branch per prototype checkpoint (decided 2026-12-10, T3): [[05-Technical/Tools and Pipeline|Tools and Pipeline]], "Version control"
- Build system / CI: one PowerShell build script for the Windows client, Windows and Linux dedicated servers and the Linux client; the two-client test on the Linux server in WSL2; a Mac build at the end of Prototype 1 (decided 2026-12-12, T4); the engine-free test program is built with CMake, not Unreal's build tool (decided 2026-12-12): [[05-Technical/Tools and Pipeline|Tools and Pipeline]], "Build and CI"

## Architecture overview
**Modular systems (the user's idea, accepted 2026-12-12; User Ideas, "Modular/Portable Systems").** The game's own systems are built as modules or packages with clear boundaries, so they can be reused in other games or offered on an asset store for other developers. The engine-free core ("Train physics", row "Core") and the player-movement rule already follow it. The layers are decided (below). Which systems are modules and where each sits is decided too ("Major modules"). How they depend on each other, their names and places in the repository, and which are meant for reuse or distribution are still to settle ([[06-Production/Working Record/Open Items/Technical design - Open Items|Technical design – Open Items]]).

**Three layers of code (decided 2026-12-12, the user, from the chat's suggestion).**

| Layer | What goes in it | Rule |
|---|---|---|
| Engine-free libraries | Everything that simulates, packs bits for the network or reads data files. The engine-free core ("Train physics", row "Core") is this layer, as separate libraries so each can be reused on its own ("Major modules") | No Unreal headers or types, only standard C++. Each library builds two ways from the same files: inside the game as an Unreal module that lists no engine modules, and in the test program without Unreal. One exception (decided 2026-12-12, the user): in editor builds the build file lists Unreal's Core, for the memory allocator only; the source files still include nothing from Unreal ("Major modules", "Build settings") |
| Unreal plugins | The Unreal side of each system: actors and components, the physics-clock subsystem, the Iris serializer, spline-mesh drawing, the landscape behind the ground-height function, the hookups to character movement | May use Unreal. Holds no game-specific content, prices or rules, so it can be lifted into another Unreal project unchanged. Where it needs a game-specific answer it offers a hook the game fills in |
| Game module (`RailroadGame`) | Only what belongs to this game: its rules, pay and money, connecting the systems to each other, the adapter that copies display names and models, UI, the debug tools | May depend on anything. Nothing depends on it |

- **Dependencies point downward only.** A library never includes a plugin, and a plugin never includes the game module.
- The game module may call a library directly where no Unreal glue is needed.
- A layer is a rule about what code may depend on, not a package: what ships together (for example whether a plugin carries its library inside it) is settled with the packaging.

```mermaid
flowchart TD
  Game["Game module (RailroadGame)<br/>this game's rules, wiring, UI, debug tools"]
  Plugins["Unreal plugins<br/>actors, clock, Iris serializer, drawing"]
  Libs["Engine-free libraries<br/>solver, track, boiler, data, packing"]
  Tests["Test program<br/>runs without Unreal"]
  Game --> Plugins --> Libs
  Game --> Libs
  Tests --> Libs
```

### Units
**Decided 2026-12-10 (the user's; Technical design chat).** Calculations are metric, as [[03-Content/Rolling Stock|Rolling Stock]] already says for weights and volumes.

| Where | Units |
|---|---|
| Inside the simulation (the solver core, boiler and fire) | Metres, kilograms, seconds and newtons; pressure in pascals |
| Handing a position to Unreal | Centimetres, converted at that one point |
| Data files | **Metric (decided 2026-12-12, the user; T7 part 2)**, with the unit in every field name (for example `boiler_pressure_kpa`), the same system as the track file and the simulation, so nothing is converted between file and simulation except to the simulation's own base units. The export script converts the vault's imperial tables ([[05-Technical/Data and Save Systems\|Data and Save Systems]], "Static game data"). **Readable unit sizes and full precision (decided 2026-12-12, the user):** kPa, litres, kg and m rather than pascals and the like (the core converts to its base units on load), and every value written at full precision, with no rounding on export |
| Display | Converted in the UI, never in the simulation. **Imperial or metric, chosen by a setting (decided 2026-12-12, the user).** Which is the default (gallons and pounds is the open proposal) is with Accessibility, UI and controls (readiness handoff, D14) |
| Tests | The vault scripts' pound-and-foot results are converted for comparison: each reference script converts as it writes its reference file, which is metric (decided 2026-12-12; [[05-Technical/Tools and Pipeline\|Tools and Pipeline]], "Build and CI", row "Reference results") |

The data files are metric (T7 part 2, decided 2026-12-12; row "Data files").

### Train physics
**Decided 2026-12-10 (Technical design chat, T5).** The model itself is [[02-Design/Systems/Train simulation, wheel slip and sanding|Train simulation, wheel slip and sanding]], A1d; this is how it is built. The replication system is Iris, and train positions travel through it by a custom Iris serializer that calls packing code in the core ([[05-Technical/Networking|Networking]], "Unreal Engine notes", "Latency and bandwidth targets" and "Test plan"). Players standing on a moving train: the row "Players on a train" (T5 part 5, decided 2026-12-11). Ground movement: the standard character movement (decided 2026-12-12).

| Item | Decision |
|---|---|
| Solver | Our own solver for trains on the rails. No Chaos rigid bodies or joints for them |
| Core | Plain C++ with no Unreal object types: cars, couplers and forces go in as arrays, positions and speeds come out. Automated tests run it against the vault's scripts (`06-Production/Working Record/Scripts/`) without starting the game. Since 2026-12-12 the core is several libraries, not one block ("Major modules") |
| Clock | A server-side world subsystem owns the fixed physics clock and steps every moving train. It is the only caller of the core. **A plugin of its own (decided 2026-12-12, the user):** it steps whatever registers with it (trains, boilers) in a set order and belongs to neither the Train nor the Steam power plugin part ("Major modules") |
| Leaving the rails | Chaos takes a car only when it leaves the rails (A1d); the solver keeps a hand-off point for it. **Checkpoint 1a** stops and resets the train instead. **After 1a, still within Prototype 1** (decided 2026-12-11 by the user in the Operation and physics chat; Decision Log, two rows; [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]], "Prototype 1"): a failed check, or two trains touching, hands the train to a **server-run Chaos wreck** (solid bodies, basic, nothing for couplers yet); first task an Iris check on UE 5.9 |
| Step | **60 steps a second of game time** for everything slow: engine force, grade, curve and rolling resistance, air drag, brakes, grip and slip, the boiler and fire, and the derailment checks. The 50 ms wheel-climb hold is exactly 3 steps |
| Substeps | **40 substeps in each step (2,400 a second)** for the coupler forces and the cars' motion only; the slower forces are held through the step |
| Fixed | The step and the substep count never adapt and are not a player setting: changing them changes the physics |
| Catching up | After a hitch, at most 8 steps in one frame; past that, game time slows instead. Pause and time scale change how many steps run, never their size |
| Where it runs | Wherever the world has authority: the dedicated server now, the single-player local server later ([[05-Technical/Networking\|Networking]], "Topology"), with the same code. On the main game thread for prototype 1; it moves to its own thread only if measurement asks for it |
| Boiler and fire | Run on the server inside the 60-a-second step. Clients receive pressure, water and fire as plain replicated values for the gauges. **In the core (decided 2026-12-12, the user; T8):** each engine's fire and boiler state (fuel on the grate, fire temperature, boiler heat, the tender's active and passive pools, the smoothed pace) lives in the core and is stepped by the same clock as the train solver, from the formulas in [[02-Design/Systems/Firebox, steam and water\|Firebox, steam and water]], A2b. **Checked against a reference script:** a small script in `06-Production/Working Record/Scripts/` works out the same A2b formulas, and the core's tests must match it; it must reproduce the D4 results for *Eureka* (30% pressure in about 5 min and full in 12 from cold; cold about 19 min after a wood fire dies). The vault holds no such script yet; the chat that builds the boiler writes it first. A thrown piece or scoop follows the networking rule: the client asks, the server adds the heat unit. **Its own library (decided 2026-12-12, the user):** Steam power, separate from the Train library; it also turns pressure and the controls into pull, which the solver takes as an input ("Major modules") |
| Clients | Run no train solver. They know the track and each train's car order, receive the lead position, speed and coupler gaps (Networking, "Replication"), and place every car by track lookup |
| Client drawing | Trains are drawn about **100 ms in the past**, blended between the two latest updates. When updates are late the train carries on at its last speed for up to **250 ms**, then eases to a stop until data returns. Both are starting values for playtesting, kept in data. Prototype 1's Chaos wreck bodies are drawn the same way, about 100 ms in the past, with no prediction (2026-12-11). **The 100 ms has headroom:** the user's test found no noticeable difference up to 250 ms of drawing delay (Decision Log, 2026-12-11) |
| Cosmetic motion | Worked out on each client from that state: wheel and rod rotation, trucks turning, sway, smoke and sound. None of it feeds back into the physics (A1d) |
| Players on a train | **Car-relative movement (decided 2026-12-11, the user; T5 part 5).** A player standing on a vehicle (the engine's cab and footplate, the tender, a car's deck) is held as that vehicle plus a position in the vehicle's own space, and walks in that space. Every machine places the player on the vehicle wherever it draws the vehicle, so a player and the car under them are always shown at the same time, whatever the drawing delay; the server checks a player's moves in the vehicle's space, so the train moving between the client's time and the server's causes no corrections. The vehicles carry simple walk surfaces in their own space. Stepping on and off is ours to write. Off a train, players use **Unreal's standard character movement** (decided 2026-12-12, the user: Mover skipped for now, though Epic's Iris support for it is in the 5.9 source; Mover is still marked experimental). Car-relative movement works the same on either, so Mover can be looked at again later |
| Player movement code | **Our own logic in plain functions (decided 2026-12-12, the user).** Walking in a car's space, stepping on and off, and where a returning player lands live in functions of our own, outside the movement component; the standard character movement only calls them. A later swap to Mover then rewrites that thin calling layer, not the logic. It follows the modular-systems rule ("Architecture overview"). **Engine-free (decided 2026-12-12, the user):** these functions are the Riding library and use no Unreal types ("Major modules") |

**Why 60 × 40 (test of 2026-12-10, `06-Production/Working Record/Scripts/step_rate_test.py`, with the decided coupler values):** while the draft gear is working, 60 a second is stable but reads the peak coupler force about 10% low, and 240 a second is within 2%. Once the gear bottoms out, 60 to 240 a second blow up or give badly wrong peaks; 2,400 a second is within 2% of the converged force in clear bottoming, and about 10% low where the gear only just bottoms. The vault's own slack script runs at 2,500 a second. Cost (`step_rate_bench.c`, a bare loop of the coupler substep): about 2.8 ns per car per substep, so 16 trains of 100 cars take about 1% of one core.

### Track data model
**Being decided from 2026-12-10 (Track and test oval chat, T6).** Only the rows below are decided; what is left of T6 is in [[06-Production/Working Record/Open Items/Track and test oval - Open Items|Track and test oval – Open Items]].

| Item | Decision |
|---|---|
| Graph | Track is a graph of **segments and nodes** (decided 2026-12-10) |
| Segment | One continuous piece of track with no branch in it. It has two ends, A and B, and a length in metres; distance along it is measured from A, along the rails ("Distance" below) |
| Node | The place where segment ends meet. Every segment end attaches to exactly one node |
| Node kinds, for now | End of track (one end), joint (two ends), switch (a points end and two or more legs; an ordinary switch has two). Amended 2026-12-10 from "three ends", so a three-way switch needs no new node kind; whether three-way switches are in the game is with Track building and terrain |
| Switches | A switch is a node at the switch points. Its diverging leg is an ordinary segment, so there is no separate kind of track inside a switch. The switch's setting and its "on the switch" distance belong to the node (the two rows below) |
| Switch setting | One value for each switch: the number of the leg its points end is lined to. It changes at one instant on the server; the lever and the points moving are presentation and hold the track in no third state. The server owns it: a client asks for a throw, and the server changes the setting or refuses (the rules are in [[02-Design/Multiplayer and Social Design\|Multiplayer and Social Design]], "Switches", and [[05-Technical/Networking\|Networking]], "Authority model"). Every client always ends up with the server's value, including one that joins later or missed an update. It is kept in the save with the track, and the track file gives each switch its starting setting (decided 2026-12-10) |
| On the switch | One distance for each switch, stored on the node and measured from the node along each segment attached to it. **Stand-in for prototype 1 (the user's, 2026-12-10; the figure belongs to Track building and terrain):** the length over couplers of the longest engine plus 2 m. Today that is the Lima Shay 70-3 at about 54 ft 0 in (16.46 m; [[03-Content/Engine Data\|Engine Data]]), so 18.46 m. Kept in data, not in code. Whether it is measured to a vehicle's nearest end or to its position point waits on the Train solver's choice of position point |
| Numbers | Segments have one series of numbers and nodes another; a switch's number is its node number. A number is fixed for as long as its segment or node exists and is not given out again within a save, so a stale reference points at nothing instead of at the wrong track. Whole numbers from 1 up, stored as 32-bit; 0 means none. Prelaid track carries its numbers in the track file; when track is laid, only the server gives out new ones. The save keeps the next number of each series (decided 2026-12-10) |
| Segment ends | One end of one segment is named by the segment's number and the end letter, for example "segment 9, end B". Each node records which segment end attaches to each of its own ends (for a switch: the points end and each of the two legs). Any mix of A and B ends can meet at a node, and both ends of one segment can attach to the same node, as in a turning loop (decided 2026-12-10) |
| Position | A position on the track is a segment number, a distance from that segment's end A in metres, and a facing: toward A or toward B. The facing is the way the vehicle's front points, not the way it is moving. This is the shape [[05-Technical/Networking\|Networking]]'s train messages already use (decided 2026-12-10) |
| Precision | Distances are double-precision in the core: once a draft gear bottoms out, the decided stiffness turns 1 mm of position error into about 213,000 lbf of coupler force, and single precision resolves only to about 1 mm at 10 km along a segment. The wire format stays in whole millimetres, as Networking has it |
| Moving along | Going past a segment's end means passing through its node onto the segment attached there. At a joint, onto the one other segment. At a switch from the points end, onto the leg the switch is set for. At a switch from a leg, onto the points end. When that leg is not the one the switch is set for, and at an end of track, the walk reports it and the caller applies the rule in [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]] ("Running through a switch set for the other leg", decided 2026-11-30) |
| Entering a segment | Front-first by end A: the distance starts at 0, the facing is B and the distance counts up. By end B: the distance starts at the segment's length, the facing is A and the distance counts down. Backing in, the facing is the other way. The vehicle keeps pointing the same way in the world; only the label changes |
| Train path | For each train the server keeps one ordered list of the segments the train stands on, front to tail, each with the direction it is crossed (A to B, or B to A). The list changes only when the train's front enters a segment or its tail leaves one. Every walk that places a train's cars follows the path, on the server and on clients; switch settings decide only where the front goes next. The server sends the path to clients with the train's slower-changing state, so a client never works out for itself which way a train went through a switch, and it checks whether a train is on a switch the same way the server does (decided 2026-12-10) |
| Shape | Each segment's shape is stored as two descriptions, each a function of distance along the segment: the **plan** (the line seen from above) and the **profile** (heights along it). Both are ordered lists of elements (decided 2026-12-10) |
| Plan | A starting point and heading at end A, then the elements in order. Kinds: a straight (its length); an arc (its length, its radius, and left or right); an **easement** (added 2026-12-10): a spiral whose curvature changes evenly along its length from its value at one end to its value at the other, so it joins a straight to an arc or two arcs of different radius (its length, the radius at each end or "straight", and left or right). An easement is never tighter than the arc it joins, so curve limits are still checked against the arc. Whether the test layout uses easements, and how long, is settled with its drawn alignment; how long easements should be in general, and whether laying tools add them, is with Track building and terrain |
| Profile | A starting height at end A, then the elements in order. Kinds: a constant grade (its length and its grade); a **vertical curve** (added 2026-12-10): a circular arc in the vertical plane that rounds the change from one grade to another (its length on the map and the grade at each end). Whether the test layout uses vertical curves, and how long, is settled with its drawn alignment; how gentle they must be in general, and whether laying tools add them, is with Track building and terrain |
| Bank | A third description, the bank (superelevation), as its own ordered list of elements (decided 2026-12-10). Kinds: a constant bank (its length and its angle) and a ramp, where the bank changes evenly from one angle to another and the track twists (its length and the angle at each end). The list is optional: a segment without one is level across the rails throughout. The bank is an **angle in degrees**, positive when the track leans to the right travelling from A to B (into a right-hand curve). An angle does not depend on the gauge, so it is stored as if there were several gauges (user); on 3 ft gauge 1 inch of rail elevation is about 1.5°. The track turns about its centre line, so banking does not change the heights the profile gives. How much bank a curve gets, the most allowed and how quickly it may twist are with Track building and terrain ([[02-Design/Systems/Track\|Track]]); any bank on the test layout is a stand-in until then |
| Exact, not sampled | Position, direction, curvature and grade at any distance come from formulas on the elements, not from stored points, so the server and every client work out the same answer and an arc's radius is the same throughout. An easement's position has no simple formula; it is worked out by one fixed numerical recipe, the same on every machine and accurate to far below a millimetre. A vertical curve, being circular, has an exact formula between rail distance and map distance in both directions |
| Swappable | Nothing outside the track system reads the elements. The train solver, the car placement and the networking ask only for the position, direction, grade and curvature at a distance on a segment. Each element names its kind, so kinds can be added (easements and vertical curves are still to decide; a spline could be one). This keeps brainstorm idea 8 open: which shapes are allowed and how players lay them stay with Track building and terrain |
| Drawing | Rails and ties are drawn with Unreal's spline meshes, fed with points and directions the track system works out from the elements: once when track is loaded or laid, and again only for a segment that changes. Trains never follow the drawn rails; every position comes from the elements |
| Ground height | One function, "ground height at this map position" (a map position in metres in, a height in metres out), is the only way any system asks for the ground's height; nothing else asks Unreal's landscape directly. It is declared in the core so engine-free code can call it. Behind it, for prototype 1: Unreal's landscape, answered by the Unreal side. Behind it, later: the map's own height data plus edit layers on top (track cuts and fills, wreck craters), with the original never changed. Callers do not change when the source does. The track never asks it for its own heights; those come from its profile (decided 2026-12-10) |
| Distance | Distance along a segment is measured **along the rails**, following the slope, not on the map (the level distance a flat map shows). The file's element lengths stay in map metres, as a survey gives them, and the track system works out the rail length from the plan and profile together: 300 m of map at 4% is 300.24 m of rail. A car therefore keeps its true length on a grade (decided 2026-12-10) |
| Axes | The core uses Unreal's ground axes, in metres, with height up, so handing a position to Unreal is only the ×100 to centimetres of "Units", with no mirroring |
| Heading | In degrees, measured as Unreal measures yaw: 0° along +x, increasing clockwise seen from above |
| Left and right | Judged travelling from end A to end B. A right arc turns clockwise seen from above |
| Grade | Rise over map distance, as a percent, positive when climbing from A to B: the figure [[03-Content/Hauling Benchmarks\|Hauling Benchmarks]] uses. How a grade becomes a force on a car is the train solver's, from the design's rule |
| Curvature | 1 ÷ radius, taken on the map, signed for left and right. It steps at once where a straight meets an arc directly, and changes evenly along an easement |
| Lookup | For a segment and a distance, the track system returns the position, the direction of the track including its slope, the grade, the curvature and the vertical curvature (1 ÷ the vertical radius on a vertical curve, zero elsewhere). No design rule uses the vertical curvature yet. It also returns the bank |

**Track file fields (decided 2026-12-10).** What the track file holds. How it is written follows T7 ([[05-Technical/Data and Save Systems|Data and Save Systems]]): a JSON file (decided 2026-12-11, T7 part 1); the units its values are written in are still open (T7 part 2). Each fact is stored once, so anything that can be worked out is left out. Units: metres, headings in degrees and grades in percent, unless T7 changes how values are written.

| Part | Field | Holds |
|---|---|---|
| File | Format version | A number, so later versions of the file can still be read |
| File | Name | The layout's name |
| Segment | Number | Its segment number |
| Segment | Start | The map position (x, y) of end A, in metres |
| Segment | Start heading | The direction the track leaves end A |
| Segment | Start height | The height of end A, in metres |
| Segment | Plan elements, in order | Kind; length on the map; for an arc, its radius and left or right; for an easement, the radius at each end (or "straight") and left or right |
| Segment | Profile elements, in order | Kind; length on the map; for a constant grade, the grade; for a vertical curve, the grade at each end |
| Segment | Bank elements, in order (optional) | Kind; length on the map; for a constant bank, its angle; for a ramp, the angle at each end. Left out, the segment is level across the rails |
| Node | Number | Its node number |
| Node | Kind | End of track, joint or switch |
| Node | Ends, in order | For each end, the segment number and end letter attached to it. For a switch the first is the points end, then leg 1, leg 2 and so on |
| Node (switch) | Starting setting | The number of the leg the switch starts lined to |
| Node (switch) | "On the switch" distance | In metres. If left out, the default from data is used |

- **Left out because they are worked out:** a segment's length along the rails (from its plan and profile together), the position of its end B and its curvature; a node's position (wherever its attached segment ends are); which node a segment end belongs to (the node's list of ends says so).
- **Not in this file because they change during play:** the switches' current settings, the train paths and the next free numbers. They belong to the save.
- **Checked when a file is loaded:** every segment end is attached to exactly one node; the ends meeting at a node are at the same place and height and line up in direction; each segment's plan, profile and bank (where given) add up to the same length on the map.
- **Not track data:** where buildings and trackside things stand (water column, firewood, platform, drop-off). They are placed in world coordinates like any other building, not by a position on the track (the user, 2026-12-11); a vehicle's world position comes from the track lookup, so whether it is in reach of one is a test in world space.
- **Not yet fields:** per-segment properties such as rail weight or gauge (added when they are decided; the game has one gauge).

### Train and track contract
**Decided 2026-12-12 (Train and track contract chat, with the user).** How the Train system and the Track system meet without either naming the other ("Major modules", the bullet "Train is not tied to a track system"). The contract is the list of questions a train asks of whatever it runs on, with no answers in it. What is left for other chats, and ideas not decided, are in [[06-Production/Working Record/Open Items/Train and track contract - Open Items|Train and track contract – Open Items]].

| Item | Decision |
|---|---|
| Declared | In `CrowCore`, beside the ground-height declaration and the pull contract (decided 2026-12-12, the user, from the chat's suggestion). `CrowCore` holds the questions only; nothing is joined there, and it is copied into another game unchanged |
| Answers | `CrowTrackCore` provides a track that answers the contract. It does not name Train |
| Asks | `CrowTrainCore` is handed "a track" and asks only through the contract. It does not name Track |
| Joins | The game module (`RailroadGame`) makes the track and hands it to the trains. In the solver's tests the test program does the joining |
| Position | A position on rails, as the contract carries it, has three parts a train can read: a **piece number** (a whole number, 32-bit, 0 meaning none), a **distance** from the piece's start in metres (double precision) and a **facing** (the way the vehicle's front points: toward the piece's start or toward its end). The contract does not say what a piece is. For `CrowTrackCore` a piece is a segment and its start is end A, so this is "Track data model", row "Position", unchanged. A train can compare, pack and save a position without asking the track (decided 2026-12-12, the user, from the chat's suggestion). Which point of a vehicle the position marks is the Train solver's |
| Questions | A train asks four things of a track: three about a position (decided 2026-12-12, the user, from the chat's suggestion) and one about a piece (row "How long is this piece?", added the same day with the train path). What the answers hold for our own track is already in "Track data model", rows "Lookup" and "Moving along"; the rows below are how the contract groups it |
| What is the track like here? | In: a position. Out: the grade, curvature, vertical curvature and bank there. Asked by the solver, for the forces |
| Where is here in the world? | In: a position. Out: the point in the world, the direction of the track including its slope, and the bank. Asked by clients to draw each car, and by the server when it needs a world position. Kept apart from the question above so the solver never works out world points it does not use, and clients never work out grade |
| Move from here by this distance | In: a position and a distance. Out: the new position, the pieces entered on the way, and what stopped it early, if anything (an end of track, or a switch set for the other leg), with how far it got. The caller applies the derailment rule ("Track data model", row "Moving along"). Asked for the leading end of a train; the vehicles behind follow the train's path (row "Train path") |
| As the vehicle faces | Every answer is given from the vehicle's point of view, using the facing in the position (decided 2026-12-12, the user, from the chat's suggestion). Grade is positive when the track climbs ahead of the vehicle's front. Left and right, for curvature and bank, are the vehicle's own: **right is positive and left is negative, for both** (decided 2026-12-12, the user). The direction in the world points the way its front points. In a move, a positive distance goes the way the vehicle faces and a negative one backs up. A train never needs to know a piece's start from its end. The track does the turning round: inside `CrowTrackCore` the figures stay as "Track data model" has them, travelling from end A to end B |
| A whole train in one call | Each of the two "here" questions takes a list of positions and fills in a list of answers, so a whole train is one call; one vehicle is a list of one. The move question takes one position, since it is asked once per train, for the leading end (decided 2026-12-12, the user, from the chat's suggestion) |
| A position the track does not have | Every answer carries a mark, found or not found. The track never guesses a nearby place and never stops the program; the caller decides, because only the caller knows which side it is on (decided 2026-12-12, the user: the mark's behaviour, with the bug-catching of a hard error kept for development builds). **On the server** not found is a mistake: the caller reports it loudly and halts in a development build; in a shipped build it stops that train and hands it to the game's reset rule. **On a client** it is ordinary timing (a train drawn about 100 ms in the past on a piece just removed, or an update naming a piece the client has not yet been told of): the caller keeps the car where it was last drawn until the next update |
| Train path | `CrowTrainCore` keeps each train's path: the ordered list of the pieces the train stands on, front to tail, each with the direction it is crossed (decided 2026-12-12, the user, from the chat's suggestion: the cleaner separation of concerns). What the path is and why it exists stands as decided on 2026-12-10 ("Track data model", row "Train path"); this row settles only who holds it. The list is piece numbers and directions, so the train holds, saves and packs it itself, and the track keeps no list of trains. The move question reports the pieces entered; the train adds them at its leading end and drops a piece when its trailing end leaves it. The train places the vehicles behind the leading end by counting back along its own list, with the same code on the server and on clients. **Saved** with the train, as part of the Train library's own state. **Clients** get it from the Train library's own packing, with the train's slower-changing state, so a train's position and its path travel together. **"Is a train on this switch?"** needs both sides, so the game module does it, the same way on the server and on clients: it reads the trains' paths and asks the track about the switch ("Major modules" already leaves "who may throw a switch" to the game module) |
| How long is this piece? | The contract's fourth question. In: a piece number. Out: the piece's length in metres along the rails, with the found or not-found mark. A train needs it to count back along its path: "15 m back from the end of piece 12" becomes an address only once piece 12's length is known. Asked when a piece joins a train's path (its leading end enters one, a client is sent a path, a save is loaded) and remembered while the piece stays in the path |
| On the wire | A train's lead position has one fixed form on the wire for every track system, packed by the Train library; the track is never asked to pack or unpack. That much follows from "Major modules" ("Network packing is part of the Train library") and the row "Position". **The form (decided 2026-12-12, the user, from the chat's suggestion):** the piece number in 32 bits, the distance in whole millimetres in 32 bits, and the facing in 1 bit: 8 bytes and 1 bit. A piece may therefore be up to 4,295 km long, so no track system is limited in practice (a 24-bit distance would stop at 16.7 km). Both ends run the same Train code and a join needs an exact version match ([[05-Technical/Networking\|Networking]], "Sessions and matchmaking"), so the layout can be tightened later without touching the contract or any track; the bandwidth measured at checkpoint 1a says whether it needs to be. The message table itself is Networking's |
| In Unreal | `CrowTrain` offers one hook for each world, "use this track". It takes the contract type from `CrowCore`, so `CrowTrain` and `CrowTrack` share no Unreal type and neither names the other. The game module calls it in every world, the server's and each client's, once `CrowTrack` has the layout loaded there, and tells `CrowTrain` "no track" before the world closes. One track for each world, for now. Until a track is handed over, `CrowTrain` holds any trains undrawn and unstepped. Nothing global is used: in the editor a server and several clients run as separate worlds inside one program, each with its own track (decided 2026-12-12, the user, from the chat's suggestion). **Checked against the UE 5.9 source the same day (read-only):** per-world subsystems are made and removed with each world, play-in-editor worlds included; the editor's play settings run server and clients in one process by default; the engine's global feature registry is one list for the whole program with no world in it |
| Test track | A small track that answers the contract without `CrowTrackCore`, so the train code can be tested alone (decided 2026-12-12, the user, from the chat's suggestion). **A line of pieces:** a row of pieces one after another. The test says how many and gives each a length, one grade, one curvature and one bank, constant along it. Any piece can be marked as joined the other way round. Each end of the line is an end of track or "a switch set for the other leg". Any other piece number is not found. Its world points are kept simple (a straight line with heights from the grades), since the solver never asks for them. It covers all four questions and every outcome; it has no real branching and no real curve shapes, which are tested by joining the solver to `CrowTrackCore` on the test layout, in the game's `CoreTests`. **Where:** `CrowTrain`'s `CoreTests` folder, as test code outside the shipped library, built by `CrowTrain`'s own `CMakeLists.txt` ("Major modules", "Folders"). It takes its figures from each test, so it holds no game data ("Major modules", habit 4): the plugin's tests give it made-up figures, and the game's tests against the vault's scripts give it the grade or curve each script assumes. It is also the worked example of answering the contract |
| Building it | The contract's header in `CrowCore` (the position, the four questions, the found mark and the list form, as the rows above have them) is written by the **Track and test oval** chat, which is already claimed and builds its engine-free code first. The **Train solver** chat builds against that header and writes the test track. The user left the choice of chat to this chat (2026-12-12). The rows above are the authority: a change to the contract is decided in the notes first, not made in code (Start Here – Technical, instruction 3) |

**What asking through the contract costs (test of 2026-12-12, `06-Production/Working Record/Scripts/contract_call_bench.cpp`).** Sixteen 100-car trains asking one question for every car, 60 times a second, on the cheapest track there can be, so the call itself shows at its largest. Measured in a Linux VM on the user's machine (Ryzen 9 9900X, g++ -O2; not the Microsoft compiler), per car: about 0.7 ns with the track's code compiled straight into the loop, 1.4 ns as an ordinary call between modules, 1.8 ns through the contract one car at a time, and 1.2 ns through the contract a train at a time. Every one of them is under 0.02% of one core. The contract costs about 0.4 ns a car over an ordinary call, and the list form (row "A whole train in one call") is the cheapest way across a module boundary. The estimate given when the outline was decided (about 0.1% of one core) was several times too high.

```mermaid
flowchart TD
  Game["RailroadGame (or a test program)<br/>joins: makes the track, hands it to the trains"]
  Train["CrowTrainCore<br/>asks through the contract"]
  Track["CrowTrackCore<br/>answers the contract"]
  Core["CrowCore<br/>declares the contract"]
  Game --> Train --> Core
  Game --> Track --> Core
```

## Major modules
**Which systems are modules, and their layers (decided 2026-12-12, the user, from the chat's suggestion).** The layers are in "Architecture overview". Six engine-free libraries, four of them with an Unreal plugin part, and two plugins with no library under them: the clock and online sessions. The table uses plain labels; the names are in "Names" below. The folders are in "Folders" below, and what each module is built for in "What each module is built for".

| System | Engine-free library holds | Unreal plugin part holds | Left to the game module |
|---|---|---|---|
| Track | The graph, shapes, lookup, moving along, train paths, the checks on load ("Track data model") | Spline-mesh drawing, switch-setting sync, the landscape behind the ground-height function | Which layout loads; who may throw a switch |
| Train | The solver (forces, couplers, brakes, grip and slip, derailment checks) and the packing of train updates | The train actor, the Iris serializer, client placement and drawing delay, the hand-off to Chaos | Which trains exist, buying, the reset rule |
| Steam power | Fire, boiler, water and the tender pools; turning pressure and the controls into pull | The gauge values sent to clients; stepping each boiler from the clock | Fuel prices, refill points; which boiler drives which vehicle |
| Riding (players on vehicles) | Walking in a vehicle's space, stepping on and off, where a returning player lands | The calls from character movement; syncing "vehicle plus place" | The spawn platform |
| Content packs (the data loader) | The JSON reader, packs and manifests, versions and upgrade steps, item IDs, unit conversion on load | None for now | The adapter that copies names and models |
| Shared basics | Vectors, units, the ground-height declaration, bit-packing helpers, the pull contract (below) | None | None |
| Clock | None | The server-side world subsystem that owns the fixed physics clock ("Train physics", rows Clock, Step and Catching up) and steps whatever registers with it, in a set order | Nothing |
| Online sessions | None: everything in it calls Unreal's online layer | The server list, invites, joining a friend's game, the direct-connect fallback and the exact-match check on joining ([[05-Technical/Networking\|Networking]], "Sessions and matchmaking") | The build version and pack list it compares; it does not know what a pack is |

- **Steam power is separate from Train, and engine pull sits on the steam side.** The solver takes the pull at the wheels as an input and does not know what produces it; each step, steam hands pull to the solver and the solver hands wheel speed back. This is the hook for other power types.
- **Train is not tied to a track system (decided 2026-12-12, the user's).** The Train library and its plugin part do not name the Track library or plugin, so each can be used without the other: by us in a later game, or by another developer. How the two meet (what a train asks of "a track", where that is declared and who joins them) is still to settle with the dependencies.
- **Network packing is part of the Train library, not a module of its own.** The solver's files do not include it.
- **Shared basics takes something only when two or more libraries need it.**
- **Riding is engine-free:** the "plain functions of our own" ("Train physics", row "Player movement code") use no Unreal types; walk surfaces are simple shapes in the vehicle's own space.

**Names (decided 2026-12-12, the user, from the chat's suggestions; `CrowSteamPower` and `CrowData` are the user's choices).** Every module and plugin starts with the family prefix `Crow`, so names cannot clash with the engine's or another plugin's (Unreal's build tool needs every module name to be unique) and the set reads as one family. A plugin and its Unreal module share one name; its engine-free module is that name plus `Core`. **Every module ending in `Core` uses no Unreal** (its source files include nothing from Unreal; the one line in its build file that names Unreal's Core is in "Build settings" below), the same habit as the engine's own `GeometryCore` and `PhysicsCore`.

| Label in these notes | Engine-free module | Unreal module and plugin |
|---|---|---|
| Shared basics | `CrowCore` | None |
| Content packs (the data loader) | `CrowDataCore` | None for now (`CrowData` if it gets one) |
| Track | `CrowTrackCore` | `CrowTrack` |
| Train | `CrowTrainCore` | `CrowTrain` |
| Steam power | `CrowSteamPowerCore` | `CrowSteamPower` |
| Riding (players on vehicles) | `CrowAboardCore` | `CrowAboard` |
| Clock | None | `CrowStepClock` |
| Online sessions | None | `CrowSessions` |
| The game | None | `RailroadGame` (kept) |

**Folders (decided 2026-12-12, the user, from the chat's suggestion).** Still one repository at `N:\RailroadGame` ([[05-Technical/Tools and Pipeline|Tools and Pipeline]], "Version control").

```
N:\RailroadGame\
├─ Design\                              the vault
└─ Game\RailroadGame\                   the Unreal project
   ├─ Source\RailroadGame\              the game module
   ├─ Packs\base\                       the base content pack (game data)
   ├─ Intermediate\CoreTests\           the test build's output (ignored by git)
   ├─ CoreTests\                        tests that use this game's figures
   │  ├─ CMakeLists.txt                 the top of the test build
   │  ├─ CMakePresets.json              its named settings (Windows, Linux)
   │  └─ Reference\                  the vault scripts' results, one JSON file per script
   └─ Plugins\Crow\                     everything reusable
      ├─ CrowCore\
      │  ├─ CMakeLists.txt              this library and its tests, for the test build
      │  ├─ Source\CrowCore\
      │  └─ CoreTests\
      │     └─ ThirdParty\Catch2\       Catch2's two combined files and its licence file
      ├─ CrowData\
      │  ├─ CMakeLists.txt
      │  ├─ Source\CrowDataCore\
      │  ├─ Source\ThirdParty\nlohmann\   json.hpp and its licence file
      │  └─ CoreTests\
      ├─ CrowTrack\
      │  ├─ CMakeLists.txt
      │  ├─ Source\CrowTrackCore\       engine-free half
      │  ├─ Source\CrowTrack\           Unreal half
      │  └─ CoreTests\
      ├─ CrowTrain\                     same file and three folders
      ├─ CrowSteamPower\                same file and three folders
      ├─ CrowAboard\                    same file and three folders
      ├─ CrowStepClock\Source\CrowStepClock\
      └─ CrowSessions\Source\CrowSessions\
```

| Rule | Detail |
|---|---|
| One plugin folder per system | Both halves of a system sit in the same plugin folder, so reusing a system means copying one folder, plus `CrowCore` |
| Everything reusable under `Plugins\Crow\` | Unreal finds plugins in subfolders of `Plugins`. The folder can move to a repository of its own when a second game needs it; not decided now |
| One copy of each file | The engine-free files live only in the plugin folders; the test program's build points at the same folders |
| Tests travel with the library | Each plugin's `CoreTests` folder holds its engine-free tests; Unreal's build tool ignores it |
| The test build's files (decided 2026-12-12, the user, from the chat's suggestion) | One `CMakeLists.txt` at the root of each Crow plugin that has an engine-free module, describing that library and its tests, so copying the folder takes its build file along; Unreal ignores it. `CrowStepClock` and `CrowSessions` have none. The top `CMakeLists.txt` and `CMakePresets.json` sit in `Game\RailroadGame\CoreTests\`: the build script runs that one and Rider opens that folder; it pulls in each Crow plugin, then adds the game's own tests. No CMake file sits beside the `.uproject`. Output goes to `Game\RailroadGame\Intermediate\CoreTests\`. The tool and framework: [[05-Technical/Tools and Pipeline\|Tools and Pipeline]], "Build and CI" |
| Test-only third-party code in `CoreTests\ThirdParty` (decided 2026-12-12, the user) | Catch2 sits in `Plugins\Crow\CrowCore\CoreTests\ThirdParty\Catch2\` with its licence file: every reuse takes `CrowCore` along, and it stays out of `Source`, so it is never part of what Unreal builds or of a plugin's shipped source |
| Headers under the module's own name | Code writes `#include "CrowTrackCore/Lookup.h"`, the same line in both builds, so two modules can each have a `Types.h` |
| A `Data` subfolder in each Core module | The load and save files go there, and only they may include `CrowDataCore`. The solver, the track maths and the boiler formulas never see JSON |
| Third-party code beside its one user | nlohmann/json sits inside `CrowData`, with its licence file next to it |
| Game data stays with the game | The base pack lives in `Packs\base\`, outside every Crow plugin. No game-specific data sits in a reusable module; a library's tests carry their own small sample files |

**Build settings for a module ending in `Core` (decided 2026-12-12, the user, from the chat's suggestions).** What each engine-free module's `.Build.cs` and its plugin's descriptor say, and what the test build matches. Read in the UE 5.9 source (`UnrealBuildTool`, and the engine's own BuildSettings and AutoRTFM modules), not yet built: the first build is the test of it.

| Setting | Decision |
|---|---|
| Engine modules | None listed, with one exception: **in editor builds, the build file lists Unreal's Core, for the memory allocator and nothing else.** Unreal replaces the memory allocator in every module that uses its Core, and a module without Core keeps the standard one. In the editor each module is a separate DLL, so memory taken by one half of a system and released by the other would crash. With Core listed, the build tool itself adds the allocator to the module (its generated per-module file), so text and lists pass freely between the halves and the editor behaves like the game and server builds, which are one program with one allocator. "Editor builds" means the build tool's modular link type. No Unreal line enters the source files, and the test build, which cannot see Unreal, proves it. Not taken: a rule that whichever side makes a thing that holds memory also grows and destroys it; it is easy to break by accident (a function returning an error message as text would crash the editor) |
| Exports | **Our own marking.** A small header in each `Core` module marks what other modules may call, worked out from two facts the build supplies: whether the build is one program (the build tool's `IS_MONOLITHIC`) and a private definition the build file adds while the module itself is being built. In the test build it is empty. No Unreal header and no Unreal name appears in engine-free code. Not taken: Epic's way in BuildSettings and AutoRTFM, which take Core's headers (nothing linked) for Unreal's export words |
| Start-up function | `bRequiresImplementModule = false`, as BuildSettings sets: otherwise the Windows link demands a start-up function only Unreal code can supply |
| Plugin descriptor | The `Core` module is not listed in the `.uplugin`; the Unreal half names it as a dependency in its own build file, and the build brings it along. Nothing loads it by name |
| `CrowCore` and `CrowData` | Each has a `.uplugin` file with an empty module list, since the build tool finds a module's build file only inside a plugin |
| Plugins naming each other | A plugin whose module uses another Crow plugin's module lists that plugin in its descriptor (`CrowTrack` lists `CrowCore`, for example); otherwise the build warns |
| Precompiled headers | Off (`PCHUsage = NoPCHs`): the shared ones are all Unreal's |
| Joining source files | Off (`bUseUnity = false`), so Unreal's build compiles each file alone, as the test build does, and neither hides a missing include from the other |
| Floating-point maths | Exact (`FPSemantics = Precise`). Without it, Windows game and server builds compile with fast, inexact maths (`/fp:fast`) while editor, Linux and test builds are exact |
| Exceptions | Off, Unreal's default, except on in `CrowDataCore` (`bEnableExceptions = true`) for nlohmann/json. **No exception leaves `CrowDataCore`:** its functions catch them and return an error message, since its callers are compiled without exceptions and a bad file must produce a message, not a crash |
| C++ version, run-time type information | C++20 and none, both Unreal 5.9's defaults |
| The test build | Compiles the library code with the same four: C++20, exact maths, exceptions off except in `CrowDataCore`, no run-time type information ([[05-Technical/Tools and Pipeline\|Tools and Pipeline]], "Build and CI") |

**What each module is built for (decided 2026-12-12, the user, from the chat's suggestion).** Whether, when and at what price anything is sold is a business choice (Business and launch); this only sets what the code must allow.

| Module | Built for | Why |
|---|---|---|
| `CrowTrack`, `CrowTrain`, `CrowSteamPower`, `CrowAboard` | Possible sale, and our own reuse | The distinctive systems |
| `CrowCore`, `CrowData`, `CrowStepClock` | Our own reuse; they ship inside any bundle that needs them | Support code, not products |
| `CrowSessions` | Our own reuse only | Thin glue over Valve's and Epic's code |
| `RailroadGame`, `Packs\base\` | This game only | |

**Habits for every Crow module, from the first file (decided 2026-12-12, the user: "make sure we don't infringe on any licensing or copyright").**

1. **A copyright line at the top of every source file,** in the user's own name, **Aaron Foster** (the user, 2026-12-12), until a studio name is established. **The line's form (decided 2026-12-12, the user, from the chat's suggestion):** `// Copyright 2026 Aaron Foster. All Rights Reserved.`, exactly, as the first line of every Crow source file: `.h`, `.cpp` and `.Build.cs`. The year is the year the file is first written and is not updated in later years. A file that uses `#` for comments (`CMakeLists.txt`) carries the same words after `#`. A file that cannot hold comments (`.uplugin`, `CMakePresets.json`, data files) carries no line. Third-party files keep their own notices, untouched. Fab sellers report that Fab asks for the publisher name and the year, and that one plain line passes where a longer block was turned back (read 2026-12-12); Fab's full requirements page could not be opened to confirm the wording, so that check is Legal's.
2. **No copied or adapted engine source.** Calling the engine is fine; pasting from it is not.
3. **Third-party code only with a permissive licence** (MIT, BSD, Boost, zlib, Apache 2.0), kept in the plugin's `Source\ThirdParty` folder with its full licence file, pinned to a version, and listed under "Third-party dependencies" before first use. Third-party code used only by tests sits in a `CoreTests\ThirdParty` folder instead, under the same rules (decided 2026-12-12, the user: "fine since it's test only"); Catch2 is the one case ("Folders").
4. **No game data, even in tests.** Tests in a plugin's `CoreTests` use made-up sample figures. The tests that compare against the vault's scripts use this game's figures (*Eureka*'s, for example), so they live with the game, in `Game\RailroadGame\CoreTests\`.
5. **The game ships a third-party notices file,** carrying nlohmann/json's notice.

**What the habits rest on (read 2026-12-12; for Legal to confirm, the chat is not a lawyer).** Fab takes one plugin per listing and builds each plugin alone, and plugin sellers report that one Fab plugin may not depend on another; so a product for sale would be a bundle, one plugin holding several of our modules, assembled by a script from the same source (deferred until a product is chosen; the folders do not change). Fab asks sellers to declare third-party software and to keep it in a `ThirdParty` folder under `Source`, and has turned submissions back over copyright headers. Epic's licence (revised 2026-12-10) says code of our own is not Modified Code merely because it calls or links to the engine, while code adapted from Epic's is; the engine-free modules hold no Epic code at all. Deferred with the bundle script: store listings, prices, and the licence our own code is offered under.

**How the modules depend on each other (decided 2026-12-12, the user, from the chat's suggestions; not yet complete).**

- **No circles.** If two modules ever need each other, the shared part moves down into the lower one or into Shared basics.
- **Third-party code enters through one library only.** nlohmann/json is included by Content packs and nowhere else.
- **A plugin part uses its own library,** plus only the other plugins these rules allow (none so far).
- **Riding does not depend on Train, and Train does not depend on Riding,** in either layer. Riding needs only a moving thing with its own space, so it serves other vehicles (a boat, for example: the user); the game module marks the cars and the engine as rideable. Its modules are named `CrowAboard` ("Names").
- **Train and Track meet through a contract that names neither** (the bullet "Train is not tied to a track system" above). What the contract holds, where it is declared and who joins the two has its own chat (the user): [[06-Production/Working Record/Topics/Train and track contract|Train and track contract]] in Start Here – Technical.
- **Online sessions is a plugin of its own (decided 2026-12-12, the user's: easy reuse in other games)** and uses none of our other modules. The game module hands it the build version and pack list to compare. This replaces "sessions through Steam" staying in the game module, decided earlier the same day.
- **Steam power does not depend on Train, and Train does not depend on Steam power,** in either layer (decided 2026-12-12, the user's: a steampunk game would want the steam model without trains; the mechanism from the chat's suggestion). Three things make it so. **The clock is a small plugin of its own:** it steps whatever registers with it in a set order; Train and Steam power both use it and neither uses the other. **The pull exchange has a small contract in Shared basics:** pull in, wheel speed back, each step. **The game module joins them:** it says which boiler drives which vehicle.
- **Drawn:** the patterns behind these rules (the contract with a plug board, the observer, the clock as a scheduler, and the mediator that is not used) and one physics step from start to finish are in "How the modules talk to each other", after this section.

**Staying in the game module (decided 2026-12-12, the user):**

| System | Why |
|---|---|
| Debug tools | The commands are about this game. Each library exposes its readout values as plain data, so any game could show them |
| The save file | Each library reads and writes its own state with the content library's reader and version rule; the game module assembles the file |
| Control locks | Tied to the cab and lever design, which is not settled. Can become a plugin later |
| Pay, loading, UI | Specific to this game, or not yet built |

## How the modules talk to each other
**Added 2026-12-12 (Technical design chat, at the user's request).** Five drawings of the patterns the modules use to work together without depending on each other ("Major modules", "How the modules depend on each other"). They add no decisions: each shows something decided elsewhere in this note, and where a detail is only an example it says so.

| Pattern | In one line | Where it is used |
|---|---|---|
| Contract with a plug board | A module lists the questions it needs answered; someone else supplies the thing that answers them | Train and Track; Steam power and Train (the pull contract); ground height; Riding's "moving thing" |
| Observer | A module announces that something happened, to whoever signed up | Events such as "derailed" (an example, below) |
| Scheduler | One caller runs the registered modules, in a set order | The clock |
| Mediator | A hub in the middle carries every message | Not used |

### Asking: a contract, joined by a plug board
A contract is a short list of questions with no answers in it. The Train library asks them, the Track library answers them, and neither knows the other's name. The game module is the plug board: it makes the track and hands it to the trains once, then steps out of the way. A question needs its answer before the asker can go on, which is what sets a contract apart from an observer. Programmers call this dependency inversion, with injection.

Decided in "Train and track contract", which also draws who depends on whom; this drawing shows who talks to whom while the game runs. Steam power and Train meet the same way through the pull contract.

```mermaid
flowchart TD
  Game["Game module, the plug board<br/>makes the track, hands it to the trains once"]
  Train["Train library<br/>asks the questions"]
  Track["Track library<br/>answers them"]
  Contract["Rail contract, declared in CrowCore<br/>the list of questions"]
  Game -. "hands it the track" .-> Train
  Game -. "makes" .-> Track
  Train -- "asks through" --> Contract
  Track -- "answers" --> Contract
```

### Telling: an observer
An observer announces "this happened" to whoever signed up with it. It does not wait for an answer, and it does not know or care who is listening: any number may listen, including none. "Listener" is the usual name for a party that signed up.

**An example, not a decision.** The on-screen message and the logged readouts on a derailment are decided ([[05-Technical/Tools and Pipeline|Tools and Pipeline]], "Debug and cheat tools"). That they are delivered by an observer, and that sound is one of the listeners, is not yet a recorded decision.

```mermaid
flowchart TD
  Train["Train plugin<br/>announces: derailed"]
  Sound["Sound<br/>plays the crash"]
  Message["Message on screen<br/>names the vehicle"]
  Log["Session log<br/>writes a line"]
  Train --> Sound
  Train --> Message
  Train --> Log
```

### Taking turns: the clock as a scheduler
Modules register with the clock, and at each fixed step the clock calls them one after another. It resembles an observer, since modules sign up, but it makes a promise an observer does not: the order. The order matters because a boiler must produce its pull before the solver uses it. The clock knows nothing about what it calls, which is why Steam power and Train can both use it without using each other.

Decided: "Train physics", rows Clock and Step; "Major modules", the Clock row ("in a set order"). **An example, not a decision:** which order. Steam power before Train is the order the reasoning above gives; it is not yet recorded as decided.

```mermaid
flowchart TD
  Clock["Clock (CrowStepClock)<br/>60 steps a second, calls each in order"]
  Steam["1. Steam power<br/>fire, pressure, pull"]
  Train["2. Train<br/>forces and motion"]
  Other["3. Anything else<br/>that registers later"]
  Clock --> Steam
  Clock --> Train
  Clock --> Other
```

### One physics step, start to finish
All three patterns in one 60th of a second. The clock takes the turns (scheduler); the solver gets its pull and its track through contracts, so the arrows between Train, Steam power and Track pass through a contract and neither end knows the other's name; and a failed check is announced (observer). Step 5 holds the 40 substeps of the couplers and the cars' motion ("Train physics", row "Substeps").

Decided: the pull exchange, pull in and wheel speed back each step ("Major modules"); the question "What is the track like here?" and its answers ("Train and track contract"). Examples, as in the two drawings above: the clock's order, and the observer in step 6. The exact shape of the pull contract is still open ([[06-Production/Working Record/Open Items/Technical design - Open Items|Technical design – Open Items]]).

```mermaid
sequenceDiagram
  participant Clock
  participant Steam as Steam power
  participant Train as Train, the solver
  participant Track
  participant Listeners as Sound, message, log
  Clock->>Steam: 1. Step (scheduler)
  Note over Steam: 2. Each boiler works out its fire and pressure
  Clock->>Train: 3. Step (scheduler)
  Train->>Steam: 4. What pull? (pull contract)
  Steam-->>Train: Pull at the wheels
  Train->>Track: 4. What is the track like here? (rail contract)
  Track-->>Train: Grade, curvature, vertical curvature, bank
  Note over Train: 5. Works out the forces and moves the cars
  Train->>Steam: 5. Wheel speed back (pull contract)
  Train->>Listeners: 6. Only if a check fails, announces derailed (observer)
```

### For contrast: a mediator (not used)
In a mediator, each module knows only a hub in the middle, and the hub carries every message between them. It is not used here. A hub would sit in the path of every message, 60 times a second, would need to know both sides' details, and would grow with every module added. With contracts the two sides talk directly and nothing in the middle grows. The game module is not a mediator: it introduces the modules once and carries no messages afterwards. Nor is the clock: it only says whose turn it is.

```mermaid
flowchart LR
  Boiler["Boiler<br/>knows only the hub"]
  Hub["Mediator<br/>carries all messages"]
  Solver["Solver<br/>knows only the hub"]
  Boiler <--> Hub
  Hub <--> Solver
```

## Damage visuals
**Damage shown by runtime mesh deformation (direction, user 2026-12-06):** damaged engines and cars are deformed and broken at run time by the engine's tools instead of hand-modeled damage states, to take full advantage of the disaster events. What Unreal offers (checked 2026-12-06): **Chaos Destruction** breaks Geometry Collections (pre-fractured static or skeletal meshes) with per-cluster **damage thresholds**, hands break and collision events to Niagara for debris, steam and sparks, and can cache and replay a destruction; it breaks, it does not dent. **Permanent dents** have no built-in tool: options are a marketplace runtime-deformation component (e.g. one on Fab with replication) or our own vertex deformation (Geometry Scripting dynamic meshes or a mesh deformer). Chaos Flesh is soft-body and springs back, so it does not fit metal. **Ties to the physics:** the impact force, place and direction from the slack and collision model drive the dent depth; the fracture thresholds come from each part's real strength (Wear and Damage handoff, "Material strengths"), lowered as the part wears. **Multiplayer:** the host decides the damage event and sends its parameters; every machine applies the same deformation (no mesh data over the network). Engine version: UE 5.9 ("Engine and tooling", decided 2026-12-10).

**Notes for the art and tech work (2026-12-06, user's ideas with Claude's suggestions):**

| Topic | Plan |
|---|---|
| **Dents (planned approach, user's idea)** | Runtime vertex offsets, not authored morph targets. Per hit: the impact point, direction and force come from the physics; a **falloff** ("heat map") spreads it around the point, its radius growing with force; a painted **material resistance** map (boiler shell, frame, cab sheet, car siding) sets how much each area gives; only force **past yield** leaves a permanent dent: depth ≈ (force − yield) ÷ stiffness × falloff, along the impact direction, capped. Hits accumulate over a career. Build options, cheapest first: material offset in the shader (visual only), a GPU mesh deformer, or CPU dynamic-mesh edits (also collision; fine because hits are rare). Work to plan for: normals, levels of detail, Nanite limits by engine version, saving the impact list (point, direction, force) and replaying it on load and in multiplayer. Rough effort: days to two weeks for a one-engine prototype; several weeks for every engine and car with save, multiplayer and levels of detail. |
| **Partial breaks (Chaos Destruction)** | Clusters stay joined until a hit overstresses their joints, so one corner can break off while the rest holds; several fracture levels and per-cluster damage thresholds (set from the part strengths); kinematic parts keep the frame attached. Breaks follow lines cut in advance by the artist; broken pieces are rigid; pre-fracture only parts that can fail dramatically (cab, tender, car bodies, boiler jacket, wheels). |
| **Neglect shown step by step** | Driven by the part's Durability Units, not physics: rust and grime grow (material setting); at set thresholds Chaos pre-breaks minor clusters (a loose cab panel, a missing step, a bent pilot); a cracked wheel or worn axle gets a procedural **wobble** (the wheel's axis tilts, growing with wear), a crack texture and a rhythmic clunk, so trouble is seen and heard before it fails. At failure the real event takes over. |
| **Parts coming loose** | Wheels, axles and similar parts are separate components locked in place; when one fails it is unlocked and ordinary physics takes it (rolls, bounces). Chaos is for metal breaking into pieces; detaching is for whole parts. |
| **Boiler bursts** | The "spaghetti" is the **boiler tubes (flues)** of the fire-tube boiler spilling out of the torn shell; tube counts and sizes per engine are in Engine Data, so the tangle can match each engine. Tubes as **bendable curves** (spline meshes with a simple rope-like simulation) that whip, sag and tangle. Shell plates tear along their riveted seams (Chaos) and get a **one-time curl** from the dent system at the instant of the break (the banana peel), then fly as rigid pieces. Fallback: a few pre-made burst pieces per boiler size swapped in. Pieces only need one deformation pass at the break, which keeps several wrecks affordable. |

## Data model
Where do game rules live: code, data assets, spreadsheets? See [[05-Technical/Data and Save Systems|Data and Save Systems]].

## Networking
[[05-Technical/Networking|Networking]]

## Performance
[[05-Technical/Performance Budget|Performance Budget]]

## Tools and pipeline
[[05-Technical/Tools and Pipeline|Tools and Pipeline]]

## Third-party dependencies
A library is listed here before its first use. In the Crow modules only permissive licences are taken (MIT, BSD, Boost, zlib, Apache 2.0), each pinned to a version and kept with its full licence file ("Major modules", habits; decided 2026-12-12).

| Library | Purpose | License | Risk |
|---|---|---|---|
| nlohmann/json | Reading the JSON data files in the engine-free core: one reader shared by the game and the core's test program (decided 2026-12-12, the user; T7; [[05-Technical/Data and Save Systems\|Data and Save Systems]], "Static game data") | MIT; it bundles a few other pieces under MIT and CC0, so the full licence file of the pinned version is kept, and its notice goes in the game's third-party notices file. It sits in `Plugins\Crow\CrowData\Source\ThirdParty\nlohmann\` with its licence file, and only `CrowDataCore` includes it ("Major modules") | Low: widely used, a single header file |
| Catch2, version 3 | The test framework of the engine-free test program: the tests of the modules ending in `Core` are written with it. Used only by the tests; never compiled into the game or shipped with it (decided 2026-12-12, the user; [[05-Technical/Tools and Pipeline\|Tools and Pipeline]], "Build and CI") | Boost Software License 1.0. Our own pinned copy of its two combined files (`catch_amalgamated.hpp` and `catch_amalgamated.cpp`) with its full licence file, not the engine's copy. The version is the newest release on the day it is added, and is written here then. It does not ship, so it is not in the game's third-party notices file. It sits in `Plugins\Crow\CrowCore\CoreTests\ThirdParty\Catch2\` ("Major modules", "Folders") | Low: widely used; test-only |

## Technical risks
Link specific risks in [[06-Production/Risk Register|Risk Register]].

## Build and release
Branch strategy, versioning, packaging, store submission. See [[06-Production/Release Checklist|Release Checklist]].

## Coding standards and conventions

Related: [[02-Design/Game Design Document (GDD)|Game Design Document (GDD)]]
