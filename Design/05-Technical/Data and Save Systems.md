---
type: technical
status: draft
stage: production
solo-essential: false
tags: [gdd/technical, gdd/data]
created: 2026-11-26
---

# Data and Save Systems

## Static game data
**Format: JSON files on disk (decided 2026-12-11, the user; Technical design chat, T7 part 1).** Engines, cars, goods, the physics tables and the track file are plain JSON text files, read at startup by our own loader in the engine-free core ([[05-Technical/Technical Design Document|Technical Design Document]], "Train physics", row "Core"), so the core's automated tests read the same files the game does without starting Unreal, git shows every change line by line, and a script can export the vault's tables into them. Base content and mods are meant to load through the same path; how that works is T7 part 3, still open. Not Unreal data tables or data assets. The file format has no bearing on what Iris sends: files are read into the game's own model, and what travels is that model, packed.

**The reader: nlohmann/json, in the core (decided 2026-12-12, the user; T7).** One reader serves the game and the core's test program, so both read every file the same way. The core reads each file into its own plain structs; the physics values stay there, and an adapter on the Unreal side copies across only what Unreal uses (which models and sounds an item uses, its display name, the dimensions the graybox needs). Not Unreal's own JSON reader and converter: they work in Unreal's types, cannot live in the core, and would leave the test program needing a second reader that could read a file differently. Unreal's JSON remains fine on the Unreal side for anything that is not game data (editor tools, settings). Listed in [[05-Technical/Technical Design Document|Technical Design Document]], "Third-party dependencies".

**Units: metric, with the unit in every field name (decided 2026-12-12, the user; T7 part 2)**, for example `boiler_pressure_kpa` or `mass_kg`. One system from file to simulation, as the track file already is; the export script converts the vault's imperial tables. **Unit sizes and precision (decided 2026-12-12, the user):** readable sizes (kPa for pressure, litres for volume, kg for mass, m for length; the core converts to its base units on load), and values written at **full precision**: as many digits as it takes to read back the exact number the export worked out (120 psi is written 827.3708848460125 kPa, not 827). Nothing is rounded on export; the vault's rounding rule is for what is shown, not for stored data. Size checked: a 150-field engine record is about 7.5 KB at full precision against 5.5 KB in whole numbers, loaded once at startup and never sent over the network. What players see is converted in the UI, imperial or metric by a setting ([[05-Technical/Technical Design Document|Technical Design Document]], "Units").

**Loading: the base game is the first mod (decided 2026-12-12, the user; T7 part 3).** Content comes in **packs**: each pack is a folder with a small manifest file giving the pack's ID, name, version and file format version. The base game is a pack like any other and always loads first, so every start of the game runs the same path a mod uses. **Where it sits (decided 2026-12-12, the user):** `Game\RailroadGame\Packs\base\` in the repository, outside every reusable plugin ([[05-Technical/Technical Design Document|Technical Design Document]], "Major modules", "Folders"); how a packaged build ships that folder as plain files is the Prototype 1 chat's to set up. Later packs can add new items, or replace an item by using its ID (IDs: D16, still open). Prototype 1 has only the base pack (*Eureka*, its tender, the Flat 5, the log, the physics tables and the test layout), loaded through the full path. Not decided yet: the load order among packs after the base one.

**File versions (decided 2026-12-12, the user; T7 part 3).** Every data file and every pack manifest carries a **file format version** in two parts, major.minor; each pack also has its own **pack version**, which changes when its content changes (a figure corrected, an item added).

| File meets the game | What happens |
|---|---|
| Older format | Upgraded on load, step by step (1 to 2, then 2 to 3) to the current format, in memory only; the file on disk is not touched. Each step is small and tested on its own |
| Newer minor (only new, optional fields added) | Loads; the fields the game does not know are skipped and noted in the log |
| Newer major (anything renamed, removed or changed in meaning) | That pack is refused, with a message naming the file and both versions (for example "This pack needs a newer version of the game"); the game and other packs still load |

Matching packs between server and clients on joining is T9 and D17.

**Item IDs (decided 2026-12-12, the user; readiness handoff D16).** Every engine, tender, car and good has a fixed ID, separate from the store name players see.

| Rule | Detail |
|---|---|
| Form | `pack:name`: the pack's ID, a colon, then a name in lowercase letters, digits and underscores, for example `base:eureka`, `base:eureka_tender`, `base:flat_5`, `base:logs` |
| Unique | Within its kind (engines, tenders, cars, goods) |
| Fixed for good | Never renamed, even when the store name changes, and never reused for another item. Store names are display text, kept separately so they can be translated |
| Mods | A mod's own items carry its own prefix (`mymod:...`); a later pack that uses an existing ID (for example `base:flat_5`) replaces that item (T7 part 3) |
| On the network | When a player joins, the server sends a short table matching each ID to a small number, and messages carry the number ([[05-Technical/Networking|Networking]], "Message schema (draft)") | Still open under T7: the load order among packs after the base one (not needed for prototype 1).

**File layout: one file per item (decided 2026-12-12, the user; D16 part 2).** Inside a pack, folders by kind, one JSON file per item, named by the item's ID without its pack prefix: `engines/eureka.json`, `tenders/eureka_tender.json`, `cars/flat_5.json`, `goods/logs.json`. Shared physics tables get one file each in `tables/` (for example Cole's speed factors, the Davis coefficients, the grip table, the shoe friction curve, couplers and draft gear). A mod adds or replaces one item with one file; the export script writes one file per vault row.

**Field lists:** each kind's fields come from the vault's own columns. The Prototype 1 chat writes them down as it builds the export script, for the kinds prototype 1 needs (*Eureka*, its tender, the Flat 5, the log and the physics tables), and records them here; the other kinds follow as they are built (decided 2026-12-12, the user).

Schema, validation, hot-reload: to come.

## Save data
**Prototype 1's save, in the full game's format (decided 2026-12-12, the user; T11).**

| Item | Decision |
|---|---|
| Format | JSON, read and written by the same nlohmann reader in the core, with a major.minor format version and the same rule as the data files: older saves upgraded step by step on load, a newer minor loaded with unknown fields skipped, a newer major refused with a message |
| Who saves | The server, into its own save folder. Clients never write the world's save |
| What it holds | The game build and the pack list it was made with; the switch settings; the next free segment and node numbers (Technical Design Document, "Track data model"); for each train, its path, each car's position and speed, the controls (regulator, reverser, brakes, hand brakes), the fire, boiler and tender state, and the loads; the cash (from 1b); **each player's last place** (below). It is the full game's layout from the start, with fewer parts filled in |
| When | When the server shuts down, and every 5 minutes (a stand-in, kept in data); a save command for testing |
| Other packs | A save made with a different pack list is refused with a message, by the same exact-match rule as joining ([[05-Technical/Networking\|Networking]], "Sessions and matchmaking") |

**Who writes what (decided 2026-12-12, the user).** Each library reads and writes its own state (the track's switch settings and numbers, each train, each boiler, each player's place) with the content library's reader and version rule; the game module assembles the file. There is no save module ([[05-Technical/Technical Design Document|Technical Design Document]], "Major modules").

**A returning player (decided 2026-12-12, the user):** they start where they last were if that is still possible. If they were on a train that still exists and has not moved since they left, they return to their place on it (held in the car's own space, as on a moving train: Technical Design Document, "Train physics", row "Players on a train"); if they were on foot and that spot is still clear, they return there; otherwise they start at the spawn platform. So the save keeps, for each player, the vehicle and their place in its space, or their place in the world, and where that vehicle stood when they left. A ghost train that ran on after its driver dropped out has moved, so its driver starts at the platform; what the ghost train shows is Multiplayer's (D17).

**Later: sharing maps (the user, 2026-12-12).** A later multiplayer feature shares maps both in game and through the Workshop already discussed for the store. A save already carries its pack list and format version, so it can stand on its own when shared; how sharing works is Multiplayer's.

Corruption handling and backups: to come.

## Save schema
```json
{
  "version": 1,
  "player": {},
  "world": {}
}
```

## Settings and profile data

## Cloud sync and conflict resolution

## Security and cheating
Client trust, encryption, tamper detection.

## Privacy and compliance
Personal data stored, retention. See [[07-Business/Legal and Licensing|Legal and Licensing]].

Related: [[05-Technical/Technical Design Document|Technical Design Document]], [[05-Technical/Networking|Networking]]
