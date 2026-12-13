---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Fuel and water supply

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section A4), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, A4" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## A4. Fuel and water supply
- **Some water towers, coaling towers and woodsheds are generated** on the map, but kept uncommon. They only cover:
  - **major train yards** (like where the player starts),
  - **major production hubs** (places the player will visit a lot),
  - **remote passing loops** where industries are far apart, so a long haul can make it from A to B.
- **Coaling towers** are initially only at the major train yards at the start.
- **A coaling tower holds 25 t of Coal (decided 2026-12-06, the user's):** the D&RGW's 1924 Chama tipple had a 25-ton bin by its blueprints (a modeler's account; another description gives 75 t); about three full K-37 tenders. Coaling towers do not refill themselves; Coal is delivered. Coaling towers take Coal, pay $21/t and fill tenders only.
- **Water towers.** Filling a tender visibly lowers the tower's water, and it **refills by itself**, as if pumping its own water. **A water tower holds 30,000 gal** (decided 2026-12-06, the user's; was 6,500 gal, decided 2026-12-05): the common narrow-gauge size (most D&RG narrow-gauge tanks held about 30,000 gal, the larger Chama tank about 50,000), 114 units while liquids are counted in 1,000 L units; enough for about five full K-37 tenders (6,000 gal each, now that tenders carry their real loads) or thirty of the 1,000 gal water tanks. **Self-refill (decided 2026-12-06): about 40 gal a minute** (2,400 gal an hour), set so a tower replaces the largest tender's water (the K-37's 6,000 gal) within that tender's run time at typical pace (about 2.8 h; 36 gal a minute, rounded up); an empty tower refills in about 12½ h (slider). Generated towers start full; player-placed towers start with their purchase price's worth of water (below). The Pumping Station stays the place for bulk water.
- The **Pumping Station** is effectively a **bottomless well** and the place for loading bulk water.
- Refueling and watering engines and tenders gives a **small XP bump**.
- **Coaling towers and woodsheds start with some fuel.** Woodsheds start with significantly more than coaling towers.
- **The player can pay to install more.**
- **Every engine house** has a water and fueling spot.
- **Towers (decided 2026-12-01):** player-placed **water towers** come in two variants: a **drop spout** that pours once pulled down far enough, or a **swing pipe** (column-style) opened with a valve; both gravity only (no steam pump, so the Pumping Station stays the place to fill tank cars). **Coaling and sand towers** feed by chute. **Sand Towers** aren't needed to run but are expected in hilly areas after long grades; **sand is a bottomless supply** for now (no sand good).
- **Fuel and water are free to take by default.** Fueling and watering stations are stocked by delivering fuel or water to them. The cost is the profit lost by not delivering that cargo to an industry.
- **Water drawn from a water tower is worth $0 (decided 2026-12-06, the user's):** cars may fill at a tower (not only engines), but that water pays nothing when delivered. It is still shown as **Water**, with a value of **$0**; a tank holding both tower and Pumping Station water is valued on its Pumping Station part. Tower water can still refill other towers and supply industries that use water, so it works in a pinch for one more tank when the Pumping Station is far away, at the cost of the profit. **The tutorial points this out when it introduces water towers.** The Pumping Station stays the only source of water that sells.
- **Player-placed towers start with their purchase price's worth of water (decided 2026-12-06, the user's):** starting water = tower price ÷ water's price (placeholder: $150 ÷ $10 per 1,000 L unit = 15 units, about 3,960 gal); recalculated when prices are redone. Generated towers keep starting full.
- **Refilling a water tower doesn't pay** (no double-dipping). **Fuel deliveries do pay** (corrected 2026-12-01 to match Goods and Production): **Cordwood at the Woodshed** ($10/t) and **Coal at a coaling tower** (its market price, $21/t; 2026-12-07), because that fuel can only go into tenders and can't be resold.
- Fuel is produced by industries: **Cordwood** (Logging Camp) and **Coal** (Coal Mine). Water comes from the Pumping Station.
- **Status:** partly decided
