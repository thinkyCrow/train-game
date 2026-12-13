---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/economy]
created: 2026-12-06
---

# Recipe Rework Draft

**Working draft (Production and prices chat, 2026-12-06). Nothing here is decided.** It applies the agreed directions in the Pending log ("Production and prices: agreed directions") to every industry: families, lines by size, input kinds, swaps and classes. Amounts are **placeholders** unless marked *sourced*; they are written in **car units at the 15-ton class** where a draft exists, otherwise as today's counts. Next pass: source the amounts chain by chain (iron and steel first) and run each through the price model (Scripts/prices).

**Key.** Input kinds: **M** material, **F** fuel, **S** supply (1 t lasts N t of output), **m** minor ingredient (handled like a supply). `A / B` = swap (either input works). *Class* = several kinds sharing one price and store. Sizes: **S** small, **M** medium, **L** large; lines unlock with size (lines listed under M or L arrive with that size).

## 1. Raw producers (no inputs; the beginner routes on every map)

| Industry | S | M | L | Notes |
|---|---|---|---|---|
| Logging Camp | Logs, Cordwood | | | Anchors $10/t |
| Pumping Station | Water | | | Anchor $10/t |
| Seed House | Seeds | | | Anchor $10/t |
| Limestone Quarry *(new)* | Limestone | | | Raw producer (user, 2026-12-06) |
| Brickyard *(new; town growth)* | Bricks | | | Clay dug on site; takes kiln fuel Coal / Cordwood (F) (user, 2026-12-06) |

## 2. Mines (shared supply set that grows with size)

Ground outputs are anchored at $10/t + supplies spread over N t (N = 10 working value). **Supplies by size (user, 2026-12-06):** S props only (the mine brought its own tools to start); M + Tools; L + Explosives (last, since nothing on the map makes them), and Minecarts with hoist fuel for deep mines. A missing supply only holds a mine at its size; it never stops it (see section 9).

| Industry | Output | S supplies | M adds | L adds |
|---|---|---|---|---|
| Iron Mine | Iron Ore | Timber / Logs (props) | Tools | Explosives |
| Copper Mine | Copper Ore | Timber / Logs | Tools | Explosives |
| Silver-Lead Mine *(new)* | Silver-Lead Ore | Timber / Logs | Tools | Explosives, Minecarts, hoist fuel Coal / Cordwood |
| Coal Mine | Coal (one good since 2026-12-06: Fuel Coal merged, section 19) | Timber / Logs | Tools | Explosives, Minecarts (Cattle removed) |
| Gold Mine | Gold Ore (own anchor, later) | Timber / Logs | Tools | Explosives, Minecarts, Rails, hoist fuel Coal / Cordwood |
| Zinc Mine *(later)* | Zinc Ore | Timber / Logs | Tools | Explosives |
| Oil Field (drilling, not a mine) | Crude Oil | Iron Pipes (casing), derrick Timber **/ Steel Beams** | Tools | boiler fuel Coal / Cordwood / Crude |

Derricks were wooden through most of the period; steel derricks were appearing by the late 1920s at 50% or more above a wooden one's cost (Bakersfield photo caption, 1927) and took over from the 1930s. So Timber, with Steel Beams as a late-era swap.

## 3. Mill (stamping and concentrating)

| Line | Size | Inputs | Draft amounts |
|---|---|---|---|
| Raw Copper | S | Copper Ore (M) + Water (M) + boiler fuel: any (F; section 20); Tools as the wear-parts supply (stamp shoes and dies; was Steel Billet, user 2026-12-06) | *Sourced draft:* 4 cars Ore + 1 Water + 1 fuel → 1 car Raw Copper = **13 Ore + 3 Water + 3 fuel → 3 Raw Copper** |
| Raw Gold | M | Gold Ore + Water + fuel; plates Copper Sheets **/ Zinc** (S: amalgamation or cyanide, from 1889) | Placeholder: 4 Gold Ore + 1 Coal + 2 Water → 1 (today's, Copper Sheets now a supply) |
| Lead concentrate | L (open) | Silver-Lead Ore + Water + fuel | Only if silver-lead ore goes through a mill first; otherwise straight to the Smelter |

Map rule on file: stamp mills sit by substantial flowing water.

## 4. Smelter (one industry, up to five lines)

| Line | Size | Inputs | Draft amounts |
|---|---|---|---|
| Pig Iron | S | Iron Ore (M) + fuel Charcoal / Coal (F; Cordwood dropped 2026-12-06, section 20) + Limestone (flux) | Placeholder: 2 Ore + 1 Cordwood → 1 (today's). To source: ore, charcoal and limestone per ton |
| Copper Ingots | M | Raw Copper (M) + Coal (F) + flux **Iron Ore / Limestone** | *Sourced draft:* 3 cars Raw + 1 Coal → 2 cars Ingots = **3 Raw + 1 Coal → 2 Ingots**; flux amount to source |
| Lead + Silver *(new)* | L | Silver-Lead Ore + Coal (F) + Limestone (flux); Zinc (S, desilverizing) | To source. Lead the fast co-product, Silver the slow one (secure express) |
| Gold Ingots | L (or wherever Raw Gold exists) | Raw Gold + Coal | Placeholder: 2 Raw Gold + 1 Coal → 1 (today's) |

Coke skipped. Charcoal comes from the Charcoal Kiln (section 6).

## 5. Foundry and Metalworks (metal goods)

| Industry | S | M | L |
|---|---|---|---|
| Foundry | Steel Billet + Steel Beams (co-products) | + Minecarts | (+ castings for the Machine Shop, open) |
| Metalworks | Iron Pipes | + Tools, Rails | + Copper Sheets |

| Line | Inputs | Draft amounts |
|---|---|---|
| Steel Billet + Beams | Pig Iron (M) + Coal (F; remelting the pig and reheating for rolling) | Placeholder 4 Pig Iron + 1 Coal → 1 + 1 is too harsh: Bessemer steel took about 1.1–1.15 t of pig per tonne. Coal stays (user, 2026-12-06: the metal has to be hot to be worked) |
| Minecarts | Lumber + Pig Iron | 2 Lumber + 1 Pig Iron → 1 (today's) |
| Iron Pipes | Pig Iron + Coal | 1 + 1 → 1 (today's) |
| Tools | Steel Billet (M); Lumber handles (m) | Today 1 + 1 → 1; Lumber to become minor |
| Rails | Steel Billet (M) + Timber (the ties) | Kept as today (user, 2026-12-06: Timber stands for the ties) |
| Copper Sheets | Copper Ingots + Coal | *Sourced draft:* **4 Ingots + 1 Coal → 4 Sheets** (rolling loses little) |

## 6. Forest products

| Industry | S | M | L | Inputs and draft |
|---|---|---|---|---|
| Sawmill | Lumber + Timber | | | Logs → Lumber + Timber. Placeholder 3 Logs → 1 + 1 t; real lumber yield to source |
| Paper Mill | Paper | | | Cordwood **/ rags / straw (Hay)** (M) + Water. Placeholder 2 Cordwood → 1; the model's band suggests about 3 t of wood per tonne; to source |
| Printing House | Books | | | Paper (M); Pig Iron (type) and Lumber as supplies |
| Charcoal Kiln *(new)* | Charcoal | | | Cordwood → Charcoal (roughly a third of the wood's weight; to source) |

## 7. Farms and ranches

**Crop farms** (Seeds + Water; Fertilizer as an optional booster: small flat rise in output while supplied, loop gain kept under 1)

| Industry | S | M | L | Notes |
|---|---|---|---|---|
| Grain Farm | Grain (*class*: wheat, barley, oats, corn, rye; the map picks the kind) + Hay Bales (*class*: alfalfa, timothy, prairie) | | | Today 1 Seeds + 1 Water → 1 + 1; far too light against the price bands |
| Orchard | Fruit (*class*: apples, peaches, cherries, pears) | | | Seeds as a supply (trees), Water |
| Hop Farm | Hops | | | Seeds + Water; Lumber poles as a supply |
| Produce Farm *(later)* | Produce (*class*: potatoes, beans) | | | Town food; Cannery input |
| Cotton Farm *(later)* | Cotton | | | Textile Mill input |

**Ranches** (feed + Water). Feed swaps: Hay / beet pulp / bran (later goods); hog feed Grain / whey.

| Industry | S | M | L | Notes |
|---|---|---|---|---|
| Cattle Ranch | Cattle | | | Hay + Grain + Water; amounts to source (feed per head) |
| Dairy Farm | Milk | + Cheese | + whey (for Hogs) | Today 6 Hay + 2 Grain + 4 Water → 2 Milk + 1 Cheese |
| Chicken Farm | Eggs (fast) | + Chickens (slow) | | Grain + Water; feed far too light today. Target: Chickens near Cattle per tonne (Canned Meat balance), Eggs about 1.6× Chickens (historic) |
| Hog Farm *(new)* | Hogs | | | Grain / whey + Water |
| Sheep Ranch *(new)* | Wool (fast) | + Sheep (slow) | | Hay + Water |

## 8. Food works and Factory trades

| Industry | S | M | L | Inputs and draft |
|---|---|---|---|---|
| Cannery (renamed Meat Packing Plant; Canned Fruit was already the user's idea) | Canned Meat | + Canned Fruit | + Fertilizer (bone meal co-product) | Meat: Cattle / Chickens / Hogs / Sheep + Water; cans Pig Iron / Steel Billet (S). *Sourced draft:* **11 Cattle (one Stock 10 load) or 5 coop racks + 1 Water → 3 lots (2.25 t)**. Fruit: Fruit + Water, cans (S) |
| Brewery | Beer | | | Grain *class* + Water (M); Hops (m) |
| Distillery *(new)* | Whiskey (spirits) | | | Grain / Potatoes / Fruit + Water + fuel |
| ~~Flour Mill~~ *(dropped 2026-12-07: user skips flour and flour mills)* | | | | |
| Refinery | Kerosene | + Lubricating Oil | + Gasoline | Crude Oil **/ Coal** (coal oil) (M) + fuel Coal / Cordwood (F); Iron Pipes (S) |

**Factory** (generic type; the map spawns a named trade; each good keeps its own price; Tools as a supply throughout)

| Trade | Output | Inputs | Status |
|---|---|---|---|
| Machine Shop | Machinery | Steel Billet + Pig Iron (castings) + fuel | **Needed for 1.0** (industry growth deliveries); amounts to set |
| Coach Works | Stagecoach | Lumber + Timber + Pig Iron (iron bands, fittings and tires); Leather later | Existing. Concord coaches: white oak, ash and basswood braced with iron bands, iron fittings, leather and canvas; no copper |
| Automobile Works | Automobile | Steel Beams (frame) + Copper Sheets (radiator and brass fittings) + Pig Iron | Existing; Kerosene as a material proposed out. Copper and brass radiators were in every car from the start; the "Brass Era" (to 1915) is named for brass lamps and radiators |
| Cooperage | Barrels | Lumber + Pig Iron (hoops) | Later; barrels could become the supply for Beer, Whiskey, Raw Copper and oil barrels |
| Implement Works | Farm Implements | Steel Billet + Lumber | Later; farm growth takes Machinery / Farm Implements |
| Furniture Works | Furniture | Lumber | Later; towns |
| Textile Mill | Cloth | Wool / Cotton | Later |
| Brass Works | Brass | Copper Ingots + Zinc | Later |

**Interchange:** Explosives (the only interchange good; a Powder Works only if one can be made to fit).

## 9. Bootstrapping check (found while drafting)

The shared mine supply set creates loops if every size needs it: **Iron Mine → Tools → Steel Billet → Pig Iron → Iron Ore**, and **Coal Mine → Tools → Steel Billet → Foundry Coal**. Fix: supplies grow with size, so small mines need only props; Tools arrive at medium size (the mine brought its own to start) and Explosives last. Pre-stocked supplies or the off-map trickle (Economy and growth) would also break the loops. Minecarts (Lumber + Pig Iron on Cordwood) stay safe for the Coal Mine.

## 10. Still to source, in order

1. Iron and steel: ore, charcoal (or cordwood) and limestone per ton of pig iron; pig per ton of Bessemer steel and whether converting used fuel; rolling losses for billet, beams, rails, pipe; charcoal yield per cord.
2. Ranches and feed: feed per head of cattle, per tonne of hogs and sheep, per dozen eggs and per pound of chicken; milk per pound of cheese; bone share of carcasses (Canned Meat).
3. Mines: props, explosives and tool use per ton of ore; silver-lead smelting yields and flux; gold mill yields.
4. Food works and Factory trades: malt and hops per barrel of beer; grain per gallon of whiskey; lumber yield of logs; wood per ton of paper; Machinery inputs.

## 11. Fuel: Coal against Cordwood (proposed 2026-12-06, not agreed)

The user wants Coal kept relevant, since Cordwood can be had in quantity almost anywhere. Proposal:

1. **Energy-equivalent swaps.** From the vault's values (coal 30 MJ/kg, firewood 14.5 MJ/kg), **1 t of Coal ≈ 2 t of Cordwood**. Wherever fuel is a swap, Cordwood comes in twice the tonnage. Both load about 10 t to a 15-ton-class car, so a wood-fired industry needs about twice the cars of fuel. This also answers the pending Kerosene fuel ratio.
2. **Heat tiers.** High, steady heat takes **Coal only**: Foundry steel, copper smelting and ingots, rolling (Rails, Copper Sheets, Iron Pipes), gold refining, lead smelting. Boilers and kilns take **Coal / Cordwood**: Stamp Mill, Refinery, Distillery, Brickyard, hoists. Pig Iron takes **Charcoal / Cordwood** (period charcoal iron; Cordwood again in larger amounts).
3. Option if still needed: an industry fired with Cordwood runs a little slower (period wood-fired furnaces were slower).

## 12. Iron and steel: sourced draft (2026-12-06, not agreed)

Sources: Midland Furnace, Missouri, blast ending October 1882: 87.03 bushels of charcoal per ton of iron (2,268 lb), ore yielding 57.42% iron (Journal of the US Association of Charcoal Iron Workers); charcoal about 20–21 lb a bushel; Hopewell Furnace: about 1,100 bushels from a 30-cord hearth (NPS), retorts 60–70 bushels a cord; acid Bessemer rail plants made 86–88 t of ingots per 100 t of metal charged; a 1918 steel-works study assumed 80% finished product per ton of ingot; cupola remelting about 1 lb of coke to 7–10 lb of metal. Estimates still to source: limestone per ton of pig (0.4–0.5 t used); reheating coal for rolling; charcoal's car load (about 3.3 t in a 15-ton high gondola at 0.21 t/m³; it was a very bulky load).

| Industry | Whole-tonne batch | Per tonne of output | Notes |
|---|---|---|---|
| Charcoal Kiln | 10 Cordwood → 3 Charcoal | 3.3 t wood | About 45 bushels a cord |
| Smelter: Pig Iron | 7 Iron Ore + 3 Charcoal **/ 10 Cordwood** + 2 Limestone → 4 Pig Iron | 1.75 ore, 0.75 charcoal (or 2.5 wood), 0.5 limestone | Charcoal and Cordwood paths take about the same cars (charcoal is bulky) |
| Foundry: Steel Billet + Beams | 3 Pig Iron + 1 Coal → 1 Billet + 1 Beams | 1.5 pig, 0.5 coal | Was 4 + 1 → 1 + 1 |
| Metalworks: Tools | 10 Billet + 2 Coal → 10 Tools; Lumber handles as a minor (1 per 10) | 1.0 billet, 0.2 coal | Forging heat |
| Metalworks: Rails | 1 Billet + 1 Timber (ties) → 1 Rails | | Unchanged; real ties outweighed the rails about 3 : 1, so this is an abstraction |
| Metalworks: Iron Pipes | 9 Pig Iron + 1 Coal → 8 Pipes | 1.1 pig, 0.1 coal | Cast pipe: cupola remelt |
| Foundry: Minecarts | 2 Lumber + 1 Pig Iron → 1 | | Unchanged |

**Prices (model v4: curve k 0.7, group and bulk factors, freshness on Milk, Eggs and Fruit; Scripts/prices/v4.py):** Charcoal $58/t ($191 a car), Pig Iron $61 ($799 a car), Steel Billet and Beams $103 ($1,240), Tools $125 ($1,496), Rails $131, Iron Pipes $80, Minecarts $97; copper with Tools as the Stamp Mill supply: Raw Copper $61, Ingots $154, Sheets $183. Checks: Steel, Rails, Pipes, Minecarts in band; Tools step 1.21 and Copper Sheets 1.19 just under 1.25; Pig Iron's per-tonne step fails only against Charcoal's bulk-inflated price (2.02 on prices before the bulk factor). **Proposal:** run the per-tonne step check on prices before the bulk factor; the per-car check already covers bulk.

**Enhancer returns (ideal case, +25%):** boosting the Smelter returns exactly 1.00 at E = 4, so it needs E = 5 or more; the Foundry needs E = 7 or more. Lumber as a minor ingredient in Tools takes the Sawmill out of the Tools loop.

## 13. Enhancers, fuel and fertilizer slots (worked through 2026-12-06; pencilled in, not final)

- **Enhancers are optional:** the industry runs without them; while one is stocked, production rises by a flat boost; the stock is used up in step with output; boosts never stack. **One Upkeep slot per industry**, shared by Tools, Tallow and Lubricating Oil; crop farms take a **Fertilizer** slot instead. An industry never takes the enhancer it makes (the Tools line takes no Tools, the Refinery no Lubricating Oil, the Cannery no Tallow).
- **Where Tools are required, not optional:** mines from medium size, the Oil Field from medium size, the Stamp Mill (wear parts). Everywhere else they are an enhancer (user, 2026-12-06).
- **Use rate E (revised 2026-12-06):** cars of enhancer per season at small size (one reference car load of that enhancer in the 15-ton class); use follows actual output, so Medium and Large sizes and the boost itself use proportionally more. **E = 4 by default.** A loop check (script) maps every loop through material, fuel and boost links (boost links catch loops inside loops), multiplies the ideal-case returns along each, and raises E (to 10, or the least that works) only on the biggest-return use in any loop over 0.8. Industries off every loop stay at 4. With today's drafts: Smelter and Foundry take Tools at E = 10; the Tools line takes Lubricating Oil at E = 10 (cross loop with Tools at the Refinery); the Oil Field and fuel loops stay at 4. **Player-facing:** "most enhanced industries use about 4 cars of their enhancer a season" (user, 2026-12-06). Fertilizer keeps its own rates (E = 4 feed farms, 2 others).
- **Abstract units behind every shared slot (user's idea):** deliveries convert at drop-off into the slot's units at a hidden rate per kind; the store's cap stays physical (weight or volume), so bulky, low-grade kinds fill it fast for few units. The player sees the store filling and a bar ("about 8 min left"). Each slot keeps total weight, total units and, for Upkeep, a boost-weighted total, so a mixed store shows a blended boost with no per-kind ledger.
  - **Fuel (Heat):** Coal about 2 units a tonne, Cordwood 1 (vault energy values 30 and 14.5 MJ/kg). Coal-only lines (steel, copper and lead smelting, rolling, gold refining) take Coal alone; boilers and kilns take either; Pig Iron takes Charcoal or Cordwood as its reducing material.
  - **Fertilizer (Fertility):** Bone Meal (the Cannery's sacked co-product: tankage and blood meal; about 0.2 t per t of Canned Meat, estimate) high; Manure (ranch and dairy co-product, loose bulk) low, about 0.1–0.2 of Bone Meal; agricultural Lime from the Quarry later. The fertilizer loop includes every feed crop (all grain kinds, hay).
  - **Upkeep:** **Tallow +10%** (early stand-in for Lubricating Oil; Cannery co-product in tanks or barrels; tallow was the usual cylinder lubricant before about 1890), **Tools +25%**, **Lubricating Oil +30%** (the better late option; Refinery, medium size). Tallow is 3 steps from raw producers, Tools 5–6, Lubricating Oil 7 or more plus a growth upgrade.
- **Cargo notes:** Bone Meal is packaged (sacks), mixes with packaged goods but never with food; Tallow rides in water tanks (never oil tanks) or in barrels as food; Manure rides loose.
- **New goods from this pass:** Bone Meal, Manure, Tallow; Soap Works (Tallow + lye from wood ash + fuel → Soap; glycerin later for a Powder Works).

**Whole tonnes (2026-12-06):** recipes run in whole-tonne batches (the smallest set where every input and output is whole); per-tonne decimals are for balancing only. Supplies, enhancers and fuel pass through the unit pools, so fractions stay hidden there. Bulk delivered by amount may leave a part-tonne waiting in a store (already decided).

## 14. Ranches and feed: sourced draft (2026-12-06, not agreed)

Sources: USDA survey of 34,934 corn-belt steers (786 → 1,070 lb in 174 days): per 100 lb of gain, 680 lb grain, 62 lb concentrates, 391 lb hay; Wisconsin hog trials: 442–516 lb of feed per 100 lb of gain (Alabama, corn alone: 609); hogs dressed about 77–78% of live weight (Wisconsin carcass trials); USDA: 4.8 lb of feed per dozen eggs (Leghorn pullets), 6.7 (general-purpose pullets); Missouri: 3.4–4.6 lb of feed per lb of eggs; cheese factories: "one pound [of cheese] for ten of milk" as the standard; manure: a 1,000 lb dairy cow about 12 t a year, a horse about 9; Ohio: 48 steer calves made nearly 350 t (with bedding) in 13 months; manure worth roughly $2–3 a ton pre-war in plant food (Missouri 1919), so Bone Meal about 10× Manure per tonne (weight 0.1 confirmed as a starting point).

| Industry | Whole-unit batch | Notes |
|---|---|---|
| Cattle Ranch | 9 Grain + 5 Hay Bales + 5 Water → 11 Cattle (4.95 t, one Stock 10 load) | Finishing feed only (pasture is the ranch's own); water an estimate kept light |
| Hog Farm *(new)* | 5 Grain (/ whey) + 1 Water → 1 t Hogs | Whole-life grain feed; hog size and stock-car count for Freight cars |
| Chicken Farm | 16 Grain + 4 Water → 3 Eggs (fast) + 1 Chickens (slow) | About 4 t of feed per tonne of output |
| Dairy: Milk (small) | 7 Hay Bales + 3 Grain + 2 Water → 5 Milk | About 2 t of feed per tonne of milk (estimate) |
| Dairy: Cheese (medium) | 10 Milk → 1 Cheese (+ whey for Hogs at large) | Draws on the Dairy's own Milk |
| Cannery: Canned Meat | 11 Cattle / 5 coop racks / about 3.5 t Hogs + 1 Water → 3 lots; about 1 t Bone Meal and 1 t Tallow per three batches | Hogs dress better, so fewer tonnes |

**Prices (model v5):** Cattle $94/t ($507 a car), Hogs $148, Chickens $88 ($601 a car), Eggs $142 ($1,133), Milk $55, Cheese $235 ($3,176 a car), Canned Meat $112 ($1,512). **Canned Meat input per batch: Cattle $465, Chickens $442, Hogs $517**, all within 20% (swap rule met). Eggs 1.6× Chickens (historic); Cheese 4.3× Milk (real about 9×, compressed by the curve). Cheese is the richest farm car load; whey as a co-product would lower it slightly.

**Manure:** real output is about 2 t per tonne of feed, which would swamp the cars. Proposal: ranches ship only a surplus share, e.g. about 1 t of Manure per tonne of livestock or milk, as a fast, cheap co-product.

## 15. Grain Farm and Refinery: sourced draft (2026-12-06, not agreed)

**Grain Farm.** Wisconsin seeding trials (1871–72): 1–2 bushels of seed an acre; "one pound of seed yields" about 7–13 lb of grain; grain was 21–28% of the weight of straw and grain (so straw about 2.6–3.7 × the grain). Irrigation water in the West ran to hundreds of tonnes per tonne of grain, so Water stays an abstraction. **Draft: 1 Seeds + 4 Water → 2 Grain + 2 Hay Bales** (Seeds kept heavier than real, 1 per 2 Grain against about 1 per 7–13, so the Seed House stays a real beginner route). Farm prices rise about 15%: Grain $22, Hay $21, Cattle $107 ($575 a car), Chickens $102, Eggs $163, Hogs $170, Milk $63, Cheese $269, Canned Meat $126; Canned Meat input per batch Cattle $527, Chickens $508, Hogs $595 (all within 20%).

**Refinery.** Statesman's Year-Book (1899): 100 gallons of crude gave 76 of illuminating oil, 11 of gasoline, benzine or naphtha, 3 of lubricating oil and 10 of residuum and loss. Liquids are counted per 1,000 L, so the shares carry straight over. **Draft (one batch, lines by size): 33 Crude Oil + 3 Heat (Coal / Cordwood) → 25 Kerosene (small) + 1 Lubricating Oil (medium) + 4 Gasoline (large)**; Iron Pipes as a supply; residuum and loss about 3. Below the size that unlocks a line, that cut is not recovered (early refiners dumped naphtha). Shares Kerosene 1, Gasoline 1, Lubricating Oil 3 (placeholder; period price ratios to source). Prices: Crude $28, Kerosene $57 ($601 a car; was $148 a tonne), Gasoline $58, Lubricating Oil $120 ($1,322 a car).

**Lubricating Oil is scarce:** a medium Refinery makes about 27 t a season (about 2.5 cars) against about 5 cars to keep one industry boosted at +30%. Proposal: Lubricating Oil counts about 2.5 Upkeep units a tonne (used sparingly in practice), so one medium Refinery keeps about one industry boosted. Cross loop with Tools at the Refinery: about 0.4 with the Tools line's Lubricating Oil at E = 10, under 0.8.

**Recovery band:** first steps off the raw anchors (Grain Farm 1.73, Lumber 1.16, Paper 1.48) and group-crossing steps (Refinery 1.79, Pig Iron, Cattle) run high because the group factor applies to the output but not to the $10 anchors or lower groups. Proposal: those steps get a top edge of 2.0; the 0.8–1.2 band stays for steps inside one group.

## 16. Mines, smelting, food works and factory trades: sourced draft (2026-12-06, not agreed)

**Mines.** Timber: about a cubic foot per ton of anthracite, less for bituminous; precious-metal mines far more (Comstock square sets used an estimated 600 million board feet, 1860–1880). Real props come to roughly 1–5% of the ore's weight, so N = 10 (1 t of props per 10 t of ore) is a generous game value, kept so props are a real haul. Explosives: in 1940 about 55 million lb of dynamite went into gold, silver, copper, lead and zinc ore and 20 million into iron ore; a supply at the large size, as agreed. Mill boilers: a California quartz mill burned 3 cords a day at the hoist and 4 in the mill (1890), which supports the Coal / Cordwood boiler swap.

**Silver-lead.** Leadville smelters (about 1880) reduced 225 t of ore a day to about 5 t of bullion holding about 1 t of silver; ore, limestone, coal and coke went into the furnaces. **Draft (compressed like copper): 16 Silver-Lead Ore + 4 Coal + 4 Limestone → 4 Lead + 1 Silver** (large Smelter line); Zinc an optional extra (the Parkes desilverizing process), never required. **Silver goes on a precious-metal anchor with gold, outside the input-derived model:** about Gold Ingots ÷ 20 (period gold-silver ratios ran about 16–35), so about $410/t; Lead takes the batch value: $80/t ($1,039 a car).

**Gold.** Period amalgamation mills recovered about $20–30 a ton of ore (bullion near $14–20 an ounce), a weight ratio of tens of thousands to one. **Keep the gold chain on its fixed precious-metal anchors** (today's Gold Ore $820, Raw Gold $3,900, Gold Ingots $8,200) and today's compressed recipes, with Raw Gold made at the Stamp Mill from Gold Ore + Water + boiler fuel and Copper Sheets / Zinc as the supply; Gold Ore's own anchor is still to set (Pending).

**Forest products.** Sawmills put about 57–67% of the log into lumber (Douglas fir 1929: 66.6% lumber, 19.3% slabs and edgings, 14.1% sawdust), so **3 Logs → 1 Lumber + 1 Timber stays** (slabwood could become a Cordwood co-product later). Newsprint: one cord per ton of groundwood, two per ton of sulphite, mixed 75 : 25, so about 1.7 t of wood per ton of paper; **2 Cordwood → 1 Paper stays**.

**Food works.** Beer: about 41 lb of barley and 1 lb of hops per barrel (1899–1903 census and revenue figures; a barrel is 31 gallons, about 0.12 t), so beer is mostly water: **draft 1 Grain + 2 Water → 2 Beer, Hops minor** (still heavier on grain than real, to keep Beer above Grain): $31/t. Whiskey: about 4.3 proof gallons per bushel (Internal Revenue, 1891), with 45 gallons of mash water per bushel: **5 Grain + 3 Water + 1 Heat → 3 Whiskey**: $59/t. Canned Fruit (estimate): **4 Fruit + 1 Water → 4 lots**, cans as a supply: $42/t. Cannery full batch: **33 Cattle + 3 Water → 9 Canned Meat + 1 Bone Meal + 1 Tallow** (shares 1 / 0.3 / 0.35): Canned Meat $120, Bone Meal $52, Tallow $61.

**Factory trades and works.** Machinery (design): **2 Steel Billet + 2 Pig Iron + 1 Coal → 3 Machinery**, Tools enhancer: $131/t ($1,577 a car). Soap (estimate): **2 Tallow + 1 Cordwood → 2 Soap**: $63/t; its per-tonne step over Tallow is only 1.02 (per car 1.3). Period laundry soap really was cheaper per pound than tallow, so either accept it or richen the recipe. Brickyard: a Wisconsin yard burned about 23 t of coal and 13 cords of wood per 100,000 bricks (common bricks about 4.5 lb); **Bricks become an anchored producer: $10 clay + kiln fuel (about 1 Coal per 7 t)**: $19/t ($250 a car).

**Enhancer unit rates fitted to supply:** Tools 1 Upkeep a tonne; Tallow 1 (a small Cannery makes about 70 t a season, enough for about 1.5 boosted industries); Lubricating Oil about 2.5 (scarce: 3% of the crude); Bone Meal 1 Fertility a tonne (about 70 t a season from a small Cannery), Manure 0.1 (surplus share only, about 1 t per tonne of livestock or milk).

## 17. Precious metals and the Silver exception (2026-12-06, user's direction; not final)

**Precious factor (user):** precious metals are priced by the same input-derived model as everything else, then multiplied by a **precious factor after the curve**. Without it the model put Gold Ingots at only about 3× Copper Ingots, because it prices inputs and effort, while gold's real value came from how little of it the ore held (amalgamation mills recovered about $20–30 a ton of ore). **Gold: ×2** ("because it's gold"): Gold Ore $78/t, Raw Gold $302/t, Gold Ingots $910/t, about $10,900 for a full Secure express L (12 t) and $7,300 for the 8 t car. This replaces today's fixed anchors ($820 / $3,900 / $8,200, about $98,000 a car), which dwarfed every other load.

**Silver exception (user, 2026-12-06): the one precious metal that comes out of the same batch as a base metal.** The Smelter's lead line makes 4 Lead + 1 Silver from 16 Silver-Lead Ore + 4 Coal + 4 Limestone. A normal co-product split could not price both well: with Silver's full value share (about 52% of the two metals' value, from 1904 Leadville ore: silver $4.16 and lead $3.85 per ton of ore), Lead fell to $48/t, well below Pig Iron ($61), although lead was historically worth about five times pig iron; with Silver's share cut, Silver fell to an ordinary-metal price. **So the two are priced separately:**
- **Lead** takes its price from the split with Silver counted at **half its value share** (26% instead of 52%; per-tonne share 1.41 instead of 4.33): **$65/t** (1.05× Pig Iron, $842 a car).
- **Silver** takes its price from its **full share** (52%), then the normal **precious ×2**: **$267/t** (about $2,140 an 8 t car, $3,200 a 12 t car; about 0.3× Gold Ingots).
- **Consequence, accepted:** the batch pays out about a quarter more than its inputs would normally allow, because Silver counts at both values. This is deliberate and **applies only to Silver**; it is not a rule for other co-products.
- **Why not match history exactly:** the curve compresses every ratio. Real silver traded at about 1/16–1/35 of gold and about 200× lead per ton; no single price can match both under compression. The order is kept (Gold far ahead, Silver a clear second, Lead an ordinary metal just above Pig Iron).
- **If revisited:** the levers are Silver's half-share discount (sets Lead), the precious factors (Gold ×2, Silver ×2), and the lead line's ore ratio.

**Zinc (user's direction):** a cheap raw good from a Zinc Mine, used as a **yield enhancer** on the lead line (Parkes desilverizing) and at the Stamp Mill's Raw Gold line (cyanide with zinc precipitation, from 1889): more Silver or Raw Gold per batch while stocked (for example +15%), flat and non-stacking; never required. Raw Gold's required supply is Copper Sheets alone. No loop risk: the Zinc Mine's inputs are supplies only; E = 4.

**Tallow's lasting buyers:** Tools (+25%) outclass Tallow (+10%) from mid-game, and Lubricating Oil is too scarce to matter, so Tallow needs other uses: **keep the Soap Works** (towns take Soap) and add **Tallow as a minor ingredient in the Refinery's Lubricating Oil line** (period steam cylinder oil was mineral oil compounded with a few percent of tallow). If nothing takes Tallow, the Cannery's overflow rule keeps it running.

## 18. Consolidated run and production in tonnes (2026-12-06, not agreed)

Model v8 (Scripts/prices/v8.py) runs every draft above in one place: curve k 0.7, group and bulk factors, freshness, Gold ×2, the Silver exception.

**Price table ($ a tonne):** Logs, Cordwood, Water, Seeds, Limestone 10 · Iron, Copper and Silver-Lead Ore 11 · Coal 21 · Crude Oil 28 · Gold Ore 77 · Lumber, Timber 17 · Paper 30 · Charcoal 58 · Pig Iron 61 · Steel Billet, Beams 103 · Tools 125 · Iron Pipes 80 · Rails 131 · Minecarts 97 · Raw Copper 61 · Copper Ingots 154 · Copper Sheets 183 · Lead 65 · Silver 267 · Raw Gold 303 · Gold Ingots 910 · Machinery 131 · Bricks 19 · Kerosene 57 · Gasoline 58 · Lubricating Oil 120 · Books 63 · Grain 22 · Hay Bales 21 · Fruit 32 · Hops 37 · Cattle 107 · Hogs 170 · Chickens 102 · Eggs 163 · Milk 63 · Cheese 269 · Canned Meat 120 · Bone Meal 52 · Tallow 61 · Canned Fruit 42 · Beer 31 · Whiskey 59 · Soap 63.

**Production in tonnes (replaces the old basis column):** the old rule was "a band's industry fills 20 car loads a train-season"; in tonnes, **season output at small size = the good's load in a 15-ton-class car × 20 × the band's trains a season** (Fast 4, Medium 2, Slow 1⅓, Seasonal 1, Very slow ⅔). Examples: Iron Ore 1,040 t, Logs 960 t, Pig Iron 520 t, Tools 480 t, Kerosene 283 t, Canned Meat 270 t (Seasonal), Grain 520 t (Medium). Medium and Large sizes multiply as decided (1.5×, 2×).

**Feeder check (how many small suppliers one small consumer needs; target 1–2, heavy-ore mills about 2):** most chains land there (Sawmill 1.5 Logging Camps; Pig Iron 0.9 Iron Mines; Tools 1.5 Steel; Stamp Mill 2 Copper Mines; Lead line 2 Silver-Lead Mines; Raw Gold 1.85 Gold Mines; Distillery 1.1 Grain Farms; Hog Farm 1.0; Chicken Farm 1.6; Cannery 2.1 Cattle Ranches). **Band changes this needed (proposed):** Cattle Ranch Very slow → **Medium** and Cannery Slow → **Seasonal** (the sourced yield of 11 head per 3 lots made one Cannery eat about 8 ranches); Grain Farm Seasonal → **Medium**; Foundry and Minecarts Medium → **Slow**; **Cheese capped at about one car a season**, drawn from the Dairy's own Milk (10 : 1 would otherwise need 13 Dairies); **Charcoal Kiln → Fast** (one Pig Iron line otherwise needs about 3 kilns; Cordwood straight to the Smelter avoids them).

For the map chat: these ratios say how many suppliers to place per consumer so no chain starves at small size.

## 19. Round 3: bands, fuels by history, one Coal (2026-12-06, late; agreed directions, not final)

**Band changes (replace the section 18 proposals where they differ):**

| Industry or line | Band | Feeder result (small sizes) |
|---|---|---|
| Cattle Ranch | Very slow → **Slow** (about 144 t a season) | |
| Cannery: Canned Meat | Slow → **Very slow** (about 180 t; needs about 297 t of Cattle) | about 2.1 Cattle Ranches; about 1.9 Hog Farms; about 6 Chicken Farms (top-up path) |
| Cannery: Canned Fruit | Slow (unchanged; bands are per line) | about 1.3 Orchards |
| Charcoal Kiln | Medium → **Fast** | about 1.5 kilns per Pig Iron line |
| Foundry | Medium → **Slow** | |
| Dairy: Cheese | capped at about one car a season, from the Dairy's own Milk | |
| Grain Farm | Seasonal → **Medium** | fertilizer loop return about 0.23 (under 0.8) |

Minecarts → Slow stays a proposal (not yet discussed).

**Fuels follow history (user):** heat is abstracted in the shared Heat pool, and the player only sees the fuel pile drop, but a recipe takes only the fuels its period process used ("if it needed coal it needs coal; if it used charcoal it can use charcoal"). Pig Iron: **Charcoal or Coal** (Coal standing in for coke and anthracite); **Cordwood is dropped** from the Pig Iron recipe, as blast furnaces did not run on raw wood. Where no coal is near, the Charcoal Kiln is required, hence Fast. Charcoal about 1.9 Heat a tonne (about 28 MJ/kg; dry wood about 20, coal about 30), about 3.3 t a car (about 6 Heat a car against Cordwood about 10 and Coal 20). Each heat recipe is to be checked the same way.

**One Coal (user):** Fuel Coal is removed. Coal serves industries, engines and steam equipment.

| Where | Before | Now |
|---|---|---|
| Goods | Coal and Fuel Coal (co-product, $10) | Coal only |
| Coal Mine | One tipple over two tracks (one per grade), two chutes each | One store, one loading track with two chutes |
| Coaling towers | Fuel Coal only, $10 | Coal, paid at its market price ($21/t); coal there only goes into tenders |
| Steam cranes and pumps | Start on Fuel Coal | Start on Coal |
| Station pre-stock | Fuel Coal | Coal |

Fuel stops pay the fuel's own market price (Cordwood $10, Coal $21). **Coal Mine output** (Fast, about 800 t a season at small size) now covers industries and engines: if every coal-burning industry sat on one map they would need about 4 mines before engine fuel. **Engine draw worked through (2026-12-06, late):** station draw = active burn ÷ carried share (tenders 35%, bunkers 31%), at typical pace (25% of Cole's maximum ÷ 6.75). Per hour of play: Bell's Gap No. 1 0.28 t, C-19 0.66 t, K-28 0.99 t, K-36 1.29 t, K-37 1.54 t; small geared engines 0.15–0.4 t; twice that at full steam. **Historical check:** the D&SNG's K-28s and K-36s take about six tons of coal and 10,000 gal of water for the roughly 7-hour round trip (D&SNG media kit, 2007), about 0.85 t an hour; the D&SNG roundhouse foreman puts it at about a ton an hour; on the C&TS, the 14-mile, 4% climb from Chama to Cumbres takes 2–3 tons in about an hour (Colorado Springs Gazette). Our K-36 at 1.29 t/h typical is about a third high; at full steam (2.6 t/h) it matches the Cumbres climb. Without the passive pool it would be 0.45 t/h, about half of real, so the real-load change brought coal use into line. **Against the mine:** a season is 15 minutes of play, so a K-36 draws about 0.3 t a season (0.6 at full steam) against a small Fast Coal Mine's 800 t; ten big engines take under 1%. Engines are a small customer; **Coal Mine output is sized on industries alone** and needs no change. (For scale, today's King Coal mine sells the D&SNG about 3,600 t a year and the C&TS about 1,500 t against 200,000–300,000 t mined, about 2%: Colorado DRMS filings.) A coaling tower is a slow trickle: one 10 t car lasts a station serving five engines several seasons.

**When recorded, these supersede:** Decision Log rows of 2026-11-28 (Fuel Coal separate, $10, coaling towers Fuel Coal only) and 2026-12-01 (two-track tipple; Fuel Coal co-product), and the Fuel Coal entries in Goods and Production, Cargo Values, Loading Equipment and Mechanics.

## 20. Fuel by recipe, from period practice (2026-12-06, late; agreed rule, list not final)

Rule (user): heat goes into the shared Heat pool and the player sees only the fuel pile drop, but **each recipe takes only the fuels its period process used**. Heat a tonne: Coal 2, Charcoal about 1.9, Cordwood 1. "Any fuel" = Coal, Charcoal or Cordwood.

| Recipe | Fuels | Basis |
|---|---|---|
| Pig Iron | Charcoal, Coal | Charcoal was the standard blast-furnace fuel for centuries; in the US coke led only from the mid-1870s (anthracite and raw coal also used); raw wood was not (Univ. of Pittsburgh Press excerpt on iron-making fuels) |
| Foundry: Billet and Beams | Coal | Bessemer remelting and rolling heat (user, earlier) |
| Iron Pipes (cast) | Coal, Charcoal | Cupola melting: coke and coal; charcoal and wood also burned (Wikipedia, Cupola furnace; Kirk 1899) |
| Machinery | Coal, Charcoal | Castings and forge work, as Pipes (estimate) |
| Tools | Coal, Charcoal | Forge work (estimate; no source yet) |
| Stamp Mill: Raw Copper and Raw Gold | Any fuel | Steam boilers: Bodie's Bulwer-Standard mill burned 11½ cords a day for 30 stamps (bodiehistory.com); a Tremain steam-stamp mill used about 0.2 cord a ton of ore (911metallurgist) |
| Copper Ingots | Any fuel | Early copper blast furnaces ran on charcoal; reverberatories on coal; Anaconda burned wood in its reverberatories for a short time, less efficiently than coal (911metallurgist, "Reverberatory Smelting") |
| Copper Sheets | Coal | Rolling heat, as the Foundry |
| Lead and Silver | Charcoal, Coal | All the lead-smelting furnaces of the Great Basin used charcoal (Forest History Society, 2013); Eureka's 16 furnaces burned about 16,000 bushels a day (HistoryNet); coke later. **Leaves the Coal-only tier** |
| Gold Ingots | Coal, Charcoal | Crucible melting (estimate). **Leaves the Coal-only tier** |
| Refinery | Coal | Stills fired with coal, some refiners also burning their own gas (1860s Brooklyn kerosene-works report, NLM) |
| Distillery | Cordwood, Coal | Still fires (estimate) |
| Brickyard | Cordwood, Coal | Philadelphia bricks were wood-burned until about 1830, then coal; patents of about 1910 still call wood the customary brick fuel |
| Soap Works | Cordwood (material: ash for lye) | |
| Charcoal Kiln | Cordwood (material) | |

**Coal-only tier now:** Foundry, Copper Sheets and the Refinery (rolling and stills). Lead smelting, copper smelting and gold refining move to the lists above (they were Coal-only in the round 2 heat tiers). **Agreed by the user (2026-12-06).** Melting points for reference: lead 327 °C, silver 962 °C, gold 1,064 °C, copper 1,085 °C, cast iron about 1,150–1,200 °C; gold sits with copper rather than lead, and charcoal-fired crucible melting suits it.

**Fuels are exempt from the 20% path-value check for swaps:** per Heat unit, Cordwood pays about $10, Coal $10.50 and Charcoal about $30 (charcoal was the dear fuel), but per car they pay alike (Coal about $211 a car, Charcoal about $191, Cordwood $100), and the Heat pool absorbs the difference: a charcoal-fed industry needs about three times the fuel cars. Recipes are priced on the fuel the model lists (Charcoal for Pig Iron, Coal elsewhere, Coal as the anchor for Bricks), so prices do not change.

**Feeder rerun with the round 3 bands (Scripts/prices/v9.py):** every chain inside 1–2 except heavy-ore mills at about 2 (Stamp Mill, Lead line, Raw Gold, Gold Ingots 2.0 Raw Gold): Pig Iron 1.48 Charcoal Kilns (Fast) and 0.88 Iron Mines; Cannery 2.06 Cattle Ranches; Foundry 1.85 Pig Iron lines; Chicken Farm 1.64 Grain Farms. Coal demand per Coal Mine stays small (0.04–0.65 a consumer).

## 21. Small open items closed (2026-12-06, late; agreed directions, not final)

| Item | Direction | Why |
|---|---|---|
| Minecarts line | **Slow** (agreed) | At Medium it would need about 2.7 Sawmills for Lumber; at Slow 1.3 Sawmills and 0.6 Pig Iron lines. User: minecarts were not quick to build |
| Kerosene store | **Raise** (agreed); 350 m³ suggested as the floor | The Uintah kerosene train (15 × 6,000 gal = 340.7 m³) overfills the 340 store. All stores were "20 old L-car loads" and need restating in tonnes on the 15-ton reference class anyway (open item: industry stores in tonnes). For scale, a small Refinery makes about 283 t of Kerosene a season, about 354 m³ |
| Pre-stocked Coal | **1.4 t** (agreed): one full Bell's Gap tender (the bigger coal starter; San Juan's bunker 1.2 t) | Bell's Gap draws about 0.28 t an hour of play, so a full tender plus the reserve lasts about 10 h; San Juan about 4–5 h. A small Coal Mine now needs only props, so coal is no longer locked behind Cattle at level 5; the mine's trickle adds relief (user) |
| Soap Works | **Capped at about one car a season** (agreed), like Cheese; price $63/t (about 1.02 × Tallow) | One Cannery's Tallow runs it |
| Tallow and Bone Meal unit rates | **Proposed: 2 units a tonne** (were 1) | A small Cannery at Very slow makes about 20 t each a season (1 t from each 33-head batch, about 30 kg a head, about 7% of a 0.45 t steer). The rates were fitted to about 70 t, which was overstated even before the slowdown (about 40 t at Slow); the slowdown halved it. At 2 units, one Cannery keeps one industry on Tallow or fertilizes one feed farm; fertilizer loop return about 0.32 |

**Tallow E = 2 (agreed 2026-12-06, night).** A boosted industry uses E car loads a season; at E = 4 Tallow would need about 42 t per industry against a small Cannery's 20 t. Tallow counts 2 Upkeep units a tonne, so 2 cars (about 21 t) keep one industry boosted. **Loop check:** every non-crop industry has an Upkeep slot, so Tallow can boost the Cattle Ranch, Hog Farm or Chicken Farm that feeds the Cannery. Ranch at Slow: +10% is about 14.4 t more Cattle a season, which the Cannery turns into about 1 t of Tallow (1 t per 33 head, about 14.85 t), against 21 t used: **return about 0.05**. Hog Farm about 0.05, Chicken Farm less. Far under 0.8, so no E raise. **Rule wording:** E is 4 by default; **lowered for scarce enhancers so one supplier keeps about one industry boosted** (Tallow 2, Lubricating Oil about 1.6), and raised (to 10) only where the loop check finds a loop over 0.8. Bone Meal at 2 units a tonne (feed farms E 2, others 1) is still a proposal.

**E rule (updated 2026-12-06, night; agreed):** E = car loads of an enhancer a boosted industry uses in a season at small size. **Default 4.** **Lowered for scarce enhancers** so one supplier keeps about one industry boosted: Tallow 2, Bone Meal 2 (1 on non-feed farms), Lubricating Oil about 1.6. **Raised to 10** on the biggest-return use in any loop over 0.8 (material, fuel and boost links): Tools at the Smelter and Foundry, Lubricating Oil on the Tools line, Manure on feed farms. Each fertilizer has its own boost (boost-contribution abstraction; a mixed store gives a blended boost): **Manure +10%, E 10 on feed farms** (4 on other farms, which sit outside the loop; best-case loop return 0.83 at E 4, 0.33 at E 10; one Slow Cattle Ranch's ~144 t a season keeps one feed farm boosted), **Bone Meal +25%, E 2** (loop return about 0.2), Lime later. Player-facing: "most enhanced industries use about 4 cars a season; scarce ones like Tallow, Bone Meal and Lubricating Oil use fewer, and plentiful Manure uses about 10."

## 22. Industry stores in tonnes (2026-12-06, night; agreed direction, not final)

**Base (Small size), option A "one long train" (user):** every goods store holds **300 t** (dry goods) or **350 m³** (liquids), input and output alike. 300 t matches the 300 t growth slots and fits the biggest yardstick train's goods (Uintah, level 29: 279 t); 350 m³ fits the Uintah kerosene train (340.7 m³), closing the Kerosene store flag. Replaces "20 old L-car loads" (Mechanics; Goods and Production), which made about one long train too.

**Growth ladder (Economy and growth, decided):** the base multiplies as the industry grows: Small 1× → input store 1.5× → output store 1.5× → Medium 2× → input 2.5× → output 2.5× → Large 3× (production 1×, 1.5×, 2×).

| Step | Dry goods | Liquids |
|---|---|---|
| Small | 300 t | 350 m³ |
| 1.5× | 450 t | 525 m³ |
| Medium (2×) | 600 t | 700 m³ |
| 2.5× | 750 t | 875 m³ |
| Large (3×) | 900 t | 1,050 m³ |

Why not one season of flow (option B): stores would start at 1,040 t at a mine and reach 3,120 t at Large, so the store steps would barely matter. Under A, a busy Small producer fills its store in about a quarter-season (Iron Mine 1,040 t a season), so pickups stay regular and the store upgrades are felt; slow producers (Cattle Ranch 144 t a season) take about two seasons to fill one.

**Enhancer slots (Upkeep, Fertility):** base one season of E at Small (e.g. Tools 4 cars, about 48 t; Manure 10 cars, about 130 t; Tallow 2 cars, about 21 t), on the same ladder. **Heat slot:** a goods input store (300 t base), since fuel arrives by the trainload.

## 23. The five estimates checked (2026-12-06, night; best shot, not agreed)

| Estimate | Draft value | Check | Proposal |
|---|---|---|---|
| Tallow and Bone Meal per batch | 1 t each per 33 head (about 14.85 t live): 6.7% each | USDA steer by-product report (modern rendering): tallow 1.2 + 4.5 lb per 100 lb live (5.7%); meat and bone meal 3.7 lb and blood meal 0.6 lb (4.3%) | **Keep** (whole tonnes; within about 1.2× and 1.5× of modern yields) |
| Soap yield | 2 Tallow + 1 Cordwood → 2 Soap | A pure tallow soap uses about 30 oz tallow, 3.9 oz lye and 11 oz water: soap weighs about 1.5× the fat, the extra being water and lye | **Keep 2 → 2** for the price ($63/t); the real extra weight is water. Note only |
| Refinery shares | 33 Crude → 25 Kerosene (76%) + 4 Gasoline (12%) + 1 Lubricating Oil (3%); about 9% lost | Early refineries made kerosene as the main product; light naphthas were largely a nuisance and flared; straight distillation seldom gave more than 10% gasoline (NBER) | **Keep** (Gasoline 12% is a touch high; acceptable for a Large-size line) |
| Limestone per tonne of Pig Iron | 2 per 4 (0.5 t/t) | No period figure found yet (Ledebur's 1889 burden method in the US charcoal iron workers' journal calculates it per ore) | **Keep as estimate**; lean ores took more flux |
| Foundry reheating coal | 1 Coal per 3 Pig Iron → 1 Billet + 1 Beams (0.5 t per t of steel) | Steel works fired boilers and reheating furnaces with coal (Hall, Metallurgy of Steel); no per-ton figure found | **Keep as estimate** |
| Canned Fruit | 4 Fruit + 1 Water → 4 lots, cans a supply | Not sourced | **Keep** (peel and core losses about offset by syrup) |

## 24. Factory trades (2026-12-06, night; best shot, not agreed; Scripts/prices/v10.py)

| Trade | Recipe (t) | Band | Price | Car | Feeders (small) | Buyers |
|---|---|---|---|---|---|---|
| Cooperage | 5 Lumber → 4 Barrels; Pig Iron hoops minor (0.4) | Seasonal (180 t) | $46/t | 9 t, $413 | 0.47 Sawmill | Supply for Distillery and Brewery (from Medium) and the Refinery's barrel line |
| Furniture Works | 3 Lumber → 2 Furniture; Pig Iron hardware minor (0.1) | Slow (107 t) | $71/t | 4 t (cubes out), $282 | 0.33 Sawmill | Towns (store goods) |
| Implement Works | 2 Steel Billet + 1 Lumber → 2 Farm Implements | Slow (240 t) | $145/t | 9 t, $1,309 | 0.75 Foundry, 0.25 Sawmill | Towns; farm growth machines |
| Brass Works | 7 Copper Ingots + 6 Zinc + 1 Coal → 7 Brass Goods (fittings, valves, lamps) | Slow (320 t) | $187/t | 12 t, $2,244 | 0.67 Copper Ingot lines, 0.26 Zinc Mine | Towns (store goods) |
| Coach Works | 3 Lumber + 1 Timber + 1 Pig Iron → 4 Stagecoaches (about 1.13 t each) | Slow (53 coaches) | **fixed $1,200 each** | 2 a flat, $2,400 | tiny | Towns (vehicle slots) |
| Automobile Works | 3 Steel Beams + 2 Pig Iron → 5 Automobiles; Copper Sheets minor (0.2) | Slow (53) | **fixed $2,800 each** | 2 a flat, $5,600 | tiny | Cities (vehicle slots) |
| Sheep Ranch *(later)* | 6 Hay + 2 Water → 1 Wool + 2 Sheep | Very slow (120 t Wool) | Wool $65, Sheep $53 | 9 t / 5 t | 1.4 Grain Farms' hay | Textile Mill; Cannery (Sheep) |
| Cotton Farm *(later)* | 1 Seeds + 4 Water → 1 Cotton (lint yields about a quarter of grain an acre) | Seasonal (200 t) | $53/t | 10 t | 0.31 Seed House | Textile Mill |
| Textile Mill *(later)* | 2 Wool + 1 Coal → 1 Cloth; swap 2 Cotton per Cloth (path values 129 vs 106, within 20%) | Very slow (107 t) | $133/t | 8 t, $1,064 | 1.8 Sheep Ranches or 1.1 Cotton Farms | Towns (store goods) |

**Superseded (user, 2026-12-07): vehicles get a craft factor ×10 after the curve, like the precious factor**, so only the raw anchors keep fixed prices. Model price × 10: Stagecoach about $104/t × 10 = about **$1,170 each** ($2,350 a flat), Automobile about $255/t × 10 = about **$2,880 each** ($5,760 a flat), both close to the old fixed prices and well under a Gold Ingots car ($10,900). Earlier reasoning kept for reference: **Vehicles keep fixed prices** (Cargo Values: a Concord coach about $1,000–1,500; the Automobile like the pricier cars such as Ford's Model K): their value is craftsmanship, not material (about $33 of inputs per coach and $94 per car at model prices), so the model would price them near $100. Exception like the precious factor; the recipes set only what is hauled in.

**Checks:** Implements, Brass Goods and Cloth pass (Brass step 1.21, just under 1.25). Barrels (recovery 2.11, step 2.64) and Furniture (2.71 / 4.06) run high from the bulk factor and the Forests-to-Manufactures crossing; accepted as light, bulky goods. Wool and Cotton steps (3.1, 5.3) come from the tonnes of hay and water they take (step = recovery × tonnes in per tonne out; recoveries 1.18 and 1.06 are fine), like Cattle.

## 25. Towns (2026-12-06, night; best shot, not agreed)

**What towns take (by growth category; full price at towns):**

| Category | Goods |
|---|---|
| Building supplies | Lumber, Timber, Bricks, Steel Beams, Iron Pipes, Limestone (lime mortar) |
| Food | Canned Meat, Canned Fruit, Milk, Cheese, Eggs, Fruit (no Flour: skipped, 2026-12-07) |
| Fuel | Coal, Cordwood, Kerosene; Gasoline late (with Automobiles) |
| Store goods | Books, Paper, Soap, Tools, Furniture, Cloth, Farm Implements, Brass Goods, Beer, Whiskey |
| Vehicle slots | Stagecoaches, Automobiles |

**Passenger fare (base): $20 a passenger (agreed 2026-12-07; the fare table below is fine; Passengers and Mail are treated as raw goods the settlement produces, so their prices are set, not derived)** (was $10): a 33–48-seat coach pays about $660–960 a trip, about a car of Pig Iron; tiers on the base, one multiplier per car: named cars ×1.5 ($30), open observation ×1.5, **all parlors ×2.5 ($50; agreed 2026-12-07, was big ×2 and small ×3): big parlors (46–48 seats) about $2,300–2,400 a car, small parlors (24 seats) $1,200**. The small parlor pays less than a named coach by design: parlors exist to carry the luxury passengers a city step needs (user).

**Mail: $6 a sack (agreed 2026-12-07)** (35 kg; about $171/t, between Canned Meat and Copper Sheets): coach-baggage rooms 86–99 sacks about $520–590, mail cars 120–146 about $720–880.

**Passenger weight: keep 68 kg (150 lb) average adult;** baggage rides in baggage cars.

**Mail slot (user, 2026-12-07; sizes agreed the same night).** Settlement growth has no mail slot today (building supplies, food, fuel, store goods, passengers, vehicles). Proposal: **Mail slots count sacks, 500 a slot** (like passengers' 500 heads; about 4 mail cars or 5–6 coach-baggage rooms, about 17.5 t, $3,000 of mail): **Village → Town 1 slot, Town → City 2**. Filled by mail delivered to the settlement (counted on delivery), so it comes from other settlements or a transfer station. For Economy and growth: the slot table lives in Progression and Economy.

## 26. Gold cap, machinery and Flour (2026-12-07; decided and recorded)

- **Gold:** one ingot car a season (user). Raw Gold 2 cars, Gold Mine about 8 cars, so no gold ore store sits full. Considered and dropped: 10 ingot cars a season (gold the top chain per season, about $256,000): rejected because gold takes far less hauling per dollar, so a constant gold train should not be the plan.
- **Machinery:** per industry, Medium 1 general, Large 2 general + 1 family; family machine = base recipe + one sample good that is an output of the target industry type (used up). Farms keep Farm Implements.
- **Flour and Flour Mill skipped** (user).

## 27. Later goods, blasting and fertilizer (2026-12-07; decided and recorded)

- **Produce Farm:** 1 Seeds + 1 Water → 1 Produce (potatoes, beans), Seasonal, $25/t (model), a town food, no freshness bonus.
- **Zinc Mine:** an ore mine like the others (Fast, 1,040 t, $11/t).
- **Mine supplies:** props at Small, Tools from Medium, **Minecarts at Large at every mine** (hoist fuel at Silver-Lead and Gold, Rails at Gold).
- **Explosives become an enhancer (user):** Blasting slot (in place of Upkeep) at mines, the Quarry and the Oil Field (well shooting); +25%; E 2 cars a season; transfer stations only; about $150/t set by hand (no inputs on the map).
- **Fertilizer (user):** Lime is Limestone from the Quarry in the Fertilizer slot, +10%, E 4; Manure raised to +15% (E 10 kept; loop return about 0.5 at +15%, against 0.33 at +10%); Bone Meal +25%, E 2.

## 28. Hogs, Cannery band and Tallow (2026-12-07, evening; decided and recorded)

From the Freight cars chat's handoff (Pending log, "Hogs price and Hog Farm band").

| Hog recipe (4.3 t single-deck load) | Hogs | × Cattle | Cannery path vs cattle | Per car |
|---|---|---|---|---|
| 5 Grain + 1 Water → 1 (old) | $191 | 1.79 | +27% | $821 |
| 4 Grain + 1 Water → 1 | $166 | 1.55 | +10% | $714 |
| **3 Grain + 1 Water → 1 (chosen)** | **$139** | **1.30** | **−8%** | **$598** (cattle $578) |

Period: Fort Dodge, April 1890, hogs $3.70–3.80 against cattle from $3.00 a hundredweight; hogs to market in under a year against two to four years for range steers. Hog Farm Slow: about 115 t a season, 0.66 Grain Farm. Cannery back to Slow (multi-feed rule): 360 t Canned Meat, about 595 t of cattle-equivalent (about 2 Cattle Ranches + 2 Hog Farms); Tallow from cattle batches only (about 40 t from an all-cattle Cannery, about 20 t half-and-half), Bone Meal from every batch (about 40 t). Double decks on every stock car, upper deck only at a Medium Hog Farm; hogs load at 2 s a head or slower (cattle 12 head about 24 s a car; hogs 42 head about 84 s; double deck about 2 min 50 s).

## 29. Textile Mill, Sheep Ranch and Fiber (2026-12-07, evening; decided and recorded)

| Sheep Ranch variant (value split W:S) | Wool | Sheep | Cloth (2 Wool) | Fiber t per Cloth for parity (Fiber at $53) |
|---|---|---|---|---|
| 6 Hay + 2 Water → 1 W + 2 S (old), 1:0.5 | $65 | $53 | $133 | 2.45 |
| 6 Hay + 1 Water → 1 W + 1 S, 1:1 | $59 | $79 | $124 | 2.24 |
| **6 Hay + 1 Water → 1 W + 1 S, 2:1 (chosen)** | **$72** | **$60** | **$146** | 2.73 |
| 8 Hay + 1 Water → 1 W + 1 S, 2:1 | $86 | $71 | $169 | 3.26 |

| Fiber recipe | Fiber | t per Cloth for parity with 2 Wool |
|---|---|---|
| 1 Seeds + 4 Water (old Cotton) | $53 | 2.73 |
| 2 Seeds + 6 Water | $73 | 1.97 |
| **2 Seeds + 8 Water (chosen; 1.5 t per Cloth, path −10%)** | **$86** | 1.68 |
| 3 Seeds + 10 Water | $103 | 1.40 |

Flax: settlers' first crop on broken prairie in the Dakotas and Minnesota, grown mostly for seed (linseed oil) by the period; fiber flax lasted in the US until about 1956 (Encyclopedia of the Great Plains; NDSU A1038). Made the northern kind of the Fiber class. Grease wool lost about half its weight in scouring, so 2 t of wool per Cloth against 1.5 t of fiber fits.

Feeders at Small (all Seasonal): Sheep Ranch 180 t Wool + 180 t Sheep from about 1,080 t Hay (about 2.1 hay-growing Grain Farms); Textile Mill 160 t Cloth from 320 t Wool (about 1.8 Sheep Ranches) or 240 t Fiber (about 1.2 Fiber Farms); Fiber Farm 200 t from 400 t Seeds (0.6 Seed House). Sheep at the Cannery: about 9 t per 3 lots (value parity with cattle), with Tallow.

