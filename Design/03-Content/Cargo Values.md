---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Cargo Values

Part of [[03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Prices from inputs (decided 2026-12-07; values for playtesting)
Decided in the Production and prices chat. **Supersedes the old tier ladder** (moved to the vault's root Archive folder, 2026-12-09). Recipes: [[03-Content/Goods and Production#Production and prices rework (decided 2026-12-07; values for playtesting)|Goods and Production]]. Model: `06-Production/Working Record/Scripts/prices/v10.py`.

### How a price is set
- **Raw anchors: $10 a tonne** for Logs, Cordwood, Water, Seeds and Limestone: the only fixed goods prices, apart from **Explosives (about $150/t)**, which come only from the transfer stations. **Passengers and Mail** are raw goods the settlement produces (Your idea ✓): **$20 base fare** and **$6 a sack**.
- **Ground goods** (mines, the Oil Field): $10 + their supplies ÷ 10.
- **Input-derived cost:** 1.25 × the value of the inputs (materials, fuel and supplies), split between co-products by value shares.
- **Value curve:** price = 10 × (cost × group factor ÷ 10)^0.7. **Group factors** (Barger's value added by group, normalized so Mines = 1; Your idea ✓ to tune by group): Mines 1, Forests 1.18, Agriculture 1.51, Manufactures 1.88, Animals 2.27.
- **Bulk factor (Your idea ✓):** × (12 ÷ the good's load in a 15-ton car)^0.5, never below 1, so light or bulky goods pay fairly per car.
- **Freshness:** Milk, Eggs and Fruit × 1.25.
- **Precious factor (Your idea ✓):** after the curve, the gold chain × 2 (Gold Ore, Raw Gold, Gold Ingots) and Silver × 2. **Silver exception (Your idea ✓; reasons in the Recipe Rework Draft, section 17):** Lead is priced from the lead-line split with Silver counted at half its value share; Silver from its full share × 2. Silver only.
- **Craft factor (Your idea ✓):** Stagecoach and Automobile × 10 after the curve (their value is craftsmanship, not material).
- **Warning bands (checks, not rules):** step-up over the dearest input 1.25–2.5 a tonne (before the bulk factor) and over the dearest input per car; recovery 0.8–1.2 inside a group, up to 2.0 for first steps off the raw anchors and group-crossing steps. Identity: step-up over the average input = recovery × tonnes in per tonne out. Known exceptions: Soap (about 1.02 × Tallow, accepted), Brass Goods (1.21), Barrels and Furniture (light, bulky), animal and fiber goods (tonnes of feed and water in).
- **Fuel stops pay the fuel's market price:** Cordwood $10 at Woodsheds, **Coal $21 at coaling towers** (coal there only goes into tenders). Water from towers stays $0.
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
| Farm | Grain 22 · Hay Bales 21 · Produce 25 · Fruit 32 · Hops 37 · Fiber 86 (Cotton or Flax; 2026-12-07) |
| Livestock and dairy | Cattle 107 · Hogs 139 (2026-12-07; was 170) · Chickens 102 · Eggs 163 · Milk 63 · Cheese 269 · Wool 72 · Sheep 60 (2026-12-07) |
| Food works | Canned Meat 120 · Canned Fruit 42 · Bone Meal 52 · Tallow 61 · Beer 31 · Whiskey 59 · Soap 63 |
| Factory trades | Books 63 · Bricks 19 · Barrels 46 · Furniture 71 · Farm Implements 145 · Brass Goods 187 · Cloth 146 (2026-12-07) · **Stagecoach about $1,170 each** · **Automobile about $2,880 each** |

### Passengers and mail
- **Base fare $20 a passenger** (was $10); one multiplier per car: named cars × 1.5 ($30), open observation by scenic areas passed (nothing until one, then × 1.5 / × 2.25 / × 3 after one / two / three; 2026-12-09, Progression and Economy, "Payment"), **all parlors × 2.5 ($50; Your idea ✓)**. A coach (33–48 seats) pays about $660–960 a trip; big parlors (46–48) about $2,300–2,400; small parlors (24) $1,200 (parlors carry the luxury passengers a city step needs).
- **Mail $6 a sack** (35 kg; about $171 a tonne): coach-baggage rooms (86–99 sacks) about $520–590, mail cars (120–146) about $720–880.
- **Passenger weight 68 kg (150 lb)** average adult; baggage rides in baggage cars.

## Cargo values (old price tiers)
> The tier ladder, fixed vehicle prices and $10 passengers that this section held until 2026-12-07 were moved on 2026-12-09 to `Archive/Cargo Values - price tiers superseded 2026-12-07.md` in the vault's root Archive folder, which is not read unless the user asks.
