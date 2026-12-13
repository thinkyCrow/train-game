---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Industries

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section E1), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, E1" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## E1. Industries
- **Outputs only**, **inputs and outputs**, or **inputs only**.
- **Production runs on timers in game time** (decided 2026-11-29), not per tick. Output is worked out in batches (units made since the last check, limited by inputs and store space) when the industry is viewed, loaded or unloaded, or at most about once a second, so sub-second cycles cost nothing extra; several units can appear at once.
- **Production pace (decided):** set from the theoretical maximum with unlimited inputs. A **seasonal** producer fills **20 L cars** of its good per season (an "L car" here is the old 18–20 t car the 2026-11-29 time table was set on; the times themselves are the game values); other bands scale from that: **fast 4×, medium 2×, slow 1⅓×, very slow ⅔×** trains per season (Cheese is very slow, for aging). Season = 15 minutes (decided 2026-11-29); full table in [[03-Content/Goods and Production|Goods and Production]]. Real output is limited by deliveries, so a player can drop off one load and pick up output made from the previous one. An **industry speed slider** lets players run industries faster or slower. **Superseded 2026-12-07 (Production and prices): production pace is now set in tonnes on 15-ton car loads ([[03-Content/Goods and Production#Basis|Goods and Production, "Basis"]]); the L-car figures above are history.**
- Industries have **input and output stores** that can fill up. **Store size (direction, 2026-11-29):** a set number of old L-car loads of each good (**20**, decided 2026-11-29; in units, 20 × the "units per L car" column of the production table), so long trains can be served; small trains just can't empty or fill a store in one trip. **Superseded 2026-12-07 (Production and prices): every goods store holds 300 t dry or 350 m³ liquid at Small, on the growth ladder (1.5×, 2×, 2.5×, 3×)** ([[03-Content/Goods and Production#Stores (replaces 20 old L-car loads)|Stores]]).
- **Multi-output industries (decided 2026-11-29):** an industry makes whatever its delivered inputs allow. Where recipes compete for the same input, the one that runs is picked at random (whoever gets to the input first). If an output's store is full, that cycle makes the industry's other output from the same recipe instead. Keeping an industry going requires moving its output to the next industry.
- Industries are **only locked by their input requirements**: an industry only accepts the inputs it requires. E.g. an industry that needs cut lumber can't take logs; the logs must first go to an industry that processes them into cut lumber.
- **Inputs are supplies:** an industry produces nothing until it has received the full set of inputs for at least one batch. Recipes aren't 1:1; processing usually loses material.
- **Multiple outputs are split** from each batch. If one output is full, its share overflows as a whole unit into another output (picked at random if there are several), so the industry doesn't plug up. No partial outputs.
- **Freight House unloading (decided 2026-12-05):** nothing is sold by default. The player looks at a car and picks a good type to unload; the whole amount of that good in that car is sold (a box with 2 t of Tools and 1 t of Books, Tools selected, sells the 2 t of Tools and keeps the Books). This stops goods being sold at random from mixed cars.
- Goods can be sold at a **Freight House**. What it accepts and what it pays: [[03-Content/Goods and Production|Goods and Production]], "Freight House pricing".
- Recipes and ratios: see [[03-Content/Goods and Production|Goods and Production]].
- This creates production chains leading to an end product intended only for sale.
- **Status:** partly decided
