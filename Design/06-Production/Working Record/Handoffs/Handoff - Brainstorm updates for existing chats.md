---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Game design brainstorm
for: Operation and physics, Progression, Production and prices, Freight cars and loads, Roadmap, Market research, Legal
tags: [gdd/production, gdd/handoff]
created: 2026-12-06
source: copied 2026-12-09 from the claude.ai project doc of the same name
---

# Brainstorm Handoff – Updates for Existing Chats

Written 2026-12-06 by the brainstorm chat ("Game design brainstorm chat"). **If you are a started chat refreshing on the project, find your section below.** Each section lists what changed in brainstorming that touches your branch and what you are asked to do.

**Nothing here is decided** unless it says so. Items marked **user's aim** are what the user said they want; items marked **suggestion** are the brainstorm chat's. Decide them in your own chat in the usual way (design notes, Decision Log, snapshot first), then mark your row **Done** in the status table at the bottom.

Full detail for every idea: *Brainstorm Record – Ideas Only* (ideas 11–15 and the "For Operation and physics" table).

---

## Operation and physics

| Item | Detail | Asked of you |
|---|---|---|
| Draft-gear slider default | **User's aim:** test at **13×** instead of the decided 4×, with the slider reaching down to **1×**, so loaded cars can couple at about 10 mph before the draft gear goes solid | Rescale with the real model and confirm the couple speeds. Brainstorm estimate (scaled from your handoff figures by the square root of the setting): about 10 mph loaded and 16 mph empty at 13×, against 5.6 and 9 mph at 4×. Note it softens every hit below solid (couplings and train-to-train collisions alike) and changes little at 40 mph. Decide whether to make 13× the playtest default |
| Wreck monuments (brainstorm idea 13) | **User's aim:** severe wrecks stay on the map as frozen monuments. Significance comes from the **single biggest hit**; cutoffs of **30+ or 40+ mph** were discussed. **Force at impact** is the game's own estimate worked out from energy lost (energy ÷ stopping distance), not the physics engine's contact forces | No decision needed here; the idea belongs to Wear and damage (not started). For your awareness: suggestion is to measure the cutoff as **speed lost in the biggest single hit** (mass-independent), with a boiler explosion qualifying on its own. The wreck log (airtime, tumbles, hits, highest and lowest points) would be kept by the host only while derailed |
| Stations stub or through (idea 15) | **User's aim:** stations work as stub-end or pull-through depending on how track is laid | Nothing to decide; stub tracks rely on your decided turning rules (run around, wye, turntable, loop) |

## Progression

| Item | Detail | Asked of you |
|---|---|---|
| Delivery XP | **User's aim:** deliveries of supplies and machines that grow industries and towns **count toward the general delivery XP**, which the user plans to revisit with you | Fold into your open item on fuel-delivery XP: one rule for which deliveries earn XP and how much |
| Two industry levels (idea 14) | **User's aim:** a **shared** level from industry XP (the global crane tiers, as now) and an **individual level per site** from that site's supply and machine deliveries. Upgrades are **shared by all players** and go **by site** (two sawmills grow independently). **No shrinking** | Check the crane-tier thresholds still read clearly beside per-site growth. The per-site growth itself belongs to the Economy and growth chat (not started) |
| Settlement growth (idea 15) | **User's aim:** villages, towns and cities grow on the same pattern from deliveries of food, building supplies and other goods | XP for those deliveries, under the same rule as above |
| Division of labor | **User agreed (2026-12-06):** Economy and growth owns what grows, what it takes and what it changes; **Progression owns the XP and unlock side** | — |

## Production and prices

| Item | Detail | Asked of you |
|---|---|---|
| Industry growth baseline (idea 14) | **User's aim:** an industry's **small size uses today's seasonal production figures** (the 15-minute season), converted to per second (per-season ÷ 900 s); upgrades raise them. Three sizes, small / medium / large, with two store upgrades between each | Keep the seasonal figures as the small-size baseline while you settle recipes in tonnes. **Testing ladder (user: good enough for testing):** Small rate 1×, stores 1× → input store 1.5× → output store 1.5× → Medium rate 1.5×, stores 2× → input store 2.5× → output store 2.5× → Large rate 2×, stores 3× |
| Second input options | **User's aim:** growth can add a second input option to an industry (like Kerosene's Coal or Cordwood) | **Assigned to you by the user:** which industries get a second input, and the ratios |
| Machinery good | Industry growth needs deliveries of **supplies** (building materials such as lumber, beams, rails, pipes) and **machines** | Suggestion: add a Machinery good, the Foundry the likely maker. Decide whether it exists and its recipe |
| What towns take (idea 15) | **User's aim:** towns grow from food, building supplies (beams, lumber, tools, etc.) and other goods; **cities take Stagecoaches at least** | Which goods each settlement size takes; Stagecoach supply |
| Off-map supply (idea 1) | **User's aim:** off-map supply **follows the industry's size**: a trickle while small, rising as it grows. It never grows an industry | For awareness; the share belongs to Economy and growth |

## Freight cars and loads

| Item | Detail | Asked of you |
|---|---|---|
| Caboose: posted map (idea 14) | **User's aim:** growth stays semi-hidden; **a map posted in the caboose** shows each industry and settlement with its size and upgrade level | Add to the decided caboose roles (desk, cupola view, bunks) |
| Office copy | **User's aim:** **an office of some kind holds every document the caboose has** (waybills, lifetime records, the map), so players without a caboose still see them | For awareness; the office building is a Buildings item. Suggestion: station, depot or Freight House office |
| Car stencils and paperwork (idea 12) | **User's aim:** nothing printed by default; optional pre-generated text includes **weights and measurements** and **paperwork** such as dangerous-goods warnings; road numbers printed only if the player sets one | Suggestion: stencils generated from each car's own Car Prototypes figures (capacity, light weight, build year) so they stay true. Confirm the data is there. The rest belongs to Presentation and customization (not started) |

## Roadmap

| Item | Detail | Asked of you |
|---|---|---|
| Chat A renamed | **User agreed (2026-12-06):** brainstorm chat A is now **Economy and growth** and holds ideas **1, 3, 6, 14, 15** (and the price side of 5) | Update the Working Record row "Economy model (NOT STARTED; brainstorm chat A)" and your own "Chats not yet started" table |
| New scope | Industry growth (idea 14: three sizes, stage buildings, reserved plots), settlement growth (idea 15: village / town / city, depot that splits into freight and passenger depots, then a hub; stations stub or through), wreck monuments (idea 13: frozen wrecks, memorial site, launch stand-in sunk in the ground under a dust cloud), customization (idea 12: wood bases, stain, text slots) | Weigh for Early Access scope; growth stages add art and layout work for Art direction, Industries and Map and world design |
| Rows for not-started chats | Ideas now relevant to: **Industries** and **Map and world design** (reserved plots sized for the largest stage, room at both ends of stations), **Buildings** (the office, depot stages, the hub), **Passengers and mail** (passengers and mail by town size), **Presentation and customization** (idea 12), **Wear and damage** (idea 13), **Difficulty dial and settings** (monument toggle, cutoff slider, replacement-cost slider 0–100% of sticker price, free by default) | Add pointers to *Brainstorm Record – Ideas Only* in those Working Record rows if you think it helps |

## Market research (optional)

| Item | Asked of you |
|---|---|
| New ideas to look for rival evidence on | Town and industry growth (e.g. Transport Fever town growth, Railroader's hauling milestones: how growth is triggered and shown); persistent wrecks or monuments in any game; wood-and-stain or similar period customization. Answers can go in the usual mailbox, *Market Research – Brainstorm Handoff* |

## Legal (optional)

| Item | Detail |
|---|---|
| Names on models | **User's aim (idea 12):** nothing printed on engines or cars by default; branding only in player text slots, or a default fictional railroad named after the map. This keeps real railroad names off the models unless a player types one, which may narrow the railroad-name question. Player-typed text is user-generated content (host setting and a "hide others' text" toggle suggested) |

## No update needed

Engines and tenders (idea 11 was decided there), Tank cars and liquids, Loading equipment.

---

## Status

| Chat | Status |
|---|---|
| Operation and physics | **Done (2026-12-06):** draft gear **13× default with long travel**, the user's idea ("the 13× values with the 4× action"): the spring's stiffness stays at the old 4× feel and the slider sets the travel (1 in at 1×, 2 in at 4×, 3.6 in at 13×). Couple speeds from the slack model: the gear goes solid at about **13 mph for two loaded cars and 21.5 mph for two empties** (4×: 7.4 and 11.9; the 5.6 / 9 mph figures were estimates from before friction gear, now corrected in Mechanics). Ordinary stops and starts are unchanged from 4×. **Correction to the note above:** a plain 13× (stiffer spring) would have made every hit below solid *harder*, about 1.8× at the same speed; the long-travel version avoids that. Mechanics C3, Decision Log. Wreck monuments and stub stations noted; nothing to decide here |
| Progression | Open |
| Production and prices | **Done (2026-12-07):** Small size uses the new tonne figures (car load at the 15-ton class × 20 × band trains), and the testing ladder multiplies rate and stores (stores 300 t / 350 m³ at Small). Second input options are **swaps** (yield-equivalent alternatives; a recipe is available on a map if any one alternative is supplied). **Machinery exists** (Machine Shop: Steel Billet + Pig Iron + Heat; specialized machines still open). What towns take is set by category (building supplies, food, fuel, store goods, Stagecoaches and Automobiles), plus a **mail slot** (500 sacks; 1 to Town, 2 to City). Details: *Production and Prices Handoff – Updates for Other Chats*; Goods and Production and Cargo Values in the vault |
| Freight cars and loads | **Done** (2026-12-11): the posted map is the fifth caboose role, always current (Rolling Stock); the office copy and the stencils handed on in the Pending log ("Handed on by the Freight cars chat": Buildings; Presentation and customization; the map's screen to Accessibility, UI and controls) |
| Roadmap | Partly done (2026-12-06): chat A renamed in the Working Record (vault and project) and the Roadmap record; pointers added to the seven rows. Still open: weighing ideas 12–15 for Early Access scope |
| Market research (optional) | **Done (2026-12-06):** answers in *Market Research – Brainstorm Handoff*, section 5 (growth, wrecks, period finishes, cross-checks). Two user's aims from that chat change ideas 13 and 12. **Landmark disasters (idea 13), stated with strong emphasis:** only dramatic wrecks qualify, a train of several hundred tons thrown off the track in a terrifying way; a boiler explosion is a disaster but **not** a landmark criterion (a boiler can blow standing still), replacing "a boiler explosion qualifies on its own"; the bar must be high so the map isn't littered. **Numbering (idea 12):** an empty number box means no number; none is required |
| Legal (optional) | Open |
