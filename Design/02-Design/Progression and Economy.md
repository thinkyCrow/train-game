---
type: design
status: draft
stage: pre-production
solo-essential: true
tags: [gdd/design, gdd/economy]
created: 2026-11-26
---

# Progression and Economy

## Progression types
- [x] **XP / level:** unlocks the right to **buy** better locomotives and rolling stock. XP affects buying only; players can haul with any suitable engine or car, so a higher-level player can share stock with a player who hasn't unlocked it.
- [x] **Money:** buys engines, rolling stock, engine houses, water towers, coaling towers and woodsheds. Fuel and water are free by default.
- [x] **Delivering materials:** industries are only locked by their input requirements. An industry only accepts the inputs it needs (e.g. cut lumber, not logs), so raw materials must go through processing industries first. Delivering keeps the chain producing.
- [x] **Town and industry growth is indirect (decided 2026-12-06, Your idea ✓):** players grow settlements and industries only through their deliveries; they never place buildings or choose what gets built. Players grow towns, they don't build them. The growth rules (sizes, steps, what each takes) are being worked out in the Economy and growth chat.
- **Unlocks carry between games** through the player profile; trains, rolling stock and cash don't (see [[02-Design/Multiplayer and Social Design|Multiplayer and Social Design]]).

## Starting kit
The player starts with a **free engine and $2,000 starter cash**, and **no free cars** (decided 2026-11-29), so they pick their own path. **Starter choice (decided 2026-12-02):** any level 1 engine priced from 25% below the level 1 median up to the median ($4,988–6,650): **Bell's Gap No. 1** (coal), ***Eureka*** (wood), ***Bully Boy*** (wood) or ***San Juan*** (coal). The Porter 0-4-0ST, *Glenbrook* and *Mountaineer* are buyable from level 1; *Mountaineer* is the premium model of the period. If engine prices change, recheck the band edges (Bell's Gap is $12 inside; *Bully Boy* and *San Juan* sit on the median). Replaces the two-starter choice of 2026-11-28 (Porter 8-ton or Bell's Gap No. 1). Prices are in [[03-Content/Purchase Prices|Purchase Prices]].
- **Clearing tools from the start (decided 2026-11-28):** an axe or saw (trees, brush, bushes) and a pick axe (rocks), free to get and use, for clearing large debris from track paths.

## Time
No in-game clock. A **day/night cycle** exists for immersion only.
- **Day/night cycle (decided 2026-11-30):** one cycle per 15-minute season, independent of the calendar: about **9 min day, 1 min dusk, 4 min night, 1 min dawn**. Settings: turn it off, or lock a constant time of day. Frequency may be revisited.

## Industry loading upgrades (decided 2026-11-30; path and yardstick revised 2026-12-02 and 2026-12-03)
- Platform cranes upgrade **globally**: one **industry level** shared by every industry on the map, independent of player level, with **industry points: 1 point per unit delivered to any industry** (only player deliveries count: goods supplied from off the map never earn industry points, decided 2026-12-06) (Passengers and Mail count). When the industry level rises, every industry moves up a tier at once. In multiplayer, 1 industry point is earned per N individual points (N = players in the game); when a player joins or leaves, the progress toward the next point is scaled, keeping the same fraction (3 of 4 with four players becomes 2.25 of 3 with three; decided 2026-12-09, Your idea ✓).
- **Path (revised 2026-12-05; was arrangement E):** five tiers; each makes the cranes stronger (a higher maximum lift) or adds a crane: 2 × 1 t, 2 × 2 t, 3 × 2 t, 4 × 2 t, 4 × 3 t; never more than four cranes on a platform. Tiers are placed by the **strongest engine available at each level**, not by engine size class.

| Tier | Platform | Throughput, hand / steam | Industry points | Arrives about |
|---|---|---|---|---|
| H1 | 2 hand cranes, up to 1 t per lift | 8.7 / 10.0 t/min | 0 | start |
| H2 | 2 cranes, 2 t | 16.7 / 19.2 t/min | 30 | level 3 |
| H3 | 3 cranes, 2 t | 25.0 / 28.9 t/min | 1,000 | level 12 |
| H4 | 4 cranes, 2 t | 33.3 / 38.5 t/min | 2,400 | level 18 |
| H5 | 4 cranes, 3 t | 47.7 / 55.0 t/min | ~6,500 | level 29 |

- **Steam is one optional upgrade, unlocked when the first unit of Coal is produced** (by any player; global). From then on, Coal delivered to any industry speeds up its cranes or its pump (platform cranes, Pumping Station, Oil Field rack, Oil Refinery rack); without coal the site works by hand or gravity. There is no second steam tier. Cycle times, coal use and depots: Mechanics, E2b.
- **Loading yardstick (decided 2026-12-02; measured in tonnes, not cars):** an engine's yardstick train is **70% of its 2% hauling benchmark**; goods are 62% of that; fill time = goods ÷ crane throughput. **Targets:** about **6 minutes** for a matched train, **7–8 minutes** for a struggle; a smooth early game, with the struggle at the very end. Replaces the S / M / L / XL reference trains counted in cars and the 3–7.5 minute band.

| Levels | Strongest engine (2% benchmark) | Yardstick train | Goods | Tier | Fill by hand | Fill on steam |
|---|---|---|---|---|---|---|
| 1 | starters (69–128 t) | 48–90 t | 30–56 t | H1 | 3.5–6.5 min | – |
| 1–2 | *Mountaineer*, DSP&P No. 51 (166–170 t) | 116–119 t | 72–74 t | H1 | 8.3–8.5 min | – |
| 3–7 | C-19 (219 t) | 153 t | 95 t | H2 | 5.7 min | 4.9 min |
| 8–11 | SV 10-26-E, C-18 (220–230 t) | 154–161 t | 95–100 t | H2 | 5.7–6.0 min | 4.9–5.2 min |
| 12–17 | Climax C 50-ton three-truck (367 t) | 257 t | 159 t | H3 | 6.4 min | 5.5 min |
| 18–27 | White Pass No. 69 (462 t) | 323 t | 201 t | H4 | 6.0 min | 5.2 min |
| 28 | K-36 (522 t) | 365 t | 227 t | H4 | 6.8 min | 5.9 min |
| 29–30 | Uintah Nos. 50/51 (643 t) | 450 t | 279 t | H5 | 5.8 min | 5.1 min |

Fills (five tiers and the re-anchored crane times, 2026-12-05) use full lifts at each tier's maximum and the recalculated benchmarks (full boiler output; geared engines at 75% of boiler pressure from 2026-12-05, which lowered the level 12–17 fill from 7.3 min and made the K-36 the strongest engine at level 28 in place of the Lima Shay 70-3). Steam needs the first-coal unlock, expected around levels 8–10. The level 1–2 buyable engines above the starters take about 8.3–8.5 minutes until H2 arrives at 30 points: **accepted (decided 2026-12-11)**, since they are stronger engines pulling longer trains within the starter class; the 30-point H2 threshold stays.

## The map
- **Map sizes (decided 2026-12-12):** square, 4, 16 or 32 km a side, picked by a setting; 16 km in 1.0, 32 km a stretch goal; ground roughness is a setting of its own ([[03-Content/Level and Content Design|Level and Content Design]], "Map sizes and terrain"). The smallest keeps the **16 km² minimum**, large enough to make several towns or cities relevant.
- **Map direction (user, 2026-12-01):** rolling hills with a mix of grades; bigger maps with wide open stretches for flat-out running; a few pre-generated, somewhat curated maps plus a map generator. A map session is needed: the level curve's trip times (15–20 min starter, 30–60 min mountain) may not fit 16 km².
- **Industry variety should scale down by default**, with players opting in to the full variety, so new players aren't overwhelmed and industries don't feel crowded or too close together. Method: **presets** (e.g. starter / standard / full).
- **Every chain must be completable:** no missing prerequisites for higher-tier products.
- Concern is **town density**: towns shouldn't sit too close together. **3–4 towns** on the map (the 4 km map; 6–8 on 16 km and 10–12 on 32 km, decided 2026-12-12: [[03-Content/Level and Content Design|Level and Content Design]], "Map generator").
- **Minimum spacing rules** for map generation: town to town, producer to consumer, and between any two industries. Presets change how many industries appear, not the spacing. Exact distances TBD.
- Some water towers, coaling towers and woodsheds are generated, only at major train yards, major production hubs and remote passing loops. Coaling towers are initially only at the starting train yards. Coaling towers and woodsheds start with some fuel (woodsheds much more than coaling towers). Water towers start full, visibly drop when used and refill over time.

## Resources
| Resource | Earned / obtained from | Spent on |
|---|---|---|
| **Money** | Starter cash; cargo deliveries; passenger fares on arrival; selling trains and rolling stock | Engines, rolling stock, engine houses, placeable buildings, repairs (if on) |
| **XP** | Deliveries (alongside the cash payment); a small amount from refueling and watering, secondary to deliveries | Unlocks buying rights |
| **Cargo** | Industry output stores (free to pick up) | Delivered to industries for money |
| **Fuel** | Cordwood (Logging Camp, delivered to the Woodshed) and Coal (Coal Mine, delivered to coaling towers, which fill tenders only); both deliveries pay (Cordwood $10/t, Coal $21/t); free to take by default | Firebox |
| **Water** | Pumping Station, delivered to water towers; free to take by default | Boiler |
| **Track** | Free | – |

## Payment
```
payment = amount delivered × price × (1 − penalties)
```
- **Price (decided 2026-12-07):** set from the good's inputs ([[03-Content/Cargo Values#Prices from inputs (decided 2026-12-07; values for playtesting)|Cargo Values, "Prices from inputs"]]) and quoted per tonne; a lot pays the price × its weight, and bulk goods, logs, rails, beams and pipes are paid by the ton (2026-12-05). Stagecoach and Automobile are priced each, passengers by the head ($20 base fare) and mail by the sack ($6). Replaces the price tiers of 2026-11-28. How much fits on each car is in Rolling Stock.
- **Freight House:** what it accepts and what it pays is in [[03-Content/Goods and Production|Goods and Production]], "Freight House pricing".
- **Distance** costs the player through fuel and water use, not through the payment. **Pay by distance weighed and dropped (2026-12-06, Your idea ✓):** a 16 km² map gives straight-line hauls of only about 0.3–3.5 mi, too short for a mileage rate to carry the pay without inflating it; goods are paid by their own prices alone. Fuel and water cost nothing to take; fuel deliveries pay the fuel's own market price (Cordwood $10/t, Coal $21/t; 2026-12-07).
- Damaged or lost cargo reduces payment (if cargo damage is on).
- **Mishandling penalties (decided 2026-12-06, Your idea ✓):** goods that need a roof but ride in an open car (flat or gondola) pay **20% less** (weather); perishables (Fruit, Eggs, Milk, Cheese, Beer) carried in anything but a reefer pay **20% less** (spoilage). The two **add**, so the most a load can lose is 40%: Fruit on a flat pays 60% of its price. The waybill shows each penalty. Which goods need a roof and which cars carry what: Rolling Stock, "Car types and what they carry".
- **Passengers** pay on arrival, the same as cargo. No time limit.
- **Open observation car (decided 2026-12-06, Your idea ✓):** its passengers pay **nothing unless the train passes through at least one scenic area** between boarding and arrival; the fare is the base fare **×1.5 after one area, ×2.25 after two and ×3 after three** (three is the most that counts; Your idea ✓: the car comes mid to late game and the detours have to be planned, so a full tour is the best-paying passenger trip. **Steps set 2026-12-09** (vault audit, decision 16): ×1.5 / ×2.25 / ×3 was chosen first on 2026-12-06, then lowered to ×1.5 / ×2 / ×2.5 the same evening; after parlors went to ×2.5 on 2026-12-07 the lower steps only tied a big parlor, so the first steps were restored: a full tour of 48 seats pays $2,880 against $2,400 for a big parlor, about 1.2×). Every map has at least three scenic areas. Each area counts once per trip (no double dipping), and the ride may end back at the station it left from. The bonus applies only to the observation car's own passengers. Which areas count, and how many a map gets, are picked at map generation (Map and world design). Replaces the scenery bonus on a mileage rate.

## Industry and settlement growth (Economy and growth chat, 2026-12-06)

- **Indirect** (decided): players grow industries and settlements only through deliveries (see "Progression types").
- **Sizes and release stages** (decided by the Roadmap chat, Scope and Roadmap): industries Small → Medium → Large, settlements Village → Town → City, each with two smaller steps between sizes; Early Access goes to Medium and Town, the rest comes at 1.0.
- **Running size follows the supplies on hand (decided 2026-12-06, Your idea ✓):** each size adds supply slots, and an industry runs at the size whose **number** of supplies is met. Example, a mine: 2 supplies at Small, 3 at Medium, 4–5 at Large; with 2 supplies stocked it runs at the Small rate, with 3 at the Medium rate, and with every slot filled at the Large rate. A grown industry is never locked out: missing the bigger size's extra supplies only drops it to the smaller rate. The slots and counts per industry come from the recipe rework (Production and prices).
- **Growth deliveries unload where they make sense on the site (decided 2026-12-06, Your idea ✓):** logs into a log pond, loose goods into a track hopper or dump pit, packaged goods onto a platform, livestock into a pen, and so on; no single growth depot. The receiving points belong to the industry layouts (Industries).
- **Layouts (decided 2026-12-06, Your idea ✓):** each industry site and each settlement has premade spots for its upgrade buildings (for settlements: new buildings, the split depots, longer platforms, the hub), holding a placeholder until the upgrade arrives, with a short load / unload track where the building needs one. **Players cannot build on these spots** (track or buildings). Industries; Map and world design.
- **Off-map supply (decided 2026-12-06, Your idea ✓):** a trickle into industries stays, its rate following the industry's size: enough inputs for **about 10% of the industry's seasonal output** at its current size (working value), and **never more: the trickle stops topping up once it has supplied that much** (decided 2026-12-06, Your idea ✓), so it is a small head start, never something to rely on, and running inputs yourself always pays better; it never grows an industry and earns no industry points. **Two transfer stations** on opposite edges of the map (e.g. east and west; placement: Map and world design). **Explosives** (dynamite) come from the transfer stations: players pick them up there and are paid the base $/t on delivery to a mine, like any other good (industry points and XP as usual).
- **Growth categories (decided 2026-12-06, Your idea ✓):** growth is paid for in category slots, not lists of named goods. Each slot is a tonnage of **any** good in its category, and the rest may be any mix. **Diversity minimum (decided 2026-12-06, Your idea ✓):** the first **50 t** of each slot (a little over three 15-ton cars) must come from a good not already used for another slot's minimum in that category, so a category with two slots needs at least two different goods, 50 t each; the remainder of every slot may be anything in the category. The 50 t minimum stays fixed whatever the slot size, so players always deliver at least a little of several goods. **Slot tonnage is the pace control:** a slider, default 300 t, **never below 50 t** (the minimum sets the floor; decided 2026-12-06, Your idea ✓). **Building supplies:** Lumber, Timber, Bricks, Steel Beams, Rails, Iron Pipes, Tools. **Food:** Canned Meat, Fruit, Eggs, Milk, Cheese, Beer (and Whiskey if the Distillery goes in). **Store goods** (settlements only; decided 2026-12-06, Your idea ✓): Books, Soap, and Cloth and Furniture if the Textile Mill and Furniture Works go in. **Beer and Whiskey count as food or store goods**, whichever slot still needs them (the emptier one if both do). **Fuel:** Coal, Cordwood, Charcoal; **Kerosene counts as fuel for settlements only** (lamps; decided 2026-12-06, Your idea ✓). No Flour (no mill in the game yet). (One Coal good since 2026-12-07: Production and prices.) Goods are paid at their price on delivery as usual. A goods slot is **300 t** (adjustable after playtesting): about 3 trains in the C-19 era, 2 with the Climax three-truck, 1.5 with White Pass No. 69 (loading yardstick goods per train).
- **Settlement growth slots (decided 2026-12-06, Your idea ✓):**

| Step | Building supplies | Food | Fuel | Store goods | Passengers | In place of machines |
|---|---|---|---|---|---|---|
| Village → Town | 2 slots | 2 slots | 1 slot | 1 slot | 2 regular + 1 premium | 8 Stagecoaches |
| Town → City | 4 slots | 4 slots | 2 slots | 2 slots | 4 regular + 2 premium + 1 luxury | 16 Stagecoaches + 8 Automobiles |

  **Vehicles stand in for machines (decided 2026-12-06, Your idea ✓):** a village needs **8 Stagecoaches** to become a town; a town needs **16 Stagecoaches and 8 Automobiles** to become a city (Stagecoaches double like the other slots; Automobiles are a new slot, so they start from a base count); counted by number. **Size-ups come only from the slots; prosperity drives passengers and mail (decided 2026-12-06, Your idea ✓):** deliveries to a settlement raise its prosperity, which sets how many passengers and how much mail it produces (rates: Passengers and mail). **Towns are markets (decided 2026-12-06, Your idea ✓):** a town accepts any valid town good at **full price** (valid town goods: everything in the settlement categories, building supplies, food, fuel with Kerosene, and store goods, plus Stagecoaches and Automobiles), unlike the Freight House's 10% cut on goods other industries use, because the town uses them; every such delivery feeds prosperity and fills any open growth slot. **Passenger slots fill by fare class or better (decided 2026-12-06, Your idea ✓):** a regular slot takes passengers at any fare, a premium slot premium or luxury fares; higher fares fill their own slots first, then spill into lower ones. Passenger slots count **heads: 500 passengers a slot** (decided 2026-12-06), about as many trains as a goods slot: 3 early trains of four ~40-seat coaches, about 2 later trains of six ~44-seat coaches. **Regular** slots take any passengers; **premium** slots take passengers in any car above base fare (named coaches ×1.5 from level 5, parlors, the observation car with at least one scenic area); the **luxury** slot (City only) takes only top fares, ×2 or more (the parlors, and observation trips through two or three scenic areas). Bigger cities draw more people. **The steps between sizes come from pairs of slots (decided 2026-12-06, Your idea ✓):** one full food or store-goods slot plus one full building-supply slot enlarges the freight depot; one full passenger slot plus another full building-supply slot enlarges the passenger side of the station; filling all the remaining slots moves the settlement up a size. A building-supply slot counts toward only one of the two steps. **At the Town → City step the pairs double** (2 food or store-goods + 2 building-supply slots for the depot; 2 passenger + 2 other building-supply slots for the station), like the rest of that step.
- **Industry growth slots (decided 2026-12-06, Your idea ✓):** industries skip food and fuel; their slots follow their own recipes.

| Step | Building supplies | Input slots | Output slots | Machines |
|---|---|---|---|---|
| Small → Medium | 2 | 1 per input of the Medium recipe | 1 per output at Medium | **1 general Machinery** (per industry; decided 2026-12-07 in Production and prices, Your idea ✓; was 1 slot per output type) |
| Medium → Large | 4 | 2 per input of the Large recipe | 2 per output at Large | **2 general Machinery + 1 family machine** (per industry; the family machine is built with a sample of the industry's own output: Goods and Production, "Machinery and machine slots"; was 2 slots per output type) |

  Goods slots are 300 t like all others. **Input slots** fill with the industry's own inputs delivered to it; **output slots** fill with its own outputs **shipped out and delivered** to a valid delivery zone elsewhere (counted on delivery, never on pickup, so goods cannot be picked up and dumped). One delivery may count twice, toward the shipping industry's output slot and the receiving site's slot: one industry helping another grow. **Machines count by number, not tonnage** (they exist only for upgrades); how many a slot needs waits on the Machine Shop recipe.
- **Steps between industry sizes come from the slots, as for settlements (decided 2026-12-06, Your idea ✓):** filling every input slot gives the bigger input store; filling every output slot gives the bigger output store; filling every slot gives the size step (production rate and stores). The two store steps may come in either order; a step the industry lacks (no inputs, as at a Logging Camp) is skipped. **Ladder (decided for testing, Your idea ✓):** Small (rate 1×, stores 1×) → input store 1.5× → output store 1.5× → Medium (rate 1.5×, stores 2×) → input store 2.5× → output store 2.5× → Large (rate 2×, stores 3×). Small uses the recipe rework's small-size production and stores.
- **Showing growth (decided 2026-12-06, Your idea ✓ except the notice wording):**
  - **Notice board at every site:** a period "Wanted" board at the depot or yard lists what the site still needs or accepts for growth, each open slot with its fill (e.g. building supplies 120 / 300 t) and the next step's building. **Posters (decided 2026-12-06, Your idea ✓):** first the diversity minimums are posted (50 t of a different good per slot); once those are met, each category's remaining tonnage is split into several posters, some naming a particular good (chosen at random, so what is wanted varies) and **at least one accepting any good of that category at all times**; the posters add up to the slot tonnage, and a delivery fills a poster for its own good first, then an any-good poster.
  - **Caboose posted map and the player's map** show every industry and settlement with its size, current step and fill, **the rails, and the players' trains moving on the lines live** (a deliberate break from realism on the posted map).
  - **Office copies** of the map and records at the main train yard where players start, at settlement stations and at the transfer stations, so players without a caboose can see them from several places (buildings: Buildings).
  - **Waybill:** each car's line shows which slot its load will count toward at its destination.
  - **A notice to every player** when any site finishes a step or grows a size.
- **Slot counts per industry** come straight from the rule above applied to each industry's recipe at Medium and Large (recipe rework, Production and prices); no separate list is needed (decided 2026-12-06). Open items: Pending log, "Economy and growth".

## Failure cost
- **No loans. No debt.**
- **Repair costs are off by default.** With them on, the player could lose everything.

- Players **can sell** trains and rolling stock from their personal collection (not borrowed stock). Resale value is a setting; it starts at **full value** (decided 2026-11-29) and may be revisited.

## Editable saves (creative / full sandbox)
Saves are **editable**. A player who wants a "creative" mode can give themselves unlimited money and an army of trains.

## Economic disasters
Parked for the scenario/career mode: changes to prices and industry supply.

## Economic difficulty (idea for later)
Easy doubles industry outputs, Normal is the current spec, Hard doubles industry inputs.

## Open questions
- Resolved since this list was written (updated 2026-12-01): level thresholds (K = 170 for 30 levels, see XP system), per-engine prices and starter cash ([[03-Content/Purchase Prices|Purchase Prices]]), empty car weights (working values in [[03-Content/Rolling Stock|Rolling Stock]]), production times and store sizes ([[03-Content/Goods and Production|Goods and Production]]). Unlocks per level are in [[03-Content/Unlocks by Level|Unlocks by Level]].
- Still open: map size, spacing and route lengths; unloading times.

## XP system (decided 2026-11-28)
- **Level curve: square root.** Level = c × √XP, so the XP to reach level L = K × (L − 1)², with K = 1 ÷ c². Each level costs a fixed amount more than the last, so the end game doesn't turn into a grind. **K = 170** (decided 2026-12-02 for 30 levels; was 210 for 27 levels; to be checked in playtesting): aimed at about **40 hours to complete the base game** (level 30 at about 143,000 XP), assuming one-way trips growing from 15–20 minutes on starter routes to 30–60 minutes on mountain runs, about 10 minutes of loading per round trip, and trains growing from 3 to 20 cars. Level 5 then lands around 6 hours (scaled from the 7–8 hours worked out at K = 210).
- **Delivery XP is per unit (slot) delivered** (decided 2026-11-28; replaces per tonne): each slot counts as one delivery unit whatever its weight (1 log = 10 XP, 2 logs = 20 XP), at the good's **XP rate = 10 × (1 + chain depth)** per unit (decided 2026-11-28). Chain depth is the same as in tier scoring: mine and Oil Field outputs count as depth 0.

| Depth | XP per unit | Goods |
|---|---|---|
| 0 | 10 | Logs, Cordwood, Water, Seeds, Coal, Iron Ore, Copper Ore, Gold Ore, Crude Oil |
| 1 | 20 | Lumber, Timber, Paper, Pig Iron, Grain, Hay Bales, Fruit |
| 2 | 30 | Steel Billet, Steel Beams, Iron Pipes, Minecarts, Hops, Cattle, Milk, Cheese, Chickens, Eggs, Books |
| 3 | 40 | Rails, Tools, Raw Copper, Kerosene, Canned Meat, Beer |
| 4 | 50 | Copper Ingots, Stagecoach, Automobile |
| 5 | 60 | Copper Sheets |
| 6 | 70 | Raw Gold |
| 7 | 80 | Gold Ingots |

Stagecoach and Automobile are cash goods: few fit per car, so they give little XP per car (50–100). The XP rate stays fairly even across goods, so XP per car doesn't balloon late in the game.
- **Cash vs XP trade-off (observed, not a rule or a design expectation):** it fell out of the values that because cash is per tonne and XP is per unit, **heavy lots pay more cash per load but give less XP per car**, while **light lots give more XP per car but take more loads** for about the same car value. A later-game version of the early Farm vs Logging choice.
- **Passengers and Mail: 3 XP per passenger or sack** (decided 2026-11-28). Coach and combination cars then earn about the same XP as a car of raw freight of the same size (e.g. a large coach at 46–48 passengers, 138–144, against a 25-ton drop-bottom of Coal or Iron Ore at 130–180).
- **XP slider (decided 2026-11-28):** a difficulty setting for XP. Easier settings give more XP per delivery; harder settings give less, for a longer marathon game.
- **Refuelling and watering XP:** a full refill is worth **10 XP for water and 10 XP for fuel**, and the player gets the fraction they actually refill (half a tank of water = 5 XP). Stops short drives with tiny top-ups from farming XP.

- *Later idea (not in the initial version):* perks, talents or another progression system alongside level unlocks.

## Level scheme (decided)
- **30 levels (decided 2026-12-02):** each year in which an engine was introduced is a level (27 years), plus **three levels that unlock only cars (1900, 1905, 1910)**. The year on an engine or car is the year of the source its values come from.
- **Unlocks by level** are listed in [[03-Content/Unlocks by Level|Unlocks by Level]]. After every good has a car (level 7), the remaining cars follow the car unlock rule below; **smaller cars of a type unlock before larger ones** where the years allow.

## Car unlocks (decided)
- **Car sizes S / M / L are retired (decided 2026-12-02):** every car is a named car of a type at a **ton class** (5 / 8 / 10 / 15 / 20 / 25 / 35). Players start with the 5-ton cars and the two small East Broad Top cars; bigger cars follow from level 2.
- **Car unlock rule (decided 2026-12-02):** a car never unlocks before its year; a car with a year range may unlock in any year of its range; up to four cars per level; levels 1–7 keep the coverage rule below, with type gates (8-wheel box cars from level 3, oil tank 4, stock 5, reefer 6, secure express 7).
- **Level 1 cars:** Flat 5 (and staked), Box 5, Water tank 1,000 gal, Gondola low 5, plus the East Broad Top 7-ton high gondola and 7.5-ton drop-bottom (decided 2026-12-02). Together they cover every depth-0 good except Passengers and Mail.
- **Coverage rule (decided):** each later level unlocks a car for a good that no unlocked car can carry yet, taking the **lowest chain depth** first. Goods already carried by an unlocked car are skipped (e.g. Steel Billet on the Flat 5). This continues until every good has at least one car; after that, the remaining cars (bigger cars and cabooses) are spread over the later levels.
- **Inputs condition (decided):** a good only counts as next once its own inputs can be hauled (e.g. Crude Oil waits until Tools can be hauled, since the Oil Field needs them).
- **Tie-break (decided):** among goods at the same depth, prefer the car that carries **inputs to other industries**, as long as that good's own inputs are already haulable.

Related: [[03-Content/Content Lists|Content Lists]], [[02-Design/Mechanics|Mechanics]], [[02-Design/Core Loop|Core Loop]]
