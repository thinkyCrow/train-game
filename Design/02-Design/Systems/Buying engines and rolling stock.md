---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Buying engines and rolling stock

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section D3), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, D3" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## D3. Buying engines and rolling stock
- Engines and rolling stock **cost money** (prices in [[03-Content/Purchase Prices|Purchase Prices]]). What the player starts with: [[02-Design/Progression and Economy|Progression and Economy]], "Starting kit".
- Engines that aren't tank engines need a **tender** attached to run.
- Players **can sell** trains and rolling stock from their **personal collection** only. **Borrowed** trains and rolling stock can't be sold.
- **How to sell:** return it to the trainyard and select an option, or interact with an NPC, much like making a delivery.
- **Resale value is a setting:** full value or less.
- **Always own an engine (decided 2026-11-29):** the starter engine can't be sold until another engine has been bought, and a player must always own at least one engine. The handcar doesn't count (it can't haul cargo).
- Better locomotives and rolling stock are **unlocked by level** (see [[02-Design/Progression and Economy|Progression and Economy]]). XP only affects the ability to **buy**; any player can use any suitable engine or car.
- **Shop (decided 2026-11-29):**
  - **A menu that can be opened anywhere.**
  - **One item shown at a time**, picked from a **list on the side**. No side-by-side compare view. The list has **configurable filters** (e.g. engines with at least a given tractive effort, cars that carry more than a given payload).
  - **Locked items can be viewed** (for planning) but not bought.
  - **Engine listing shows:** price, unlock level, size class, weight, dimensions (H × W × L), fuel type, tags, fuel and water consumption rates, wheel arrangement (e.g. 0-4-0, 4-4-0), axle load, minimum curve radius, brake type, the hauling benchmarks (moving figures), and a short history note. More fields may be added.
  - **Car listing shows:** price, unlock level, the selected size class, weight, dimensions (H × W × L), goods it can carry, load counts for the selected size, maximum payload weight, and brake type.
  - **Configurable at purchase:** the tender that comes with an engine, and **drop-down selections** for fuel type and brake type (engines and cars). Options add to the price: engine (or car) price + brake option + other upgrades. **Cosmetics:** name, number and paint.
  - **Numbering (decided 2026-11-29):** **two entry boxes**, each up to **4 alphanumeric characters**, joined by a **divider** chosen from: none, "-", "/", ".", a space, or a line break. If a box holds only digits, an **auto-increment** checkbox becomes available; numbers count up from whatever was entered (1 → 2, 10 → 11). **One scheme per stock type per player** (player A's box cars differ from player B's, and from player A's flat cars). The next value is remembered between purchases, and so is a value that isn't auto-incremented. **Leading zeros are kept** (007 → 008); after 9999 it **rolls over**. **Numbers don't have to be unique** (several cars can read A-0).
  - **Text and decorations stay editable after purchase.** An edit updates the remembered format, and auto-increment keeps its place (fixing 07 to 007 makes the next car 008, not 08).
  - **Buildings** are bought from a separate **radial build menu** (decided 2026-11-29): far less information to show than for trains, and placing is a different action.
  - **Consumption on the listing (decided 2026-11-29):** **hours of fuel and water at typical pace**, with the actual **kg/h and gal/h** as an extra detail.
  - **Filters (decided 2026-11-29):** engines by size class, fuel, rod or geared, tank or tender, tags, tractive effort, start figure, axle load, minimum curve radius, price and unlocked only; cars by type, size, goods carried, payload, brake type, price and unlocked only. **Ranges use sliders; the rest are checkboxes.**
- **Delivery (decided 2026-11-29; to be fleshed out):** the player chooses where new stock goes:
  - to the **train yard**, placed on a **storage track** for pickup;
  - **dropped off at an industry station**; or
  - **attached to a specific engine** anywhere on the map, near the player or not. The delivery couples itself to that train.
  - **Attaching to a train (decided 2026-11-29):** the player picks **front or back** at purchase. The target train **must be stopped**.
  - **Engines can be delivered coupled to another engine, or to a car or a cut of cars**, so a whole train can be bought and placed from the shop instead of assembling every piece by hand. A game setting may turn this off (require manual assembly).
  - **No destination chosen (default):** the delivery is placed on the **nearest free track to the player**, **preferring sidings and spurs** within **100 m** (decided 2026-11-29; more than about a minute's walk is too far). The search **stops at 100 m**. A delivery longer than that is allowed if **one end starts inside the 100 m** (e.g. a 150 m train placed 10 m away ends 40 m past the limit; fine), as long as the other checks pass. Not coupled to anything.
  - **Engine facing (decided 2026-11-29):** a choice at purchase; by default an engine faces **away from** the train it's coupled to.
  - **Tenders always come directly behind their engine:** facing away from the train gives engine → tender → train; facing the train gives tender → engine → train.
  - **Safety concern (multiplayer):** a delivery must not suddenly block another player's path (e.g. cars bought onto a parked train stretching across the next junction) or derail the buyer's own train. Turning collisions off while the player is in the shop, or letting trains phase through each other, were ruled out: they feel strange and still fail when the player leaves the shop at the wrong moment.
  - **Placement rules for playtesting (decided 2026-11-29; replaces the earlier placement checks):** field deliveries stay in; the **fouling-point clearance and moving-train distance checks are on hold** (they may not matter in practice). The rules are:
    1. The purchase's **entire length fits on open track as one connected length** (5 cars bought near you need room for all 5 together).
    2. It **must not cross a junction** (keeps placement simple and avoids bugs with wheels, track and junction parts misaligning when spawned).
    3. **No destination chosen:** it goes to a space **within 100 m of the player** that meets rules 1 and 2. If there's none, the player is asked: "No available track nearby. Would you like your purchase delivered further away?"
    - **Placement ghost:** when the player places stock, the ghost model **turns red and shows why** it can't go where they're pointing (e.g. "Needs to be placed on tracks", "Cannot place on junction").
    - **Any refused purchase** tells the player why and, where possible, offers an alternative way to complete it.
    - **On hold (for later if playtesting shows a need):** never placing past a junction's fouling point; keeping deliveries clear of trains within 2× the stopping distance of a **standard design train** (M engine with steam brakes and about 160 t of loaded cars, flat, 20 mph, engine brakes only ≈ 160 m stop → ~320 m range), measured along every connected route; moving trains (manned or not) and parked manned trains would count, parked unmanned trains only for overlap. (Note 2026-12-05: the size-class reference trains this design train came from were superseded on 2026-12-02 by per-engine figures; if this rule returns, use the delivering player's engine and its yardstick train instead.)
  - **No room:** if every storage track at the chosen location is full, the **purchase is refused** with a notification to make room.
  - **Storage track reservations (decided 2026-11-29):** a purchase delivered to a storage track **reserves that track for 10 minutes or until the stock is removed**, whichever comes first. Other players' purchases go to a different track. The buyer's own further purchases can keep using the reserved track as long as they fit. During the window a purchase is limited to **one storage track's length**, so no one hogs the yard. **After the window, no protection** (decided 2026-11-29): stock left parked may get blocked in by later purchases, and its owner has to move things.
  - **Open:** delivery to yards only vs anywhere; a possible compromise is any storage or dead-end track, not just those in yards.
  - **Instant placement (decided 2026-11-29):** no delivery wait; simpler to build and debug, and no rules needed for a train that moves before delivery. **Mid-train placement is allowed** (decided 2026-11-29) as long as the placement rules pass as if the stock were attached at the front or back. The player picks which way the train moves to make room; by default **the engine stays where it is**.
- **Resale value starts at full value** (decided 2026-11-29); revisit as the economy develops. Stays a setting. **Resale is based on the base model price, without any options or upgrades** (decided 2026-11-29).
- **Used stock tab (decided 2026-11-29):** a separate shop tab from new stock, often empty. It lists stock from dissolved companies and stock players put up for sale to each other. The **seller nets the resale value**; the buyer pays that price (a discount, since options and upgrades come along), and the **unlock requirement still applies** to the buyer. **Hidden in single player.**
- **Upgrades happen at the train yard** (decided 2026-11-29), on a separate **collection screen** listing the player's stock, with an upgrade button on each item. A button works when the stock is in the train yard area and the upgrade is unlocked. **Bulk buttons** ("Upgrade all cars", "Upgrade all engines", "Upgrade all") as relevant.
  - **In the train yard area:** an engine must be inside the area, and its **connected cars** can be upgraded with it; cars not attached to an engine must be inside the area themselves. The area's size (and train length limits) will be revisited once more of the physics system is in place.
  - **Upgrade prices:** a **small flat fee regardless of size**, except the fuel conversion, which keeps its size-based fee. **Air brakes: $150 per engine** (extra hardware to tie into the steam system, plus brakes and hoses), **$50 per car** (brakes and hoses). The **air brake upgrade unlocks at level 8** with the SV Baldwin 10-26-E, the first engine with automatic air as standard.
  - **Tech unlocks with the first engine that has it as standard:** e.g. the air brake upgrade for all compatible stock unlocks at the level of the first engine that came with air brakes standard.
  - **Wood and coal versions of an engine unlock together**; the choice is a matter of cost (the conversion fee).
- **Ideas (later):**
  - **Location-based purchasing (alternative, not committed):** cars bought only at relevant sites (e.g. lumber and timber cars at the Sawmill, ore cars at the mines); engines only at a yard; the yard sells any unlocked car, and yard purchases can be placed at any purchase site. Similar to Farming Simulator (buy anywhere, pick up at a store). Concern: it removes a lot of flexibility.
  - **Cosmetic engine parts:** different lantern models, fancier trim, alternate boiler shapes and smoke stacks (where those existed), decorations such as horns on the front.
  - **Snow plow attachment** for the front of an engine, bought separately.
- **Status:** shop and delivery direction decided; details open
