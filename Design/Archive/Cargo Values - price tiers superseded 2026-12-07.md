---
type: archive
status: superseded
stage: production
solo-essential: false
tags: [gdd/content, gdd/archive]
created: 2026-12-09
---

# Cargo Values – price tiers (superseded 2026-12-07)

**Not current.** Moved here from `03-Content/Cargo Values.md` on 2026-12-09 (vault audit, decision 2; Working Record/Decisions.md). Prices now come from inputs: [[03-Content/Cargo Values|Cargo Values]]. The text below is unchanged.

## Cargo values
> **Superseded 2026-12-07** by [[03-Content/Cargo Values#Prices from inputs (decided 2026-12-07; values for playtesting)|Cargo Values, "Prices from inputs"]]: the tiers, fixed vehicle prices and $10 passengers below are kept as the rollback reference.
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
