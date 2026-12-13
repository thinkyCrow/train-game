---
type: open-items
status: done
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/mechanics]
created: 2026-12-09
---

# Operation and physics – Open Items

Topic note: [[06-Production/Working Record/Topics/Operation and physics|Operation and physics]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Updated 2026-12-11 on reopening for Prototype 1.*

- **Prototype 1 readiness handoff:** D3, D4, D9 and D10 all answered (2026-12-11).
- **A train wrecked by speed through a dip** (the user's idea, 2026-12-10; not decided). Dips now press the wheels down harder in the derailment checks (Derailments and rerailing, "Summits and dips"); a wreck there would be a part breaking under the extra load, which waits on the part strengths (Wear and damage) and is out of scope for Prototype 1.
- **Flange depth:** the lift rule uses a 1 inch stand-in; a sourced narrow-gauge figure is wanted.
- **Grades above 6%** (from the Track building and terrain chat; the builder now allows 15%): the hauling benchmarks and the brake test stop at 6%. Suggested: 8%, 10% and 15% columns for the geared engines, what the rod engines do there (slip or stall), and the brake test on those grades. **Deferred to after Prototype 1** (user, 2026-12-11; Decision Log): the table need not be filled in yet.
- **Where the 125 m summit test lives** (a solver test case, or a variant of the test layout, which is Track and test oval's) is not set.
- Curve-formula calibration still waits on sources.
- Rail weight is deferred with track damage.
- Rows marked OPEN in the Pending log, "Operation and physics", are playtest details and sources being sought.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-09: Pending Decisions Log, "Operation and physics (opened 2026-12-03)", row "Turntables: open details": marked SETTLED, but it still holds the turn speed and snap to tune in playtesting, and a recheck of the fit if real engine-and-tender wheelbases are found. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-09: Pending Decisions Log, "Operation and physics (opened 2026-12-03)", row "Geared engine speed limits": marked SETTLED, but it still holds a "Still open" list: the integrity × 1.45 placeholder, Climax A's 6 mph resting on a weaker source, and the Shay A 10 and 18-ton on Lima's 1921 class figures. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-09: Pending Decisions Log, "Operation and physics (opened 2026-12-03)", row "Power at speed (flat-track runaways)": marked SETTLED, but it still holds a "Still open" list: the zero point as a judgment, light rod engines passing integrity by up to 6%, and checks not rerun with geared engines at 75%. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-09: Pending Decisions Log, "Operation and physics (opened 2026-12-03)", row "Sanding: open details": marked decided except the revisit item, but it still holds that item: drag on the cars from sanded rail, and sanding on dry rail to watch in playtests. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-12: [[02-Design/Systems/Braking|Braking]], "Downhill reference descents" (its Decision Log row of 2026-12-04 says to revisit "when map sizes and terrain settings are set"). Both are now set ([[03-Content/Level and Content Design|Level and Content Design]], "Map sizes and terrain"; Decision Log): square maps of 4, 16 or 32 km a side, matching the rule's examples; ground roughness is a setting of its own whose height range scales with the map's size. The rule's H (150 m hills, 400 m mountains) becomes a value for each terrain level at each size. Starting values were set the same day (Level and Content Design, "Map sizes and terrain", terrain levels): height ranges of 40 / 100 / 200 m on 4 km maps, 80 / 150 / 400 m on 16 km and 100 / 200 / 600 m on 32 km (Gentle / Rolling hills / Mountainous), so the 16 km figures keep 150 m and 400 m. Found by Map and world design.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From "Open items by branch"

**Selected for discussion (2026-12-03): Operation and physics.** Air drag, overspeed wear (its curve too), the regulator and reverser force model, double-heading, turning engines (turntable fit checked) and the curve-limit rule decided the same day; rail weight deferred with track damage; geared engine speed limits decided that evening (Lima's per-class limits as shaft speeds, integrity × 1.45 placeholder), and the power-at-speed model (Cole's factors, then Diamond's fade) that keeps flat-track runaways in check; curve-formula calibration still waits on sources.

### From the branch table, "Open items it inherits"

Row heading: **Operation and physics ◀ SELECTED (2026-12-03)**

Air drag, overspeed wear (curve ×2 at integrity, placeholder), regulator and reverser (force model), double-heading and turning engines decided 2026-12-03; curve limits rule decided (first-pass rule by wheel arrangement; blind-driver, truck, tread and railhead data delivered by Engines and tenders 2026-12-05); rail weight deferred with track damage (open details in Pending Decisions Log); geared engine speed limits decided (Lima anchor, integrity placeholder); power-at-speed model decided (Cole, then Diamond's fade); no separate gear-loss factor (decided 2026-12-04); brakes: fade dropped, braking wears wheels, 1909 air-brake ratios, reference descents by map size, air model decided for playtesting (retainers needed from 6%; 7.5% edge accepted), brake controls decided (sliders: engine brake, Air Brake, Compressor; Hand Brake and Retainer on cars; details open); slack started (draft-gear slider 4×, impacts by the real force (zones replaced 2026-12-05), starting resistance 20 lb/ton, coupler values with a strength slider, brakes along the train decided); sanding supply decided (dome capacities by size, kept for 1.0 and EBT No. 12's two domes double 2026-12-05, 4–8 lb a minute, spout refill, on/off toggle; no drag on the cars for now); overspeed wear parts decided; K-27 compound checked against the force model; full-gear cutoff 85% for all engines; friction draft gear for everything; standard sideways play 1.2 in (curve calibration to the K-28 on Silverton); blind-driver curve results accepted for playtesting; advised curve radius = 1.25 × practicable for rod engines and 1.5 for geared, curve limits written for every engine (Engine Data, "Curve limits", 2026-12-05); cars' curve limits by the wheelbase rule and a coupler limit (2.8 × length over couplers for freight cars, 1.85 × for passenger cars, sliders; Car Prototypes, 2026-12-05); whole-train curve test run and accepted for playtesting (results in the Pending log); wheel-climb check holds 50 ms (game time; not stretched for network lag, see Multiplayer and Social Design); draft-gear preload and straight-track coupler play closed (left out); coupler side clearance confirmed from the MCB pages (2½ in); retainers hold 15 lb while set (no period blowdown figure; 45 s stand-in), 30 lb retainer a $100 per-car upgrade (2026-12-06); draft gear 13× default with long travel (stiffness kept at the old 4× feel, the slider sets the travel; from the brainstorm handoff, 2026-12-06; Mechanics' gear-solid speeds corrected); **this branch's list is done**; 75% pulling force for geared engines decided 2026-12-05 in Engines and tenders; hauling by engine class closed 2026-12-05 (superseded)
