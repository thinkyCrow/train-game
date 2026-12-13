---
type: archive
status: superseded
stage: production
solo-essential: false
tags: [gdd/content, gdd/archive]
created: 2026-12-09
---

# Goods and Production – superseded sections (2026-12-07)

**Not current.** Moved here from `03-Content/Goods and Production.md` on 2026-12-09 (vault audit, decision 2; Working Record/Decisions.md): the user's original cargo list, the old production rules and the old industries table. All three were replaced by the Production and prices rework of 2026-12-07: [[03-Content/Goods and Production|Goods and Production]]. The text below is unchanged; its links may point to headings that no longer exist.

## Cargo (your list)
Not extensive or exhaustive. Prices are under [[03-Content/Cargo Values|Cargo Values]]; recipes and ratios under [[#Production rules (decided)]]; car loads under [[03-Content/Rolling Stock#Loading table (current spread; values can still be tuned)|Loading table]].

### Timber & paper
| Cargo    | Produced by        | Requires                |
| -------- | ------------------ | ----------------------- |
| Logs     | Logging Camp (raw) | –                       |
| Cordwood | Logging Camp (raw) | –                       |
| Lumber   | Sawmill            | Logs                    |
| Timber   | Sawmill            | Logs                    |
| Paper    | Paper Mill         | Cordwood                |
| Books    | Printing House     | Paper, Pig Iron, Lumber |

### Mining & metal
| Cargo         | Produced by       | Requires                           |
| ------------- | ----------------- | ---------------------------------- |
| Iron Ore      | Iron Mine (raw)   | Lumber, Timber                     |
| Copper Ore    | Copper Mine (raw) | Lumber, Timber                     |
| Pig Iron      | Smelter           | Cordwood, Iron Ore                 |
| Raw Copper    | Stamp Mill        | Copper Ore, Cordwood, Steel Billet |
| Copper Ingots | Smelter           | Raw Copper, Coal                   |
| Coal          | Coal Mine (raw)   | Lumber, Cattle, Minecarts          |
| Steel Beams   | Foundry           | Pig Iron, Coal                     |
| Steel Billet  | Foundry           | Pig Iron, Coal                     |
| Rails         | Metalworks        | Steel Billet, Timber               |
| Minecarts     | Foundry           | 2 Lumber + 1 Pig Iron → 1 cart     |
| Tools         | Metalworks        | Steel Billet, Lumber               |
| Iron Pipes    | Metalworks        | Pig Iron, Coal                     |
| Copper Sheets | Metalworks        | Copper Ingots, Coal                |

*Minecarts stand for the underground carts a mine needs; at the Coal Mine, **Cattle** pull material around above ground. The Iron Mine skips them so it doesn't lock out the iron chain. Minecarts and Cattle can't require Coal, since the Coal Mine needs them (Rails are no longer a Coal Mine input, so they can use Steel Billet). Steel Billet in the Raw Copper recipe stands for the crushing machinery.*

*Copper Sheets no longer take Iron Pipes (decided 2026-12-05): the Metalworks makes Iron Pipes itself, so taking them as an input was a mistake; the recipe uses 2 Copper Ingots instead.*

### Oil & manufacturing
| Cargo                                       | Produced by        | Requires                                |
| ------------------------------------------- | ------------------ | --------------------------------------- |
| Crude Oil                                   | Oil Field (raw)    | Iron Pipes, Steel Beams, Tools          |
| Kerosene                                    | Oil Refinery       | Crude Oil, Iron Pipes, Cordwood or Coal |
| Stagecoach                                  | Coach Factory      | Timber, Pig Iron, Tools                 |
| Automobile *(late game; could be scrapped)* | Automobile Factory | Iron Pipes, Pig Iron, Tools, Kerosene   |

### Farming & food
| Cargo       | Produced by           | Requires                            |
| ----------- | --------------------- | ----------------------------------- |
| Water       | Pumping Station (raw) | –                                   |
| Seeds       | Seed House (raw)      | –                                   |
| Grain       | Grain Farm            | Seeds, Water                        |
| Hay Bales   | Grain Farm            | Seeds, Water                        |
| Hops        | Hop Farm              | Seeds, Lumber, Water                |
| Cattle      | Cattle Farm           | Water, Hay Bales, Grain             |
| Chickens    | Chicken Farm          | Water, Grain                        |
| Canned Meat | Meat Packing Plant    | Cattle or Chickens, Water, Pig Iron |
| Beer        | Brewery               | Water, Hops, Grain                  |
| Fruit       | Orchard               | Seeds, Water                        |
| Milk        | Dairy Farm            | Water, Hay Bales, Grain             |
| Cheese      | Dairy Farm            | Water, Hay Bales, Grain             |
| Eggs        | Chicken Farm          | Water, Grain                        |

### Gold
| Cargo       | Produced by | Requires                              |
| ----------- | ----------- | ------------------------------------- |
| Gold Ore    | Gold Mine   | Tools, Rails, Minecarts, Timber, Coal |
| Raw Gold    | Stamp Mill  | Gold Ore, Coal, Water, Copper Sheets  |
| Gold Ingots | Smelter     | Raw Gold, Coal                        |

### Towns & cities
| Cargo      | Produced by              | Notes                                          |
| ---------- | ------------------------ | ---------------------------------------------- |
| Passengers | Town/City Stations (raw) | Destination is another station                 |
| Mail       | Town/City Stations (raw) | Works like passengers; different rolling stock |

## Production rules (decided)
> **Superseded 2026-12-07** by [[03-Content/Goods and Production#Production and prices rework (decided 2026-12-07; values for playtesting)|Goods and Production, rework]]: kept as the rollback reference.
- Industries treat **all inputs as supplies**. An industry can't output anything until it has received the full set of inputs for at least one unit (or batch).
- **No 1:1 rule.** Processing usually results in a **net loss** (e.g. most of an ore is rock, so 1 Copper Ore can't make 1 Copper Ingot). Ratios should make sense for the production.
- **Logs** are 2 t, so 1 Log → 1 Lumber (1 t) + 1 Timber (1 t).
- The total raw inputs behind a good should still be considered for balancing, along with how many units fit on a car.
- **Multiple outputs are split** from each batch. If one output's storage is full, its share overflows into the other output(s), so an industry doesn't plug up because one good isn't being shipped.
- **No partial outputs.** Overflow is always a whole unit; if there are several other outputs, one is picked at random to receive it.
- *Idea for later:* an **economic difficulty** setting. Easy doubles outputs, Normal is the spec being worked out here, Hard doubles inputs.

**Recipes (current; may be tuned after playtesting):**

| Industry | Inputs → outputs |
|---|---|
| Sawmill | 1 Log → 1 Lumber + 1 Timber (one batch of 1.6 s) |
| Paper Mill | 2 Cordwood → 1 Paper |
| Printing House | 2 Paper + 1 Lumber + 1 Pig Iron → 1 Books |
| Iron Mine / Copper Mine | 1 Lumber + 1 Timber → 1 ore |
| Coal Mine | Superseded 2026-12-07: see the rework section (props at Small, Tools from Medium, Explosives at Large; Coal only) |
| Gold Mine | 1 Tools + 1 Rails + 1 Minecarts + 1 Timber + 1 Coal → 1 Gold Ore |
| Smelter: Pig Iron | 2 Iron Ore + 1 Cordwood → 1 |
| Stamp Mill: Raw Copper | 4 Copper Ore + 1 Cordwood + 1 Steel Billet → 1 |
| Smelter: Copper Ingots | 2 Raw Copper + 1 Coal → 1 |
| Foundry: Steel Beams + Steel Billet (co-product, decided 2026-11-29; inputs revised 2026-12-01) | 4 Pig Iron + 1 Coal → 1 Steel Beams + 1 Steel Billet (net-loss rule; one batch of 2.2 s, 400 of each per season) |
| Foundry: Minecarts | 2 Lumber + 1 Pig Iron → 1 |
| Metalworks: Tools | 1 Steel Billet + 1 Lumber → 1 |
| Metalworks: Rails | 1 Steel Billet + 1 Timber → 1 |
| Metalworks: Iron Pipes | 1 Pig Iron + 1 Coal → 1 |
| Metalworks: Copper Sheets | 2 Copper Ingots + 1 Coal → 1 (revised 2026-12-05; was 1 Copper Ingots + 1 Coal + 1 Iron Pipes) |
| Oil Field | 1 Iron Pipes + 1 Steel Beams + 1 Tools → 1 Crude Oil |
| Oil Refinery | 1 Crude Oil + 1 Iron Pipes + 1 fuel (Coal or Cordwood) → 1 Kerosene (takes either fuel, decided 2026-12-01; a ratio to balance cheap Cordwood against Coal comes later) |
| Coach Factory | 1 Timber + 1 Pig Iron + 1 Tools → 1 Stagecoach |
| Automobile Factory | 1 Iron Pipes + 1 Pig Iron + 1 Tools + 1 Kerosene → 1 Automobile |
| Grain Farm | 1 Seeds + 1 Water → 1 Grain + 1 Hay Bales (one batch of 2.5 s) |
| Orchard | 1 Seeds + 1 Water → 1 Fruit |
| Hop Farm | 1 Seeds + 1 Water + 1 Lumber → 1 Hops |
| Cattle Farm | 3 Hay Bales + 1 Grain + 2 Water → 1 Cattle |
| Dairy Farm | 6 Hay Bales + 2 Grain + 4 Water → 2 Milk + 1 Cheese (one batch of 7.5 s; unequal co-product ratio, decided 2026-12-01; Cheese comes out slower than Milk because it ages) |
| Chicken Farm | 2 Grain + 1 Water → 1 Chickens + 1 Eggs (one batch of 3.2 s) |
| Meat Packing Plant | 1 Cattle (or 1 coop rack of Chickens) + 1 Pig Iron + 1 Water → 1 Canned Meat |
| Brewery | 1 Hops + 1 Grain + 3 Water → 1 Beer |
| Stamp Mill: Raw Gold | 4 Gold Ore + 1 Coal + 2 Water + 1 Copper Sheets → 1 |
| Smelter: Gold Ingots | 2 Raw Gold + 1 Coal → 1 |

**Co-product rows rebuilt from the decided batch times (2026-12-03):** each batch makes all of its outputs at once, so co-products share one time. Changes against the 2026-11-29 table: Lumber 480 → 560 a season; Steel Billet 800 → 400; Hay Bales 240 → 360; Eggs 200 → 280; Cheese 267 → 120. A full store bends the ratio through the overflow rule (accepted). The "units per L car" column is the basis the 2026-11-29 times were set on and is in the old car sizes; the times themselves are the game values.

**Production times (decided 2026-11-29; for playtesting):** season = **15 minutes** (a year is an hour). Theoretical maximum with unlimited inputs: a seasonal producer fills **20 L cars** of its good per season; other bands scale from that. Time per unit = 900 s ÷ (trains per season × 20 × units per L car). Stores hold **20 old L-car loads** of each good; the last column gives that in units, so store sizes are fixed game values and do not move when car or tank counts change (water, crude and kerosene stores are 340 units). **Note (2026-12-06, Economy and growth):** the "20 old L-car loads" basis for stores is out of date; these store sizes are the Small size of the growth ladder, which multiplies them (Medium 2×, Large 3×), and Production and prices is restating them in tonnes.

| Band | Good | Units per L car | Trains per season | Time per unit | Units per season | Store size (units) |
|---|---|---|---|---|---|---|
| Fast | Logs | 7 | 4 | 1.6 s | 560 | 140 |
| Fast | Cordwood | 12 | 4 | 0.9 s | 960 | 240 |
| Fast | Water | 17 | 4 | 0.7 s | 1,360 | 340 |
| Fast | Seeds | 14 | 4 | 0.8 s | 1,120 | 280 |
| Fast | Coal | 15 | 4 | 0.8 s | 1,200 | 300 |
| Fast | Iron Ore / Copper Ore / Gold Ore | 18 | 4 | 0.6 s | 1,440 | 360 |
| Fast | Crude Oil | 17 | 4 | 0.7 s | 1,360 | 340 |
| Medium | Lumber + Timber (co-products) | 12 / 14 | 2 | one batch of 1.6 s | 560 each | 240 / 280 |
| Medium | Paper | 24 | 2 | 0.9 s | 960 | 480 |
| Medium | Pig Iron | 18 | 2 | 1.2 s | 720 | 360 |
| Medium | Steel Billet + Steel Beams (co-products) | 20 / 10 | 2 | one batch of 2.2 s | 400 each | 400 / 200 |
| Medium | Minecarts / Iron Pipes | 14 | 2 | 1.6 s | 560 | 280 |
| Medium | Rails / Tools | 12 / 18 | 2 | 1.9 / 1.2 s | 480 / 720 | 240 / 360 |
| Medium | Raw Copper / Copper Ingots / Copper Sheets | 18 | 2 | 1.2 s | 720 | 360 |
| Medium | Raw Gold / Gold Ingots | 12 | 2 | 1.9 s | 480 | 240 |
| Slow | Kerosene | 17 | 1⅓ | 2.0 s | 453 | 340 |
| Slow | Books / Canned Meat | 24 | 1⅓ | 1.4 s | 640 | 480 |
| Slow | Beer | 15 | 1⅓ | 2.3 s | 400 | 300 |
| Slow | Stagecoach / Automobile | 2 | 1⅓ | 16.9 s | 53 | 40 |
| Seasonal | Grain + Hay Bales (co-products) | 18 / 12 | 1 | one batch of 2.5 s | 360 each | 360 / 240 |
| Seasonal | Hops | 12 | 1 | 3.8 s | 240 | 240 |
| Seasonal | Milk + Cheese (co-products, 2 + 1 a batch) | 12 / 20 | 1 | one batch of 7.5 s | 240 / 120 | 240 / 400 |
| Seasonal | Fruit | 24 | 1 | 1.9 s | 480 | 480 |
| Seasonal | Chickens + Eggs (co-products) | 14 / 10 | 1 | one batch of 3.2 s | 280 each | 280 / 200 |
| Very slow | Cattle | 14 | ⅔ | 4.8 s | 187 | 280 |

## Industries (derived from the cargo list)
> **Superseded 2026-12-07** by the rework section's families and recipes: kept as the rollback reference.
| Industry           | Outputs                              | Inputs                                                     |
| ------------------ | ------------------------------------ | ---------------------------------------------------------- |
| Logging Camp       | Logs, Cordwood                       | –                                                          |
| Iron Mine          | Iron Ore                             | Lumber, Timber                                             |
| Copper Mine        | Copper Ore                           | Lumber, Timber                                             |
| Coal Mine          | Coal                                 | Timber / Logs (props); Tools from Medium; Explosives at Large |
| Gold Mine          | Gold Ore                             | Tools, Rails, Minecarts, Timber, Coal                      |
| Smelter            | Pig Iron, Copper Ingots, Gold Ingots | Cordwood, Iron Ore, Raw Copper, Raw Gold, Coal             |
| Stamp Mill         | Raw Copper, Raw Gold                 | Copper Ore, Gold Ore, Cordwood, Steel Billet, Coal, Water, Copper Sheets |
| Foundry            | Steel Beams, Steel Billet, Minecarts | Pig Iron, Coal, Lumber                                     |
| Metalworks         | Tools, Iron Pipes, Copper Sheets, Rails | Steel Billet, Pig Iron, Lumber, Timber, Coal, Copper Ingots |
| Oil Field          | Crude Oil                            | Iron Pipes, Steel Beams, Tools                             |
| Oil Refinery       | Kerosene                             | Crude Oil, Iron Pipes, Cordwood or Coal                    |
| Coach Factory      | Stagecoach                           | Timber, Pig Iron, Tools                                    |
| Automobile Factory | Automobile                           | Iron Pipes, Pig Iron, Tools, Kerosene                      |
| Pumping Station    | Water                                | –                                                          |
| Seed House         | Seeds                                | –                                                          |
| Grain Farm         | Grain, Hay Bales                     | Seeds, Water                                               |
| Hop Farm           | Hops                                 | Seeds, Lumber, Water                                       |
| Cattle Farm        | Cattle                               | Water, Hay Bales, Grain                                    |
| Chicken Farm       | Chickens, Eggs                       | Water, Grain                                               |
| Dairy Farm         | Milk, Cheese                         | Water, Hay Bales, Grain                                    |
| Orchard            | Fruit                                | Seeds, Water                                               |
| Meat Packing Plant | Canned Meat                          | Cattle or Chickens, Water, Pig Iron                        |
| Brewery            | Beer                                 | Water, Hops, Grain                                         |
| Town/City Station  | Passengers, Mail                     | –                                                          |
| **Freight House**  | –                                    | Any goods (see pricing below)                              |
| Sawmill            | Lumber, Timber                       | Logs                                                       |
| Paper Mill         | Paper                                | Cordwood                                                   |
| Printing House     | Books                                | Paper, Pig Iron, Lumber                                    |
