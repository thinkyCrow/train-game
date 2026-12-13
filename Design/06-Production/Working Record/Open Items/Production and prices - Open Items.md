---
type: open-items
status: claimed
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/economy, gdd/data]
created: 2026-12-09
---

# Production and prices – Open Items

Topic note: [[06-Production/Working Record/Topics/Production and prices|Production and prices]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*"Open now" was drafted in the 2026-12-09 restructure; the owning chat confirms it on its next claim.*

- Passenger and mail pacing (with Passengers and mail).
- Hogs price and Hog Farm band, with a balance recheck of the related trees (handed on by Freight cars, 2026-12-07).
- Other rows addressed to Production and prices in the Pending log, "Handed on by the Freight cars chat".
- Handed on by the calculated values audit (user, 2026-12-09; Audit N-17): the Production and Prices handoff, "Feeder ratios" row, says a Cannery on cattle alone takes "about 3.4 Cattle Ranches". By Goods and Production it is about 4.1: Canned Meat at Slow is 360 t a season, at 33 head of Cattle (14.85 t) per 9 t that is 594 t of Cattle, and a Cattle Ranch at Slow makes 144 t. The row's "about 2 Cattle Ranches + 2 Hog Farms" and every other ratio in it were recalculated and match. To settle: the corrected figure in the handoff (its project mirror was removed 2026-12-09). Also noted: `Scripts/prices/v10.py` still has the Cannery on Very slow and the Hog Farm on Seasonal in its BANDS. Nothing was changed by the audit.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-13: in-town industries (Printing House, Brewery, Coach Works) have no platform of their own; their inputs are delivered to, and their outputs dispensed from, the settlement's depots (decided by the user in the Map and world design chat: Level and Content Design, "Map generator", row "Industries and settlements"; Decision Log, 2026-12-13). How a depot takes inputs for an in-town producer and hands out its output, and how that counts for growth and prices, is yours to settle. Found by Map and world design.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From "Open items by branch"

**Selected for discussion (2026-12-03, seventh chat): Production and prices.** **RECORDED 2026-12-07.** Prices now come from inputs (cost 1.25 × inputs through a value curve with group, bulk, freshness, precious and craft factors; only the raw anchors at $10/t are fixed; Passengers $20 base fare, Mail $6 a sack): Cargo Values, "Prices from inputs". Recipes rebuilt in car units at the 15-ton class (Slow / Medium / Fast pace setting), production in tonnes, families, classes and swaps, mine supplies by size, enhancers with the E rule, the Heat pool with fuels by period practice, **one Coal** for industries, engines and steam equipment (coaling towers pay $21/t, tenders only; pre-stock 1.4 t), stores 300 t / 350 m³ on the growth ladder, factory trades, town goods, mail slot: Goods and Production, "Production and prices rework". Decision Log 2026-12-07 rows and reversals. Working detail: Working Record/Drafts/Recipe Rework Draft; scripts: Working Record/Scripts/prices. Handoffs for other chats: claude.ai project, *Production and Prices Handoff – Updates for Other Chats*. Gold capped at one ingot car a season and per-industry machine slots with family machines added 2026-12-07; Flour skipped. Later goods, Explosives as a mine enhancer and Minecarts at every Large mine added 2026-12-07. Still open: passenger and mail pacing (Passengers and mail).

### From the branch table, "Open items it inherits"

Row heading: **Production and prices ◀ SELECTED (2026-12-03, seventh chat); RECORDED 2026-12-07**

Done: prices from inputs (Cargo Values), recipes, bands, enhancers, fuel, one Coal, stores (Goods and Production), Decision Log. Earlier open items closed: basis column restated in tonnes; Kerosene recipe fuel (Coal; any heat tier rules in Goods and Production); pre-stocked Coal 1.4 t (station draw explained and checked against history); Foundry output 1 Billet + 1 Beams per 3 Pig Iron. Machinery settled 2026-12-07 (per-industry slots: Medium 1 general, Large 2 general + 1 family machine built with a sample of the industry's output); gold capped at one ingot car a season. Later goods settled 2026-12-07 (Produce, Zinc Mine, Lime as Limestone; Flour skipped); Explosives an enhancer (Blasting slot); Minecarts at every Large mine. Still open: passenger and mail pacing (Passengers and mail)
