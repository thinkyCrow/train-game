---
type: technical
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/technical, gdd/pipeline]
created: 2026-11-26
---

# Tools and Pipeline

> **Partly filled.** "Version control" was written on 2026-12-10 (Technical design chat). The other headings and prompts are still the vault's stock template (marked 2026-12-09; Audit, T-05).

## Asset pipeline
| Asset type | Authoring tool | Export format | Import step | Validation |
|---|---|---|---|---|
| 3D models | | | | |
| Textures | | | | |
| Audio | | | | |
| Data | | | | |

## Naming and folder conventions
**Code (decided 2026-12-12):** module names, the `Crow` prefix and the folder layout of the game module, the `Crow` plugins, their tests and the base content pack are in [[05-Technical/Technical Design Document|Technical Design Document]], "Major modules" ("Names" and "Folders"). Assets: to come.

## Version control
**Decided 2026-12-10 (Technical design chat, T3), from the chat's suggestions; the user will look at it again later.**

| Item | Decision |
|---|---|
| Repository | One git repository at `N:\RailroadGame`, holding the vault (`Design`) and the Unreal project (`Game`). Remote: GitHub, `thinkyCrow/train-game`, which is also the off-machine backup |
| Large files | Git LFS for Unreal binary assets (`.uasset`, `.umap`, `.ubulk`, `.uptnl`, `.upk`) and for source art, audio and video (`.fbx`, `.obj`, `.blend`, `.psd`, `.png`, `.tga`, `.exr`, `.hdr`, `.wav`, `.mp3`, `.mp4`). `.uasset` and `.umap` are marked `lockable` |
| Line endings | LF everywhere (`* text=auto eol=lf`, which keeps the Obsidian notes on LF); CRLF for `.bat` and `.cmd`. Intentional (user) |
| `.gitattributes` | Plain UTF-8, each rule once |
| Ignored | IDE and generated project files (`.vs`, `.idea`, `.sln`, `.slnx` and the like), `Binaries`, `Intermediate`, `Saved`, `DerivedDataCache`, build output, the Obsidian and Copilot caches and the vault's root `Sources` folder. Compiler `.obj` files are ignored only under `Binaries` and `Intermediate`, so `.obj` meshes still go to LFS. **The snapshot zips in `06-Production/Version History` are ignored**: git holds the history, and the zips are for rolling back in the middle of a session (Working Rules) |
| Source art | Backed up through LFS (`SourceArt` images are not ignored) |
| Branches | `main`, plus one branch for each prototype checkpoint (1a, 1b, …), tagged when the checkpoint passes or fails |
| Commits | Only when the user asks ([[06-Production/Working Record/Start Here - Technical\|Start Here – Technical]]) |

The repository's `.gitattributes` and `.gitignore` did not yet match this on 2026-12-10; the user is bringing them in line (Technical design – Open Items).

## Build and CI
**Build script (decided 2026-12-12, the user; T4).**

| Item | Decision |
|---|---|
| The script | One PowerShell script that calls Unreal's own build tool and makes four builds: the **Windows client**, a **Windows dedicated server**, a **Linux dedicated server** and a **Linux client**. Linux is built from Windows with Epic's cross-compile toolchain; no Linux machine is needed |
| The two-client test | Runs on the **Linux server, in WSL2** on the user's Windows PC, so the platform most hosts rent is tested from the start. The Windows server is kept for quick local runs |
| Mac | **A Mac build at the end of Prototype 1** (the user), as a check that it builds and runs; Mac costs otherwise stay deferred (Roadmap record). It needs the Mac with Xcode |

**The engine-free test program (being decided from 2026-12-12, Technical design chat).** The program that runs the tests of the modules ending in `Core` without Unreal ([[05-Technical/Technical Design Document|Technical Design Document]], "Architecture overview" and "Major modules"). All six parts were decided on 2026-12-12 (the user).

| Item | Decision |
|---|---|
| Build tool | **CMake, with Ninja running the compiler, on Windows and in WSL2** (decided 2026-12-12, the user, from the chat's suggestion). CMake cannot see Unreal, so an Unreal include in a `Core` module fails the test build: the test build is what enforces "no Unreal" there. The same build runs on Windows and on Linux, so the Linux server's numbers are checked too. Not Unreal's build tool: Epic's own Catch2 test runner (Low Level Tests) links the engine's Core module (read in the 5.9 source, 2026-12-12), and a test program built inside the engine's tree does not prove the code is engine-free |
| Test framework | **Catch2, version 3** (decided 2026-12-12, the user, from the chat's suggestion), under the Boost Software License 1.0. **Our own pinned copy, not the engine's:** Catch2's two combined files (`catch_amalgamated.hpp` and `catch_amalgamated.cpp`) with its licence file, committed to the repository; the version is the newest release on the day it is added. The engine's copy (`Engine/Source/ThirdParty/Catch2`, v3.11.0) is not used: the test build never reaches into the engine folder, and the Crow modules can be tested in a repository that has no engine. CMake builds the test program; Catch2 is the code inside it that the tests are written with, and that runs them and reports each pass or fail. Listed in [[05-Technical/Technical Design Document\|Technical Design Document]], "Third-party dependencies" |
| Where its files sit | Decided 2026-12-12 (the user): a `CMakeLists.txt` in each Crow plugin folder, the top one with `CMakePresets.json` in `Game\RailroadGame\CoreTests\`, Catch2 in `CrowCore\CoreTests\ThirdParty\Catch2\`, output in `Intermediate\CoreTests\`. The tree and the rules: [[05-Technical/Technical Design Document\|Technical Design Document]], "Major modules", "Folders" |
| Reference results | **Reference files, written by the vault's scripts (decided 2026-12-12, the user, from the chat's suggestion).** This checks that the engine-free code works the formulas out as the design's scripts do, at build time; it does not check the running game or the design values themselves, which reach the data files through the export script. **What is kept:** one JSON file per reference script in `Game\RailroadGame\CoreTests\Reference\`, committed to git, holding the cases (the inputs) and the script's result for each. **Who writes it:** the script itself, run with a "write reference" option when it is written or changed, not at every build, so the tests need no Python. **Units:** metric, with the unit in every field name, at full precision, as the data files are ([[05-Technical/Data and Save Systems\|Data and Save Systems]], "Static game data"); the script converts as it writes, with the same conversion the export script uses. **How a test uses it:** it reads the file, runs the core on the same cases and compares each result within a tolerance written in the test; whoever writes the test sets the tolerance, since a script and the core need not step identically. **Staying fresh:** each file records a fingerprint (a hash) of the script that made it; the test build compares it with the script in the vault and fails if the script has changed since, and skips the check with a warning if the vault folder is not there. Which scripts are references is for the chats that build each part |
| Running the tests | **The build script (T4, above) runs the tests first (decided 2026-12-12, the user, from the chat's suggestion).** If any test fails the script stops and makes no Unreal build. **Twice:** on Windows with the Microsoft compiler, then in WSL2 with clang; both must pass, so the Linux server's numbers are checked and two compilers read the code. **How:** CMake's three standard commands with the named settings in `CMakePresets.json` (configure, build, run the tests); the WSL2 run is the same three sent through `wsl`, so the script, Rider and a person at a terminal run the tests the same way. **Switches:** `-TestsOnly` runs the tests and stops; `-SkipTests` goes straight to the Unreal builds. **Compiler in WSL2: clang 20** (the user), from the LLVM project's own package source, the same major version as the engine's Linux toolchain (clang 20.1.8), not Ubuntu 22.04's stock clang 14, which lacks parts of C++20; the package exists for Ubuntu 22.04 (checked 2026-12-12: apt.llvm.org lists `llvm-toolchain-jammy-20` with clang 20.1.8, the engine toolchain's own version; installed by the LLVM project's `llvm.sh` script as `clang-20`). `N:` is a physical drive (the user), so WSL2 mounts it by itself. **Mac:** the same test build runs on the Mac when the Mac build is made at the end of Prototype 1 |
| Unreal build settings for a `Core` module | Decided 2026-12-12 (the user): [[05-Technical/Technical Design Document\|Technical Design Document]], "Major modules", "Build settings". The test build compiles the library code with the same C++ version, exact floating-point maths, exceptions and run-time type information settings |

Automated builds (CI) and packaging beyond this: to come.

## In-house tools
| Tool | Purpose | Status |
|---|---|---|
| | | |

## Debug and cheat tools
**Prototype 1's debug tools (decided 2026-12-12, the user; T10).**

| Kind | Tools |
|---|---|
| Already decided elsewhere | Set the train's length, 0 to 5 Flat 5s (D6). A Reset button for either player (D9). On a derailment, a message naming the vehicle, check, speed and margin, and the last 5 s of readouts logged (D9; [[02-Design/Systems/Derailments and rerailing\|Derailments and rerailing]], "Prototype 1") |
| Commands | Teleport a player (to the cab, the platform, the drop-off, the siding). Time scale: slow, fast and pause (changes how many physics steps run, never their size: Technical Design Document, "Train physics"). Set the fire, water, fuel and pressure, to skip the warm-up. Simulated lag and packet loss, through Unreal's built-in network emulation |
| On-screen readouts | Speed; the forces on the train (pull, grade, brakes, resistance); each coupler's gap and force; wheel-climb ratio per truck and the tipping margin; pressure, water, fire temperature, fuel on the grate and pace; network: update rate, data per second, age of the last update |
| Session log | A file per session: load times, lap times, stalls, derailments and resets, and a bandwidth summary (for the 1a pass lines and the bandwidth measurement in [[05-Technical/Networking\|Networking]], "Test plan") |
| Who can use them | Every player, in every Prototype 1 build; the server carries out each command, as with any other action |
| Where the code lives | In the game module. Each library exposes its readout values as plain data (decided 2026-12-12, the user; [[05-Technical/Technical Design Document\|Technical Design Document]], "Major modules") |

## Documentation and onboarding
How a new contributor gets set up in under a day.

Related: [[05-Technical/Technical Design Document|Technical Design Document]], [[04-Presentation/Art Bible|Art Bible]]
