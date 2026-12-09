---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Cargo Values

Part of [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Prices from inputs (decided 2026-12-07; values for playtesting)
Decided in the Production and prices chat. **Supersedes the tier ladder in [[#Cargo values]] below, kept as the rollback reference.** Recipes: [[Game Projects/Railroad Game/03-Content/Goods and Production#Production and prices rework (decided 2026-12-07; values for playtesting)|Goods and Production]]. Model: `06-Production/Working Record/Scripts/prices/v10.py`.

### How a price is set
- **Raw anchors: $10 a tonne** for Logs, Cordwood, Water, Seeds and Limestone: the only fixed goods prices, apart from **Explosives (about $150/t)**, which come only from the transfer stations. **Passengers and Mail** are raw goods the settlement produces (Your idea ✓): **$20 base fare** and **$6 a sack**.
- **Ground goods** (mines, the Oil Field): $10 + their supplies ÷ 10.
- **Input-derived cost:** 1.25 × the value of the inputs (materials, fuel and supplies), split between co-products by value shares.
- **Value curve:** price = 10 × (cost × group factor ÷ 10)^0.7. **Group factors** (Barger's value added by group, normalised so Mines = 1; Your idea ✓ to tune by group): Mines 1, Forests 1.18, Agriculture 1.51, Manufactures 1.88, Animals 2.27.
- **Bulk factor (Your idea ✓):** × (12 ÷ the good's load in a 15-ton car)^0.5, never below 1, so light or bulky goods pay fairly per car.
- **Freshness:** Milk, Eggs and Fruit × 1.25.
- **Precious factor (Your idea ✓):** after the curve, the gold chain × 2 (Gold Ore, Raw Gold, Gold Ingots) and Silver × 2. **Silver exception (Your idea ✓; reasons in the Recipe Rework Draft, section 17):** Lead is priced from the lead-line split with Silver counted at half its value share; Silver from its full share × 2. Silver only.
- **Craft factor (Your idea ✓):** Stagecoach and Automobile × 10 after the curve (their value is craftsmanship, not material).
- **Warning bands (checks, not rules):** step-up over the dearest input 1.25–2.5 a tonne (before the bulk factor) and over the dearest input per car; recovery 0.8–1.2 inside a group, up to 2.0 for first steps off the raw anchors and group-crossing steps. Identity: step-up over the average input = recovery × tonnes in per tonne out. Known exceptions: Soap (about 1.02 × Tallow, accepted), Brass Goods (1.21), Barrels and Furniture (light, bulky), animal and fibre goods (tonnes of feed and water in).
- **Fuel stops pay the fuel's market price:** Cordwood $10 at Woodsheds, **Coal $21 at coaling stations** (coal there only goes into tenders). Water from towers stays $0.
- **Towns pay full price** for valid town goods (Progression and Economy).

### Price table ($ a tonne; Small-size model, 2026-12-07)
| Group | Goods |
|---|---|
| Raw | Logs, Cordwood, Water, Seeds, Limestone 10 |
| Off-map | Explosives about 150 (transfer stations only; no inputs on the map, so set by hand, 2026-12-07) |
| Mines | Iron, Copper, Silver-Lead Ore, Zinc 11 · Coal 21 · Crude Oil 28 · Gold Ore 77 · Raw Copper 61 · Raw Gold 303 |
| Forests | Lumber, Timber 17 · Paper 30 · Charcoal 58 |
| Iron and steel | Pig Iron 61 · Steel Billet, Steel Beams 103 · Tools 125 · Iron Pipes 80 · Rails 131 · Minecarts 97 · Machinery 131 |
| Copper, lead, silver, gold | Copper Ingots 154 · Copper Sheets 183 · Lead 65 · Silver 267 · Gold Ingots 910 (about $10,900 a 12 t express car) |
| Refinery | Kerosene 57 · Gasoline 58 · Lubricating Oil 120 |
| Farm | Grain 22 · Hay Bales 21 · Produce 25 · Fruit 32 · Hops 37 · Fibre 86 (Cotton or Flax; 2026-12-07) |
| Livestock and dairy | Cattle 107 · Hogs 139 (2026-12-07; was 170) · Chickens 102 · Eggs 163 · Milk 63 · Cheese 269 · Wool 72 · Sheep 60 (2026-12-07) |
| Food works | Canned Meat 120 · Canned Fruit 42 · Bone Meal 52 · Tallow 61 · Beer 31 · Whiskey 59 · Soap 63 |
| Factory trades | Books 63 · Bricks 19 · Barrels 46 · Furniture 71 · Farm Implements 145 · Brass Goods 187 · Cloth 146 (2026-12-07) · **Stagecoach about $1,170 each** · **Automobile about $2,880 each** |

### Passengers and mail
- **Base fare $20 a passenger** (was $10); one multiplier per car: named cars × 1.5 ($30), open observation × 1.5, **all parlors × 2.5 ($50; Your idea ✓)**. A coach (33–48 seats) pays about $660–960 a trip; big parlors (46–48) about $2,300–2,400; small parlors (24) $1,200 (parlors carry the luxury passengers a city step needs).
- **Mail $6 a sack** (35 kg; about $171 a tonne): coach-baggage rooms (86–99 sacks) about $520–590, mail cars (120–146) about $720–880.
- **Passenger weight 68 kg (150 lb)** average adult; baggage rides in baggage cars.

## Cargo values
> **Superseded 2026-12-07** by [[#Prices from inputs (decided 2026-12-07; values for playtesting)]]: the tiers, fixed vehicle prices and $10 passengers below are kept as the rollback reference.
**Decided:**
- **Floor:** raw goods that need no inputs (Logs, Cordwood, Water, Seeds).
- **Ceiling:** Gold Ingots, the most involved chain, at **$8,200** per unit.
- Avoid an early explosion of wealth; long chains are worth a lot.
- **Prices are set per tier (decided 2026-11-28, recipe scoring; replaces the middle path):** each good gets a score from its recipe, **score = chain depth + log₂(raw units) + type bonus − 0.25 × uses** (uses capped at 4). Goods go into tiers in score order, **at most 4 per tier**; overflow moves up a tier in score order. Coal ends up 3× Cordwood.
  - **Chain depth:** steps from a raw good (Logs, Cordwood, Water, Seeds). Mine and Oil Field outputs (Coal, ores, Crude Oil) count as raw, depth 0.
  - **Raw units:** all raw units behind one unit of the good, followed back through the whole chain. Outputs made together (Sawmill, Grain Farm, Dairy, Chicken Farm) split the inputs.
  - **Type bonus:** **+2 for perishable food (Fruit, Eggs, Milk, Cheese; decided 2026-12-02)**, +1 for livestock, refined fuel and finished goods; 0 for bulk raw goods, industrial materials, construction and processed goods, and shelf-stable food and drink.
  - **Uses:** how many recipes take the good as an input. Widely used means a cheap staple.
  - **Ties are broken by rule (decided 2026-12-02):** the slower-produced good ranks higher; if still tied, the later unlock ranks higher. Tier 0 and the fixed prices are untouched.
- **Base trade table is fixed:** later additions (e.g. DLC production chains) are priced the same way but **independently**, without moving existing goods; skewed tier counts from added content are fine.
- **Stagecoach** (replaced Wagon), valued like a standard Concord coach (about $1,000–1,500 historically). A mid-game end product (it needs iron), so it must be worthwhile to ship. **Price: $1,200.**
- **Automobile** is boosted to reflect the more expensive models, as a late-game end product. It must **not rival gold**: gold stays the end-all chain. **Price: $2,800** (in line with pricier cars such as Ford's Model K).
- **Gold dwarfing everything is intentional:** it's the most involved chain and only reachable in the late game.
- **Tier prices (ladder B; refine after playtesting):** even steps from tier 1 ($30) to tier 9 ($250); tier 0 and the fixed-price goods are unchanged. Passengers use a single value for now.
- **Per-tonne pricing (decided 2026-11-28):** tier prices are **per tonne**; a good's unit price = tier price × its lot weight. Goods counted by the item (Minecarts, Cattle, Chickens) and tier 0 goods keep a per-unit price.

| Tier  | Price (per t) | Goods |
| ----- | ----- | ----- |
| 0 | $10 per unit | Logs, Cordwood, Water, Seeds, Passengers, Mail |
| 1 | $30 | Coal, Iron Ore, Lumber, Timber |
| 2 | $39 | Crude Oil, Copper Ore, Grain, Hay Bales |
| 3 | $51 | Pig Iron, Paper, Iron Pipes, Hops |
| 4 | $66 | Chickens, Steel Billet, Steel Beams, Fruit |
| 5 | $87 | Eggs, Minecarts, Cattle, Rails |
| 6 | $113 | Beer, Tools, Milk, Books |
| 7 | $147 | Canned Meat, Kerosene, Raw Copper, Cheese |
| 8 | $192 | Copper Ingots |
| 9 | $250 | Copper Sheets |
| Fixed | $1,200 / $2,800 | Stagecoach / Automobile |
| Fixed | $820 / $3,900 / $8,200 | Gold Ore / Raw Gold / Gold Ingots |

**Price changes of 2026-12-02** (the +2 perishable bonus, the tie-break rule and the rescoring after the Foundry and Dairy recipe changes): Fruit $51 → $66; Milk $87 → $113; Cheese $87 → $147; Hops $66 → $51; Cattle $113 → $87; Rails $113 → $87; Books $147 → $113. Eggs ($87) and Steel Beams ($66) stay.

**Scores (recalculated 2026-12-03 for the recipes and rules of 2026-12-02):** the Foundry now takes 4 Pig Iron (13 raw units a batch, 6.5 per output), which raises Steel Billet, Steel Beams, Tools, Rails and the copper chain; the Dairy batch (12 raw units for 2 Milk + 1 Cheese) gives 4 per unit; perishable food carries +2. Milk and Cheese tie at 6.0 and the tie-break puts Cheese (slower) above Milk. The recalculation reproduces every tier in the table above.

| Good | Depth | Raw units | Type bonus | Uses | Score | Tier |
|---|---|---|---|---|---|---|
| Coal | 0 | 1 | 0 | 4+ | −1.0 | 1 |
| Lumber | 1 | 0.5 | 0 | 4+ | −1.0 | 1 |
| Timber | 1 | 0.5 | 0 | 4 | −1.0 | 1 |
| Iron Ore | 0 | 1 | 0 | 1 | −0.2 | 1 |
| Crude Oil | 0 | 1 | 0 | 1 | −0.2 | 2 |
| Copper Ore | 0 | 1 | 0 | 1 | −0.2 | 2 |
| Grain | 1 | 1 | 0 | 4 | 0.0 | 2 |
| Hay Bales | 1 | 1 | 0 | 2 | 0.5 | 2 |
| Pig Iron | 1 | 3 | 0 | 4+ | 1.6 | 3 |
| Paper | 1 | 2 | 0 | 1 | 1.8 | 3 |
| Fruit | 1 | 2 | +2 | 0 | 4.00 | 4 |
| Iron Pipes | 2 | 4 | 0 | 3 | 3.25 | 3 |
| Hops | 2 | 2.5 | 0 | 1 | 3.07 | 3 |
| Chickens | 2 | 1.5 | +1 | 1 | 3.3 | 4 |
| Eggs | 2 | 1.5 | +2 | 0 | 4.58 | 5 |
| Steel Billet | 2 | 6.5 | 0 | 3 | 3.95 | 4 |
| Minecarts | 2 | 4 | +1 | 2 | 4.5 | 5 |
| Steel Beams | 2 | 6.5 | 0 | 1 | 4.45 | 4 |
| Milk | 2 | 4 | +2 | 0 | 6.00 | 6 |
| Cheese | 2 | 4 | +2 | 0 | 6.00 | 7 |
| Cattle | 2 | 6 | +1 | 2 | 5.08 | 5 |
| Rails | 3 | 7 | 0 | 1 | 5.56 | 5 |
| Beer | 3 | 6.5 | 0 | 0 | 5.7 | 6 |
| Tools | 3 | 7 | +1 | 4 | 5.81 | 6 |
| Books | 2 | 7.5 | +1 | 0 | 5.91 | 6 |
| Canned Meat | 3 | 10 | 0 | 0 | 6.3 | 7 |
| Kerosene | 3 | 6 | +1 | 1 | 6.3 | 7 |
| Raw Copper | 3 | 11.5 | 0 | 1 | 6.27 | 7 |
| Copper Ingots | 4 | 24 | 0 | 1 | 8.33 | 8 |
| Copper Sheets | 5 | 49 | +1 | 1 | 11.36 | 9 |
