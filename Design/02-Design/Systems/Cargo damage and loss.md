---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Cargo damage and loss

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section E3), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, E3" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## E3. Cargo damage and loss
- Rowdy driving can damage or lose cargo, reducing payment.
- **Derailments** can mean total loss, depending on the cargo:
  - Grain spills out.
  - Heavy loads like **logs** can be recovered by the **wrecking train** if they're in reach.
  - Some heavy loads, such as **stagecoaches**, are destroyed.
  - **Living cargo can be lost (decided 2026-12-06, user's idea):** passengers and livestock break free and are lost like other cargo. **Livestock losses count as lost cargo.** Passengers are **adults only**. **Presentation (direction 2026-12-06, user):** losses stay implied, with no horror and no gore: the passenger count drops and fewer figures sit in the seats. An E10+ rating is acceptable. **Decided 2026-12-06 (user's idea):** only fewer seats filled; **no figures are ever shown thrown, falling or lying at the scene**. After a wreck the dust and smoke clear, the wreck smokes and smoulders for a while, and then (if it qualifies as a landmark crash) it becomes a memorial site. **A death tally appears only on landmark crash memorials, in the base game** (not a DLC). The memorials are optional extras: with monuments switched off, the tally simply doesn't appear anywhere, which is accepted. Expected rating (to confirm with the IARC questionnaire): E10+ with Mild Violence and Violent References; PEGI 7. **How a crash decides losses (decided 2026-12-06, Wear and damage chat):** by each car's own share of the worst hit it takes (speed lost × falloff share): none below 15 mph, rising in a straight line to all at 45 mph; a car that overturns loses at least half, one thrown with airtime loses all. Shown only as the count dropping and emptier seats.
- **The heap goes first (decided 2026-12-05):** loose bulk heaped above an open car's sides is the least contained part of the load, so rough driving spills the heap before anything else (the securement check below applies to it first).
- **Spills without a derailment (direction 2026-12-01):** cargo can come off a moving train, e.g. a log thrown off on a curve taken too fast. Cargo stays locked to its car while riding (no physics cost); each tick the car's sideways and lengthwise forces (already worked out for tipping) are compared with a **securement threshold** per good and car type (stakes, chains and gondola walls raise it). Only units over the threshold become physics objects, and they freeze into static objects once settled. **Loose bulk** (coal, ore, grain) shows a spill effect and loses a unit count. **Covered cars** can't lose cargo out the side; their loads shift and take damage instead. Slack run-ins can trigger lengthwise loss.
- **Cargo causing derailments (direction 2026-12-01; revisit later):** (1) **liquid slosh** in partly filled tanks, modeled cheaply as one damped pendulum carrying the liquid's mass, shifts the car's center of gravity into the tipping and wheel-climb checks and adds lengthwise surge to coupler forces (full tanks barely slosh, so a half-full tank car is the tippy one); (2) **shifted loads** that stay shifted keep the car's center of gravity off-center (the existing sideways bias); (3) **spilled cargo on the track** is an obstruction for following cars and trains, using the normal collision and wheel-climb rules.
- Cargo damage **can be turned off**.
- **Status:** partly decided
