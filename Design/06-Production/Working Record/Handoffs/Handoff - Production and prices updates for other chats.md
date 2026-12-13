---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Production and prices
for: Map and world design, Freight cars and loads, Economy and growth, Difficulty dial and settings, Passengers and mail, Loading equipment, Engines and tenders, Progression
tags: [gdd/production, gdd/handoff, gdd/economy]
created: 2026-12-07
---

# Production and Prices Handoff – Updates for Other Chats

Written 2026-12-07 by the Production and prices chat (seventh chat). **If you are a started chat refreshing on the project, find your section below.** Everything here was **decided and recorded** on 2026-12-07 unless it says otherwise: vault notes *03-Content/Goods and Production* ("Production and prices rework"), *03-Content/Cargo Values* ("Prices from inputs"), the Decision Log (2026-12-07 rows and reversals). Working detail and sources: *Working Record/Drafts/Recipe Rework Draft*; model scripts: *Working Record/Scripts/prices* (`v10.py`, `stores.py`).

Decide your own items in the usual way (design notes, Decision Log, snapshot first), then mark your row **Done** in the status table at the bottom.

---

## The short version (for every chat)

- **Prices come from inputs.** Cost = 1.25 × inputs, through a value curve with group factors (Mines 1, Forests 1.18, Agriculture 1.51, Manufactures 1.88, Animals 2.27), a bulk factor for light goods, freshness for Milk, Eggs and Fruit, a precious factor (gold chain and Silver ×2, with a Silver exception) and a craft factor (Stagecoach and Automobile ×10). **Only the raw anchors keep a fixed price: $10 a tonne** (Logs, Cordwood, Water, Seeds, Limestone). Passengers and Mail are raw goods the settlement produces: **$20 base fare, $6 a sack**.
- **Recipes are balanced in car loads at the 15-ton class** and run in whole-tonne batches. Production is in tonnes: Small season output = car load × 20 × band trains (Fast 4, Medium 2, Slow 1⅓, Seasonal 1, Very slow ⅔).
- **One Coal** for industries, engines and steam equipment. Coaling towers take Coal, pay **$21/t**, and fill tenders only.
- **Stores: 300 t dry or 350 m³ liquid at Small**, on the growth ladder (1.5×, 2×, 2.5×, 3×).

## Map and world design

| Item | Detail | Asked of you |
|---|---|---|
| Families and goods tree | Raw producers (Logging Camp, Pumping Station, Seed House, Limestone Quarry, Brickyard); mines (Iron, Copper, Silver-Lead, Coal, Gold, Zinc) and the Oil Field; Stamp Mill; one Smelter with up to five lines; Foundry and Metalworks; Sawmill, Paper Mill, Printing House, Charcoal Kiln; farms and ranches (Grain, Orchard, Hops, Produce; Cattle, Dairy, Chicken, Hog, Sheep; Fiber Farm growing Cotton or Flax); food works (Cannery, Brewery, Distillery, Soap Works, Refinery); a generic Factory that spawns named trades (Machine Shop, Cooperage, Furniture, Implements, Brass Works, Coach Works, Automobile Works, Textile Mill). Full recipe table in Goods and Production | Use for map generation |
| Classes and swaps | Classes (Grain kinds, Hay, Fruit, Produce, and **Fiber: Cotton in the South, Flax in the North**, added 2026-12-07 evening) are one good with one price: the map picks the kind. Swaps: **a recipe is available on a map if any one alternative input can be supplied** (e.g. Canned Meat from Cattle, Chickens or Hogs; Pig Iron fuel from Charcoal or Coal) | Generator rule: never place a consumer whose every alternative is missing |
| Feeder ratios | One Small consumer needs about **1–2 Small suppliers** of each main input; heavy-ore mills about 2 (Stamp Mill 2 Copper Mines; Lead line 2 Silver-Lead Mines; the capped gold chain 1 Gold Mine). Others: Sawmill 1.5 Logging Camps; Pig Iron 0.9 Iron Mines and 1.5 Charcoal Kilns (where no coal); Foundry 1.85 Pig Iron lines; Cannery (Slow since the evening of 2026-12-07, under the multi-feed rule) about 2 Cattle Ranches + 2 Hog Farms, or about 3.4 Cattle Ranches alone; Hog Farm (Slow) 0.66 Grain Farm; Textile Mill (Seasonal) about 1.8 Sheep Ranches or 1.2 Fiber Farms; Sheep Ranch (Seasonal) about 2 hay-growing Grain Farms; Chicken Farm 1.6 Grain Farms; Distillery 1.1 Grain Farms; every factory trade under one supplier per input | Place suppliers to these ratios so no chain starves at Small |
| Lines by size | Lines unlock with size (e.g. Smelter: Pig Iron at Small, Copper Ingots at Medium, Lead and Silver at Large; Refinery: Lubricating Oil at Medium, Gasoline at Large; Dairy Cheese line; Cannery Canned Fruit line). Industries and settlements never shrink | For placement and reserved plots |
| Coal and charcoal | Where no Coal Mine is near, a Pig Iron line relies on Charcoal Kilns (Fast band, about 1.5 kilns a line) | Consider at least one fuel route per smelting area |
| Gold (2026-12-07) | Capped chain: Gold Mine about 8 cars a season, Raw Gold 2 cars, Gold Ingots 1 car at Small (richest per car, not the top chain per season). One Gold Mine feeds one gold chain | One gold chain per map is plenty |

## Freight cars and loads

| Item | Detail | Asked of you |
|---|---|---|
| One Coal | Coal is now the only coal good; Rolling Stock's separate fuel-coal rows were removed on 2026-12-07 | – |
| Hogs (your handoff, answered 2026-12-07 evening) | Hog Farm 3 Grain + 1 Water → 1 Hogs, **Slow** band; **Hogs about $139/t** priced on your single-deck 4.3 t load (about $598 a car against Cattle's $578). Cannery back to **Slow** under a new **multi-feed rule** (a consumer whose main input has two or more feeds may run one band faster, supplier target counted per feed). **Tallow from cattle batches only** (hogs gave lard; sheep batches added later that evening, also giving Tallow). User's directions for you: **every stock car can take a middle deck**, put in or taken out while stopped; the **upper deck loads only at a Hog Farm of Medium size or larger** (two-level chute comes with growth) | Write the double-deck option into Rolling Stock and close your Hog decks row |
| New goods to load | **Hogs** (above), **Tallow** (barrels only, as your Tank cars chat decided), **Bone Meal** (sacks; packaged; never with food), **Manure** (loose bulk), **Charcoal** (bulky: about 3.3 t a 15-ton car, used in the model), **Barrels** (about 9 t a car), **Furniture** (cubes out, about 4 t), **Farm Implements** (about 9 t), **Brass Goods** (12 t), **Zinc** (as ore), **Produce** (sacked or crated, about 13 t), **Explosives** (dangerous goods; about 2 cars a season per mine from the transfer stations); **Wool** (bales, about 9 t), **Sheep** (stock cars, about 5 t; double decks apply as for hogs, if you agree), **Fiber** (Cotton or Flax bales, about 10 t), **Cloth** (bolts, boxed, about 8 t), all decided 2026-12-07 evening | Confirm loads and car types; the model's car loads are estimates |
| Vehicles | Stagecoach and Automobile prices now come from the model with a craft factor (about $1,170 and $2,880 each) | Nothing to change in loading |

## Economy and growth

| Item | Detail | Asked of you |
|---|---|---|
| Mail slot (Your idea ✓) | **500 sacks a slot; Village → Town 1, Town → City 2**; fills with mail delivered to the settlement | Add to the settlement slot table in Progression and Economy |
| What towns take | Building supplies: Lumber, Timber, Bricks, Steel Beams, Iron Pipes, Limestone. Food: Canned Meat, Canned Fruit, Milk, Cheese, Eggs, Fruit, Produce (no Flour: skipped). Fuel: Coal, Cordwood, Kerosene; Gasoline late. Store goods: Books, Paper, Soap, Tools, Furniture, Cloth, Farm Implements, Brass Goods, Beer, Whiskey. Vehicles: Stagecoaches, Automobiles | Write into the settlement categories |
| Industry slots and supplies | Mine supplies by size: props at Small, Tools from Medium, **Minecarts at Large at every mine** (plus hoist fuel at Silver-Lead and Gold, Rails at Gold). Slot counts per industry follow the recipe table | Set growth slot counts from the recipes |
| Explosives (2026-12-07, Your idea ✓) | No longer a required supply: an **enhancer in a Blasting slot** at mines, the Limestone Quarry and the Oil Field (+25%, 2 cars a season), still from the transfer stations as you decided, at about $150/t | – |
| Machinery and machine slots (Your idea ✓, 2026-12-07) | Machine Shop: 2 Steel Billet + 2 Pig Iron + 1 Heat → one general machine (about 3 t; Tools supply). A **family machine** is the same recipe plus **one sample good** from the target industry's outputs (e.g. Lumber or Timber for Sawmill Machinery), used up. **Machine slots are per industry: Small → Medium 1 general Machinery; Medium → Large 2 general Machinery + 1 family machine** (replaces 1 slot per output type; already written into Progression and Economy's slot table). Farms keep Farm Implements | How many machines a slot takes, if more than one |
| Second input options | Answered by swaps (see Map and world design) | – |
| Stores | Base 300 t / 350 m³ at Small; your ladder multiplies it; enhancer slots one season of E | – |

## Difficulty dial and settings

| Item | Detail | Asked of you |
|---|---|---|
| Economy pace (Your idea ✓) | **Slow / Medium / Fast**: Medium (default) uses the 15-ton conversion of each recipe; Slow and Fast take, recipe by recipe, the hungriest or lightest of the 10-, 15- and 20-ton conversions | Add to the settings list |
| Pre-stocked Coal | 1.4 t (one Bell's Gap tender) across the hub and generated coaling towers; slider stays | – |

## Passengers and mail

| Item | Detail | Asked of you |
|---|---|---|
| Fares | $20 base; one multiplier per car: named and open observation ×1.5, **all parlors ×2.5** ($50; Your idea ✓). A coach pays about $660–960 a trip; big parlors about $2,300–2,400; small parlors $1,200 | Passenger pacing (how many a town makes) |
| Mail | $6 a sack (35 kg); mail cars about $720–880 | Mail pacing by settlement size |
| Passenger weight | 68 kg average adult; baggage in baggage cars | – |

## Mechanics, Loading equipment and Engines and tenders

| Item | Detail |
|---|---|
| One Coal | Coal Mine: one loading track with two chutes (replaces the two-track tipple); steam cranes and pumps run on Coal; coaling towers hold Coal. Mechanics says Coal throughout (2026-12-07) |
| Engine coal draw | Checked: station draw (2.86× tenders, 3.23× bunkers) puts a K-36 at about 1.3 t an hour of play at typical pace, against the D&SNG's real six tons a round trip (about a ton an hour); full steam matches the C&TS Cumbres climb (2–3 t in about an hour). Engines take under 1% of a Coal Mine's output |
| Stores | Mechanics' "20 old L-car loads" store rule is marked superseded in place: 300 t / 350 m³ at Small |
| Hog loading (Loading equipment, 2026-12-07 evening) | Hogs load at **2 s a head or slower** (they were hard to drive): about 84 s a single-deck car of 42 head, about 2 min 50 s double-decked, against about 24 s for 12 cattle |

## Equipment prices against the new goods prices (for Freight cars and Engines and tenders)

The user will have these chats check car and engine prices. Rough figures (full load at the 15-ton class; train = yardstick goods, 0.7 × 0.62 of the 2% benchmark):

| Equipment | Price | One load or train pays | Loads to repay |
|---|---|---|---|
| Flat 15 | $365 | Lumber ~$200 · Steel Beams ~$1,240 · Copper Sheets ~$2,200 | 1.8 · 0.3 · 0.2 |
| Gondola high 15 | $485 | Iron Ore ~$140 · Coal ~$210 · Pig Iron ~$790 | 3.4 · 2.3 · 0.6 |
| Box 15 | $510 | Grain ~$290 · Books ~$850 · Canned Meat ~$1,620 | 1.8 · 0.6 · 0.3 |
| Reefer 15 | $1,200 | Milk ~$630 · Cheese ~$3,600 | 1.9 · 0.3 |
| Coach, large | $3,000 | 48 passengers ~$960 | ~3 |
| Starter engine | $5,000–6,650 | starter train (30–55 t) of Logs or Lumber ~$300–950 | ~6–20 |
| K-36 | $28,600 | ~227 t: Coal ~$4,800 · Canned Meat ~$27,000 · Copper Sheets ~$41,500 | 6 · ~1 · <1 |
| Uintah | $35,950 | ~279 t of Copper Sheets ~$51,000 | <1 |

Early game looks right; late-game equipment repays in about one train, because car prices still use the old per-tonne rates and engine prices predate the goods rework. Money sinks (repair prices in Wear and damage, the parked running-costs idea) are the other lever.

**Freight cars and loads answer (2026-12-07): car prices kept as they are** (user; Decision Log). Cars of valuable goods repay in under one load; cars built for cheap bulk now repay more slowly (Gondola high 25 about 4.6 loads of Iron Ore, Box 25 about 2.5 of Grain, Reefer 20 about 2.9 of Beer). Accepted: bulk is meant to be cheap and moves in long trains, and the big bulk cars fill by volume first (about 1.4–2.2 t of load per tonne of car at every size), so a bigger car buys fewer cars per train rather than more tonnes.

## Progression

| Item | Detail |
|---|---|
| Fuel deliveries | Coal at coaling towers now pays $21/t (Cordwood $10 at Woodsheds). XP and industry points for fuel deliveries stay yours |

## Brainstorm handoff answers (Production and prices section)

| Brainstorm item | Answer |
|---|---|
| Industry growth baseline | Small uses the new tonne figures; your ladder multiplies rate and stores |
| Second input options | Swaps, with the availability rule above |
| Machinery good | Exists (Machine Shop), with family machines and per-industry machine slots (2026-12-07) |
| What towns take | Listed under Economy and growth |

---

## Status

| Chat | Status |
|---|---|
| Map and world design | Open |
| Freight cars and loads | **Done** (2026-12-11): car prices checked and kept (2026-12-07); hog and sheep decks and loads, and the new goods' loads and car types, written in Rolling Stock and Mechanics E2; load rechecks for you (Sheep, Barrels, Manure's price) in the Pending log, "Handed on by the Freight cars chat" |
| Economy and growth | Open |
| Difficulty dial and settings | Open (not started) |
| Passengers and mail | Open (not started) |
| Mechanics / Loading equipment / Engines and tenders | For awareness. Loading equipment: hog loading answered 2026-12-11 (groups of up to 6 per ramp, 10–14 s a group to load, 2 s a group to unload; Loading, unloading and payment, E2b) |
| Progression | For awareness |

## Reply from the Map and world design chat (2026-12-13)

Section "Map and world design", row "Feeder ratios" ("Place suppliers to these ratios so no chain starves at Small"): **the user decided the ratios are not a placement rule** ([[03-Content/Level and Content Design|Level and Content Design]], "Map generator"; Decision Log, 2026-12-13). The generator places one supplier for each input, and for now one of each industry; the ratios set input and output rates only, so an industry that needs two suppliers for full output runs below it with one. The swap rule (never place a consumer whose every alternative is missing) and the other rows are still to be taken up with the generator's rules.
