---
type: content
status: draft
stage: production
solo-essential: true
tags: [gdd/content, gdd/data]
created: 2026-12-01
---

# Goods and Production

Part of [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]] (split out 2026-12-01). Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## Production and prices rework (decided 2026-12-07; values for playtesting)
Decided in the Production and prices chat (seventh chat, 2026-12-03 to 12-07). **Supersedes, where they differ:** [[#Production rules (decided)]] and the industries table below, which stay as the rollback reference; [[#Coal as fuel (decided; updated 2026-12-07)]] is rewritten for one Coal. Working detail and sources: `06-Production/Working Record/Recipe Rework Draft.md`; model scripts: `Working Record/Scripts/prices/` (`v10.py` current, `stores.py`). Prices: [[Game Projects/Railroad Game/03-Content/Cargo Values#Prices from inputs (decided 2026-12-07; values for playtesting)|Cargo Values]].

### Basis
- **Car units (Your idea ✓):** recipes are balanced in car loads at the **15-ton reference class** and run in **whole-tonne batches**; per-tonne decimals are for balancing only, fractions live in the unit pools (Heat, Upkeep, Fertility).
- **Economy pace setting Slow / Medium / Fast (Your idea ✓):** Medium (default) is the 15-ton conversion; Slow and Fast take, recipe by recipe, the hungriest or lightest of the 10-, 15- and 20-ton conversions. (Difficulty chat owns the setting.)
- **Production in tonnes:** season output at Small = the good's load in a 15-ton-class car × 20 × the band's trains a season: **Fast 4, Medium 2, Slow 1⅓, Seasonal 1, Very slow ⅔**. The growth ladder multiplies the rate (Medium 1.5×, Large 2×). Examples at Small: Iron Ore 1,040 t, Coal 800 t, Pig Iron 520 t, Kerosene 283 t, Canned Meat 180 t, Cattle 144 t.
- **Feeder target:** one small consumer needs **1–2 small suppliers** of each main input (heavy-ore mills about 2). Every chain below lands there.
- **Input kinds:** material, fuel (Heat), supply (1 t lasts 10 t of output), minor ingredient.
- **Classes (Your idea ✓):** Grain (wheat, barley, oats, corn, rye), Hay Bales, Fruit, Produce, **Fibre (Cotton in the South, Flax in the North; 2026-12-07)**: one price and one store each; the map picks the kind; loose Grain kinds never mix in a car (sacked may).
- **Swaps (Your idea ✓):** an input may name alternatives in yield-equivalent amounts whose path values sit within 20%; **a recipe is available on a map if any one alternative can be supplied.** Fuels are exempt from the 20% check (below).
- **Multi-feed rule (2026-12-07):** a consumer whose main input has two or more feeds may run **one band faster**, with its 1–2 supplier target counted per feed (the Cannery at Slow takes about 2 Cattle Ranches + 2 Hog Farms).
- **Lines unlock with size** (Small, Medium, Large); industries and settlements **never shrink**.

### Families
| Family | Industries |
|---|---|
| Raw producers (beginner routes; no inputs) | Logging Camp (Logs, Cordwood), Pumping Station (Water), Seed House (Seeds), Limestone Quarry (Limestone), Brickyard (Bricks; kiln fuel) |
| Mines (shared supply set that grows with size, Your idea ✓) | Iron, Copper, Silver-Lead, Coal, Gold, Zinc; Oil Field (drilling) |
| Mill | Stamp Mill: Raw Copper (Small), Raw Gold (Medium) |
| Smelter (one industry, up to five lines, Your idea ✓) | Pig Iron (S), Copper Ingots (M), Lead and Silver (L), Gold Ingots (where Raw Gold exists) |
| Foundry and Metalworks | Foundry: Steel Billet + Beams, Minecarts (M); Metalworks: Iron Pipes, Tools and Rails (M), Copper Sheets |
| Forest products | Sawmill, Paper Mill, Printing House, Charcoal Kiln |
| Farms and ranches | Grain Farm, Orchard, Hop Farm; Cattle Ranch, Dairy (Milk; Cheese line), Chicken Farm, Hog Farm; Sheep Ranch, Fibre Farm (Cotton or Flax) |
| Food works | Cannery (Canned Meat; Canned Fruit line), Brewery, Distillery, Soap Works, Refinery |
| Factory trades (a generic Factory that spawns named trades, Your idea ✓) | Machine Shop, Cooperage, Furniture Works, Implement Works, Brass Works, Coach Works, Automobile Works, Textile Mill |

### Recipes (Small size; tonnes unless noted)
| Industry or line | Inputs | Supplies / minor | Outputs | Band |
|---|---|---|---|---|
| Sawmill | 3 Logs | – | 1 Lumber + 1 Timber | Medium |
| Paper Mill | 2 Cordwood | – | 1 Paper | Medium |
| Printing House | 2 Paper | type metal Lead / Pig Iron (minor); Tools enhancer | 1 Books | Slow |
| Charcoal Kiln | 10 Cordwood | – | 3 Charcoal | **Fast** |
| Smelter: Pig Iron | 7 Iron Ore + 3 Charcoal (or Coal in Heat-equal amount) + 2 Limestone | – | 4 Pig Iron | Medium |
| Foundry: Steel | 3 Pig Iron + 1 Coal | – | 1 Steel Billet + 1 Steel Beams | **Slow** |
| Foundry: Minecarts | 2 Lumber + 1 Pig Iron | – | 1 Minecarts | **Slow** |
| Metalworks: Tools | 10 Steel Billet + 2 Coal | Lumber (handles) 1 | 10 Tools | Medium |
| Metalworks: Rails | 1 Steel Billet + 1 Timber (the ties, Your idea ✓) | – | 1 Rails | Medium |
| Metalworks: Iron Pipes | 9 Pig Iron + 1 Coal | – | 8 Iron Pipes | Medium |
| Stamp Mill: Raw Copper | 13 Copper Ore + 3 Water + 3 Heat (any fuel) | Tools (stamp shoes and dies) | 3 Raw Copper | Medium |
| Smelter: Copper Ingots | 3 Raw Copper + 1 Heat (any fuel); flux Iron Ore / Limestone | – | 2 Copper Ingots | Medium |
| Metalworks: Copper Sheets | 4 Copper Ingots + 1 Coal | – | 4 Copper Sheets | Medium |
| Smelter: Lead and Silver | 16 Silver-Lead Ore + 4 Heat (Charcoal or Coal) + 4 Limestone | Zinc (yield enhancer) | 4 Lead + 1 Silver | Medium |
| Stamp Mill: Raw Gold | 4 Gold Ore + 2 Water + 1 Heat (any fuel) | Copper Sheets / Zinc (plates) | 1 Raw Gold | **capped at 2 cars a season (24 t)** |
| Smelter: Gold Ingots | 2 Raw Gold + 1 Heat (Charcoal or Coal) | – | 1 Gold Ingots | **capped at 1 car a season (12 t)** |
| Machine Shop | 2 Steel Billet + 2 Pig Iron + 1 Heat (Charcoal or Coal) | Tools 0.2 | 3 Machinery (one machine) | Medium |
| Machine Shop: family machine | 2 Steel Billet + 2 Pig Iron + 1 Heat + **1 sample good** (any output of the industry type the machine is for) | Tools 0.2 | 1 family machine (3 t) for that industry type | Medium |
| Refinery | 33 Crude Oil + 3 Coal | Iron Pipes 0.3; Tallow minor in the Lubricating Oil line | 25 Kerosene (S) + 4 Gasoline (L) + 1 Lubricating Oil (M) | Slow |
| Grain Farm | 1 Seeds + 4 Water | Fertilizer slot | 2 Grain + 2 Hay Bales | **Medium** |
| Orchard | 1 Seeds + 1 Water | Fertilizer slot | 1 Fruit | Seasonal |
| Produce Farm | 1 Seeds + 1 Water | Fertilizer slot | 1 Produce (class: potatoes, beans; a town food; no freshness bonus) | Seasonal |
| Zinc Mine | – (props, then Tools, then Minecarts) | Blasting slot | Zinc (ore; lead-line and Raw Gold yield enhancer, Brass Works material) | Fast |
| Hop Farm | 1 Seeds + 1 Water | Lumber (poles) 0.1 | 1 Hops | Seasonal |
| Cattle Ranch | 9 Grain + 5 Hay Bales + 5 Water | – | 11 Cattle (head, 0.45 t) + Manure | **Slow** |
| Dairy: Milk | 7 Hay Bales + 3 Grain + 2 Water | – | 5 Milk + Manure | Seasonal |
| Dairy: Cheese (line) | 10 Milk, from the Dairy's own milk | – | 1 Cheese | **capped at about one car a season** |
| Chicken Farm | 16 Grain + 4 Water | – | 3 Eggs + 1 Chickens + Manure | Seasonal |
| Hog Farm | 3 Grain + 1 Water (counts the young hogs' starting weight, as the cattle recipe does) | – | 1 Hogs + Manure | **Slow** (hogs reached market in under a year) |
| Cannery: Canned Meat | 33 Cattle + 3 Water (swaps per 3 lots: 11 Cattle, 5 coop racks of Chickens, or about 3.5 t Hogs, or about 9 t Sheep) | Pig Iron (cans) 0.9 | 9 Canned Meat + 1 Bone Meal + 1 Tallow; **Tallow from cattle and sheep batches only** (hogs gave lard), so hog and chicken batches make Canned Meat + Bone Meal | **Slow** (multi-feed rule; was Very slow) |
| Cannery: Canned Fruit (line) | 4 Fruit + 1 Water | Pig Iron (cans) 0.3 | 4 Canned Fruit | Slow |
| Brewery | 1 Grain + 2 Water | Hops 0.05; Barrels (from Medium) | 2 Beer | Slow |
| Distillery | 5 Grain + 3 Water + 1 Heat (Cordwood or Coal) | Barrels (from Medium) | 3 Whiskey | Slow |
| Soap Works | 2 Tallow + 1 Cordwood (ash for lye) | – | 2 Soap | **capped at about one car a season** |
| Brickyard | clay on site + kiln Heat (Cordwood or Coal), about 1 Coal per 7 t | – | Bricks | Medium |
| Cooperage | 5 Lumber | Pig Iron (hoops) 0.4 | 4 Barrels | Seasonal |
| Furniture Works | 3 Lumber | Pig Iron (hardware) 0.1 | 2 Furniture | Slow |
| Implement Works | 2 Steel Billet + 1 Lumber | – | 2 Farm Implements | Slow |
| Brass Works | 7 Copper Ingots + 6 Zinc + 1 Coal | – | 7 Brass Goods | Slow |
| Coach Works | 3 Lumber + 1 Timber + 1 Pig Iron (iron bands, tires, fittings; Leather later) | – | 4 Stagecoaches (about 1.13 t each) | Slow |
| Automobile Works | 3 Steel Beams + 2 Pig Iron | Copper Sheets (radiators, brass fittings) 0.2 | 5 Automobiles | Slow |
| Sheep Ranch (2026-12-07) | 6 Hay Bales + 1 Water | – | 1 Wool + 1 Sheep (value split 2:1 toward Wool; Wool is the main good: about 180 t of each a season at Small) | **Seasonal** (shorn once a year) |
| Fibre Farm: Cotton or Flax (2026-12-07) | 2 Seeds + 8 Water | – | 1 Fibre | Seasonal (one harvest) |
| Textile Mill (2026-12-07) | 2 Wool **or** 1.5 Fibre, + 2 Heat (any fuel: Coal 1 t, Cordwood 2 t), per tonne of Cloth; batch: 4 Wool or 3 Fibre + 4 Heat → 2 Cloth | – | 1 Cloth | **Seasonal** (multi-feed rule: Wool and Fibre) |

### Gold (decided 2026-12-07)
- **Gold is the richest load per car, not the top chain per season** (user: gold takes far less hauling; a constant gold train is not intended). The chain is capped so it makes **one Gold Ingots car a season** at Small: **Gold Mine about 8 cars (about 100 t)**, Stamp Mill Raw Gold line **2 cars (24 t)**, Smelter Gold Ingots line **1 car (12 t)**; the growth ladder multiplies the caps (2 ingot cars at Large). The chain earns about $25,600 a season at Small from about 11 car loads (an ingot car about $10,900), against the copper chain's about $214,000 from about 280 car loads.

### Machinery and machine slots (decided 2026-12-07)
- **General Machinery:** the Machine Shop's base recipe; machines count by number, about 3 t each (4 to a 15-ton flat).
- **Family machines (Your idea ✓):** the same recipe **plus one sample good**, which is used up in the recipe. The sample is **any output of the industry type the machine is for** (e.g. Lumber or Timber for Sawmill Machinery; the mine's ore for that mine's machinery), so the family machine shows what the industry is actually getting, not just crated machines. Priced by the model with the sample counted as an input.
- **Machine slots are per industry, not per output (Your idea ✓):** **Small → Medium: 1 general Machinery; Medium → Large: 2 general Machinery + 1 family machine.** Replaces Economy and growth's "1 slot per output type, doubling at Large".
- Farms keep **Farm Implements** (Implement Works) as their machine good.

### Mines, the Oil Field and supplies by size
- **Supplies grow with size (Your idea ✓; table revised 2026-12-07):** an industry runs at the size whose number of supplies is met (Progression and Economy).

| Mine | Small | Medium adds | Large adds |
|---|---|---|---|
| Iron, Copper, Zinc | Timber / Logs (props; the mine brought its own tools) | Tools | Minecarts |
| Silver-Lead | props | Tools | Minecarts, hoist fuel (Coal / Cordwood) |
| Coal | props | Tools | Minecarts |
| Gold (capped, see Gold) | props | Tools | Minecarts, Rails, hoist fuel (Coal / Cordwood) |
| Oil Field | Iron Pipes (casing) + derrick Timber (Steel Beams a late swap) | Tools | boiler fuel |

- **Explosives are an enhancer, not a supply (Your idea ✓, 2026-12-07):** see Enhancers (Blasting slot).
- **Tools are required** only where they are the main wear item: mines (from Medium), the Oil Field (from Medium) and the Stamp Mill (Tools replace its Steel Billet). Elsewhere Tools are an enhancer.
- **Oil Field:** Iron Pipes (casing) + derrick Timber, with Steel Beams as a late swap (steel derricks spread from the late 1920s).
- **Coal Mine:** **Coal only.**

### Fuel and heat
- **Heat pool (Your idea ✓):** fuel converts at drop-off into Heat units at hidden per-kind rates; the player sees only the fuel pile drop. **Coal 2 Heat a tonne, Charcoal about 1.9, Cordwood 1.**
- **Fuels follow period practice (Your idea ✓):** "if it needed coal it needs coal; if it used charcoal it can use charcoal."

| Takes | Recipes |
|---|---|
| Coal only | Foundry (Billet, Beams), Copper Sheets, Refinery |
| Charcoal or Coal | Pig Iron, Lead and Silver, Iron Pipes, Machine Shop, Tools, Gold Ingots |
| Any fuel | Stamp Mills, Copper Ingots |
| Cordwood or Coal | Distillery, Brickyard |
| Cordwood as an ingredient | Soap Works (ash), Charcoal Kiln |

- **Fuels are exempt from the 20% swap check:** per Heat unit Charcoal pays about three times Coal, but per car they pay alike (Coal about $211, Charcoal about $191, Cordwood $100); a charcoal-fed industry simply needs about three times the fuel cars. Recipes are priced on the fuel listed above.

### One Coal (Your idea ✓)
- **One Coal good** (since 2026-12-07; the separate fuel grade was dropped): **Coal** serves industries, engines and steam equipment (platform cranes, steam pumps); steam equipment starts on Coal deliveries.
- **Coal Mine:** one store, **one loading track with two chutes** (like the ore mines; replaces the two-track tipple).
- **Coaling stations take Coal and pay its market price ($21/t), and coal there only goes into tenders** (no cycling). Fuel stops pay the fuel's own market price (Cordwood $10 at Woodsheds).
- **Pre-stocked Coal: 1.4 t**, one full Bell's Gap tender (the bigger coal starter's tender; San Juan's bunker holds 1.2 t), across the hub and generated coaling towers (slider stays). Coal is no longer locked behind Cattle: a Small Coal Mine needs only props.
- **Engine draw is small:** station draw = active burn ÷ carried share (2.86× tenders, 3.23× bunkers). Per hour of play at typical pace: Bell's Gap 0.28 t, C-19 0.66 t, K-28 0.99 t, K-36 1.29 t, K-37 1.54 t (twice at full steam); a season is 15 minutes, so a K-36 draws about 0.3 t a season against a Small Coal Mine's 800 t. Checked against history: the D&SNG burns about six tons a round trip, about a ton an hour, and the C&TS Chama–Cumbres climb 2–3 tons in about an hour. **Coal Mine output is sized on industries alone.**

### Enhancers
- **Optional; a flat boost while stocked; used up with output; boosts never stack.** One **Upkeep** slot per industry (Your idea ✓, shared); crop farms take a **Fertilizer** slot instead; mines, the Limestone Quarry and the Oil Field take a **Blasting** slot instead (2026-12-07). An industry never takes the enhancer it makes.
- **Each enhancer has its own boost; a mixed store gives a blended boost (boost contribution, Your idea ✓).**

| Slot | Enhancer | Boost | E (car loads a season per boosted industry, Small) |
|---|---|---|---|
| Upkeep | Tallow (early stand-in, Your idea ✓; from the Cannery's cattle and sheep batches only) | +10% | **2** |
| Upkeep | Tools | +25% | 4; **10** at the Smelter and Foundry (loop) |
| Upkeep | Lubricating Oil (late, Refinery Medium) | +30% | about 1.6 (2.5 Upkeep a tonne); **10** on the Tools line (loop) |
| Fertilizer | Manure (ranch and dairy surplus, about 1 t per t of livestock or milk; loose) | **+15%** (2026-12-07; was +10%) | **10** on feed farms (loop return about 0.5); 4 on orchards, hop farms and produce farms |
| Fertilizer | Bone Meal (Cannery; sacked, never with food) | +25% | **2** (1 on non-feed farms) |
| Fertilizer | **Lime: Limestone from the Quarry** (ground limestone, the period agricultural lime; no new good) | **+10%** | 4 (no loop) |
| Blasting | **Explosives** (dynamite; from the transfer stations only, about $150/t) | **+25%** | **2** (no loop: off-map supply) |
| Yield | Zinc (raw; lead line and Raw Gold) | yield | never required |

- **E rule (Your idea ✓):** **default 4**; **lowered for scarce enhancers** so one supplier keeps about one industry boosted; **raised to 10** on the biggest-return use in any loop over 0.8 (counting material, fuel and boost links, so loops inside loops are caught). Checked returns: Manure about 0.33 at E 10 (0.83 at E 4), Bone Meal about 0.2, Tallow through the ranches about 0.05.
- **Player-facing:** "most enhanced industries use about 4 cars of their enhancer a season; scarce ones like Tallow, Bone Meal, Lubricating Oil and dynamite use fewer, and plentiful Manure about 10."
- **Tools on the Tools line:** none (an industry never boosts itself).

### Stores (replaces 20 old L-car loads)
- **Every goods store holds one long train at Small: 300 t dry (matches the 300 t growth slots; Your idea ✓) or 350 m³ liquid** (the Uintah kerosene train is 340.7 m³), input and output alike, multiplied by the growth ladder:

| Step | Dry goods | Liquids |
|---|---|---|
| Small | 300 t | 350 m³ |
| 1.5× | 450 t | 525 m³ |
| Medium (2×) | 600 t | 700 m³ |
| 2.5× | 750 t | 875 m³ |
| Large (3×) | 900 t | 1,050 m³ |

- **Enhancer slots** hold one season of E at Small on the same ladder (e.g. Tools 4 cars, Manure 10, Tallow 2). The **Heat slot** is a goods input store.

### New goods and cargo notes
Bone Meal (sacks; packaged; never with food), Manure (loose bulk), Produce (sacked or crated, about 13 t a car), Explosives (dangerous goods), Tallow (barrels only: changed 2026-12-07 in the Tank cars chat, since tallow sets solid and the tank lineup has no heated cars; Lubricating Oil also barrels only, as delivered for machines), Charcoal (bulky, about 3.3 t a 15-ton car), Hogs, Barrels, Furniture, Farm Implements, Brass Goods, Zinc, Wool (bales), Sheep (stock cars), Fibre (Cotton or Flax bales), Cloth (bolts, boxed). Flour and the Flour Mill are skipped. Car details: Freight cars handoff.

## Cargo (your list)
Not extensive or exhaustive. Prices are under [[Game Projects/Railroad Game/03-Content/Cargo Values#Cargo values|Cargo values]]; recipes and ratios under [[#Production rules (decided)]]; car loads under [[Game Projects/Railroad Game/03-Content/Rolling Stock#Loading table (current spread; values can still be tuned)|Loading table]].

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
> **Superseded 2026-12-07** by [[#Production and prices rework (decided 2026-12-07; values for playtesting)]]: kept as the rollback reference.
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

## Firewood (decided)
- Tenders are stocked with **chopped firewood**, not whole cordwood.
- The **Woodshed** takes **1 Cordwood → 200 Firewood** (~5 kg a piece) and stores up to **2,000 pieces**. **Kept at 2,000 pieces, about 10 t (decided 2026-12-06, the user's):** wood is cheap and quick to process and Woodsheds are meant to be small, even though a full SV No. 18 tender now takes about 8.8 t.
- **Firewood can't be loaded on cars or sold.** It's only for stocking tenders.
- **Cordwood deliveries to the Woodshed pay** like any other delivery, because firewood can't be resold.
- **Refilling a water tower does not pay**, and **water drawn from a tower is worth $0** wherever it is delivered (decided 2026-12-06; Mechanics A4). Coal delivered to a coaling station pays its market price, $21/t (see Coal as fuel); it can only be taken out into tenders, so players can't deliver it, reload it and deliver it again.
- Loading a tender with firewood must **not** mean hand-carrying hundreds of pieces. **Method (decided 2026-12-06, the user's): each grab at the Woodshed takes 2 pieces, building an armful of up to 10 pieces (about 50 kg)**, which is loaded into the tender or bunker; **holding the button keeps it going at about 20 pieces a second** (two armfuls a second): a full SV No. 18 (about 700 pieces of active wood) in about 35 s from empty, small wood engines in a few seconds to about 15 s. Firing stays one piece per action. Each armful goes into the active pool and **adds the passive share alongside it** (1.5× the armful on tender engines, about 1.17× on onboard engines; Mechanics, "Real tender loads"), so the stack grows at its real rate while the work stays the same. A player may also carry an armful straight to the firebox; the fire is still fed one heat unit at a time, so it gains nothing. No wood chute (decided 2026-12-06): wood was almost always hand-stacked, period chute and drop-rack loaders never caught on, and wood would jam in a chute.

## Coal as fuel (decided; updated 2026-12-07)
- **One Coal good** serves industries, engines and steam equipment (see "One Coal" in the rework section above).
- **Coal feeds the steam equipment (decided 2026-12-02):** platform cranes, the Pumping Station pump and the Oil Field and Oil Refinery rack pumps run on Coal delivered to the site. Steam unlocks when the first unit of Coal is produced (see Mechanics, E2b).
- **Coaling stations take Coal and pay its market price ($21/t)**; coal there can only be taken out into tenders, so players can't deliver it, reload it and deliver it again. Cordwood at the Woodshed pays $10/t the same way.
- **Pre-stocked fuel (decided 2026-11-29; amount 2026-12-07):** the starting hub's coaling tower starts stocked; across it and any other generated coaling towers there's **1.4 t of Coal** (one full Bell's Gap tender), adjustable by a slider and tuned in playtesting. Stations the player builds start empty. The hub's **Woodshed** and the **Woodsheds at wood industries** start full. Coal can't be bought: pickups stay free and only deliveries pay. A Small Coal Mine needs only props, so coal supply can start early.

## Freight House pricing
- The Freight House accepts **any goods**.
- **End-of-chain products** (nothing uses them as an input) sell for **full value**: Books, Stagecoach, Automobile, Canned Meat, Beer, Milk, Cheese, Eggs, Fruit, Gold Ingots.
- **Anything that another industry uses as an input** sells for **10% less** than delivering it to that industry (e.g. Cattle, Lumber, Kerosene, Copper Sheets).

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

## Period and sense check (research)
**Fits well:** Raw Gold needing Copper Sheets (amalgamation plates); copper via stamp mill then smelter; Pig Iron from cordwood (charcoal iron); canned meat needing iron (tinplate cans); mines needing lumber/timber; hops needing lumber (hop poles); stagecoaches; wood-pulp paper from the late 1860s.

**Settled:** Logging Camp (not Lumber Yard); Iron Pipes (not Steel); Petroleum renamed **Kerosene** (the main refinery product of the period); Wagon renamed **Stagecoach**; Automobile kept as late game.

**Steel Beams:** fine for the later part of the period. Bessemer steel beams were used in Chicago's Home Insurance Building (designed 1883, completed 1885).
