---
type: working-record
status: active
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/working-record, gdd/index]
created: 2026-12-09
---

# Working Record – Folder Guide

The design notes are the authority. This folder holds the record of how the values were reached, the sources, the scripts, the handoffs and the open items. The fold-in of 2026-12-03 and the consistency pass that followed brought the design notes onto the ton classes, the current engine roster, the crane tiers and the 30 levels.

## Where decided content lives

| Topic | Design note |
|---|---|
| 55 engines as built: cylinders, weights, tractive effort, speeds, boilers, capacities | 03-Content/Engine Data.md |
| Hauling benchmarks in tonnes (full boiler output) and practical / integrity speeds | 03-Content/Hauling Benchmarks.md |
| Roster by family, source years, fuel tally | 03-Content/Locomotive Roster.md |
| Engine prices, tender table, car prices by ton class, starters | 03-Content/Purchase Prices.md |
| 30 levels: engines and cars per level | 03-Content/Unlocks by Level.md |
| Cars by ton class: rules, car list, weights, load counts for every good, unit prices | 03-Content/Rolling Stock.md |
| Every car with its prototype, dimensions and weight (rewritten by car name) | 03-Content/Car Prototypes.md |
| XP curve, crane tiers and thresholds, loading yardstick table, level scheme, car unlock rule | 02-Design/Progression and Economy.md |
| How loading and unloading play: one-page summary of the decided rules (2026-12-06) | 02-Design/Systems/Loading, unloading and payment.md (Mechanics E2c) |
| Platform cranes, steam crane, coal use, chutes and racks, steam pumps, speeds rule, carried shares, auto-load, rerailing | The system notes in 02-Design/Systems/ (split out of Mechanics 2026-12-09); 02-Design/Mechanics.md is the hub and its table says which note holds each section letter |
| Recipes, families, bands, enhancers, fuel and heat, one Coal, stores (Production and prices rework, 2026-12-07) | 03-Content/Goods and Production.md |
| Prices from inputs, price table, fares and mail (2026-12-07; the old tiers are in the root Archive folder) | 03-Content/Cargo Values.md |
| Every decision, with "Your idea" marks; reversed decisions | 06-Production/Decision Log.csv and Decision Log - Reversed.csv (described in 06-Production/Decision Log.md) |
| Market research: competitors, positioning, praise and complaints, gaps, risks; rivals compared with our plan | 01-Concept/Competitive Analysis.md; 01-Concept/Feature Comparison.md; 07-Business/Market Analysis.md |
| Release plan, prototype order and the chats not yet started | 06-Production/Scope and Roadmap.md; 06-Production/Working Record/Roadmap - Planning Record.md |
| Prototype 1 scope: what the first build tests and leaves out (2026-12-06) | 06-Production/Prototype 1 Scope.md |
| Engine and platforms (moved from Scope and Roadmap 2026-12-09) | 05-Technical/Technical Design Document.md |
| Trademark and copyright research (moved from the Pending Decisions Log 2026-12-09) | 07-Business/Legal and Licensing.md |
| Risks, scored and tracked | 06-Production/Risk Register.md |
| Snapshots and the list of notes changed | 06-Production/Version History/ |

## What is in this folder

| File | What it is |
|---|---|
| Start Here.md | The claim table and its six instructions. Nothing else. |
| Start Here - Technical.md | The claim table for technical and build chats, and its eight instructions (2026-12-10). Nothing else. |
| Topics/ | One note per topic: scope, where to start reading, its handoffs, its open items and a log (2026-12-09). |
| Open Items/ | One file per topic: what is left, plus the history carried over from the old Start Here (2026-12-09). |
| Handoffs/ | Every handoff between chats (gathered 2026-12-09). Three were copied in from the claude.ai project and renamed on 2026-12-09 (their project copies were removed the same day): Handoff - Market research for Technical design (was Technical Handoff - From Market Research), Handoff - Market research and brainstorm mailbox (was Market Research - Brainstorm Handoff), Handoff - Brainstorm updates for existing chats (was Brainstorm Handoff - Updates for Existing Chats). Each handoff's `from` and `for` frontmatter names the sending and receiving topics. |
| Handoffs/Handoff - Technical design (prototype 1).md | What the Roadmap chat hands the Technical design chat for the first build: fixed constraints, the decisions to make (T1–T12), the test layout and tester setup (2026-12-06). |
| Handoffs/Handoff - Prototype 1 readiness.md | What the Prototype 1 chat hands twelve topics: the design information the first build still needs (items D1–D17), a suggested order and what each topic is asked (2026-12-10). |
| Handoffs/Handoff - Wear and Damage.md | What Operation and physics hands the Wear and damage chat: the wear framework, every wear and damage source decided so far, the open questions (2026-12-05), the disaster design intent and period material strengths (2026-12-06). |
| Handoffs/Handoff - Production and prices updates for other chats.md | What the Production and prices chat hands other chats (2026-12-07; renamed 2026-12-09 from Production and Prices Handoff - Updates for Other Chats). |
| Handoffs/Handoff - Unloading cranes.md | What Freight cars and loads hands Loading equipment on unloading cranes and gondola unloading, with the replies and the stakes and log car suggestions (2026-12-06). |
| Handoffs/Handoff - Naming and Sumpter Valley dates.md | What the Legal chat hands Engines and tenders, Tank cars and liquids and Freight cars and loads on display names and Sumpter Valley car dates (2026-12-05). |
| Working Rules.md | How to work in the vault: where things go, frontmatter and tags, and the user's standing rules. |
| Folder Guide.md | This note. |
| Audit.md | What was moved where when Start Here was cut down (2026-12-09). |
| Roadmap - Planning Record.md | The Roadmap chat's planning record: decided process items, open suggestions, design readiness, Prototype 1 choices, the chats not yet started (2026-12-04 to 12-06; copied in from the claude.ai project 2026-12-09). |
| Decisions.md | The user's answers to the audit's INPUT decisions and what each changed (2026-12-09). |
| Pending Decisions Log.md | **Open items only** (rewritten 2026-12-03). New undecided items go here. |
| Ideas - Not Scheduled.md | Ideas no topic owns yet. |
| User Ideas.md | The user's handwritten ideas. Only the user edits it, except to mark an idea accepted or rejected. |
| Brainstorm Record - Ideas Only.md | The brainstorm chat's record of the user's ideas (15 so far): where each would go, what it touches and what it clashes with. **Nothing in it is decided**; read it when the user asks or your row below points to it. The claude.ai project copy was removed on 2026-12-09. |
| Drafts/ | Working papers whose decided content is already in the design notes (folder made 2026-12-09; the four notes below were moved in, names unchanged). |
| Drafts/Recipe Rework Draft.md | The Production and prices chat's working draft (2026-12-06 to 12-07): sourcing, checks and reasoning behind the recorded recipes, prices, enhancers, fuel and stores (sections 1–29). The design notes are the authority. |
| Drafts/Load Counts Draft.md, Drafts/Sourcing Review Notes.md | Working papers from the sourcing pass. Their decided content is in the design notes. |
| Drafts/Hauling Benchmarks - recalculated draft.md | Superseded by the content note; kept for its "limited by" and "old table" columns. |
| Unsorted.md | Text taken out of notes during the Vault organization pass (2026-12-09) that has no clear home, kept word for word under the note it came from. Not current design text. |
| Archive/Handoff Checklist - superseded 2026-12-02.md | A working paper from the sourcing pass: a session handoff written 2026-12-02 (moved here 2026-12-09). Its decided content is in the design notes. |
| Archive/Pending Decisions Log - decided rows superseded 2026-12-09.md | The 40 rows of the Pending Decisions Log that were decided, settled, closed, fixed or superseded with nothing left open, moved out word for word on 2026-12-09 (Audit, W-01). |
| Archive/Start Here - written 2026-12-09.md | The full Start Here as it stood before it was cut down. |
| Archive/Pending Decisions Log - written 2026-12-03.md | The full working log, in time order (about 1,040 lines). History and reasoning; later entries supersede earlier ones. |
| Archive/ (other files) | Earlier logs written on 2026-12-01; the car section as first written. |
| Scripts/prices/ | The price and recipe model (`v4.py` core through `v10.py` current; `stores.py`, feeder and loop checks). |
| Scripts/vault_organization_2026-12-09/ | The Vault organization pass (2026-12-09): `snapshot.py`, `check_links.py` and `check_nothing_lost.py` (they change no note), `vo.py` and `audit_mark.py` (helpers), and the edit scripts `moves_patch.py`, `w01_pending_rows_patch.py`, `w01_route_leftovers_patch.py`, `h_boundaries_patch.py`, `mirrors_removed_patch.py`, `d09_t10_patch.py`, `systems_index_columns_patch.py`, `e2c_s07_unsorted_patch.py`, `structure_d_s_patch.py`, `structure_s_t_patch.py` and `m15_split_mechanics.py`. |
| Scripts/calc_audit_2026-12-09/ | Check scripts from the calculated values audit (2026-12-09): they read the notes, print differences and write nothing. `derived_hs.py`, `derived_from_parts.py` (Engine Data derived values), `yardstick.py` (crane cycles, tier throughputs, loading yardstick fills), `tank_cars.py`, `car_axle_halves.py`. |
| Scripts/burnham_reefer_patch.py, car_eligibility_patch.py, passenger_cars_patch.py | One-off edit scripts moved in from the vault's root `Scripts/` folder (2026-12-09). |
| Scripts/ | The calculation scripts (Python). `foldin_*.py` are the scripts that rewrote Engine Data, Purchase Prices and Mechanics on 2026-12-03 (they hold the 59-engine data set in one place); `consistency_*.py` rewrote Car Prototypes and Rolling Stock by car name. `bench.py`, `b2.py`, `new.py` reproduce the hauling benchmarks and `speed.py` the speeds with a train; `geared_speeds.py` the geared speed rule; `geared75.py` (with `geared75_write.py` and `geared75_descent.py`) the geared engines at 75% of boiler pressure (2026-12-05); `platform_cranes_final.py` the crane, steam and pump figures; `curve_limits.py` and `car_curve_limits.py` every engine's and car's advised and practicable curve radius (2026-12-05); `heisler_ratio.py` the Heisler gearing by grip, `endurance.py` the onboard endurance and `dunkirk_gilbert.py` the Dunkirk / Gilbert lineup figures (2026-12-05); `tags.py` the performance tags (2026-12-06). |
| Sources/ | Transcriptions of the catalogue and register pages the values rest on (Baldwin 1885 and 1900, Brooks 1899, Climax 1924 (Catalogue L), Lima Shay 1911 / 1921 / S-4 with the 1906 and 1912 tractive-effort articles, Lima Shay speed limits, Heisler articles, Porter 1908, Official Railway Equipment Register 1917, D&RGW roster 1923, ASCE rail sections, running gear for curves, sand). This is `Working Record/Sources/`. The vault's root `Sources` folder (the scanned books and catalogues) is not to be used unless the user says so. |
