---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record]
created: 2026-12-04
---

# Slack, couplers and draft gear: sources checked 2026-12-04 (Operation and physics chat)

## Locomotive Dictionary (1909; vault Sources folder, bub_gb_jCJMAAAAMAAJ.pdf), p. 27 (PDF page 35), "Draft Spring"
- "The usual size for draft springs is 7 or 8 in. in diameter and 8 in. in length, double coil spiral springs. They have a capacity of from 19,000 lbs. to 30,000 lbs." (read from the page image; clip saved as locomotive_dictionary_1909_p27_draft_spring.png; the text layer is garbled here).
- "Friction Draft Gear": any draft gear that uses friction for absorbing and dissipating the energy of buffing and tension shocks. Several makes listed by 1909 (Westinghouse, Gould, Miner, Cardwell, Hinson and others), standard-gauge practice.
- Travel per spring not given.

## Car-Builder's Dictionary (vault Sources folder, carbuildersdicti00mast.pdf), "Draw-spring"
- A spring on the draw-bar giving it an elastic connection with the car, arranged to resist either tension or compression; a draw-spring stop takes the load once the spring has compressed a given distance. No capacity or travel figures.

## Railway Mechanical Engineer, vol. 97 (1923; vault Sources folder, railwaymechanica97newyuoft.pdf)
- A.R.A. recommendations of the time called for a draft gear of 150,000 lb capacity (standard gauge, later than most of our era). "If the gear goes solid, the stresses in the car increase with extreme rapidity"; lost motion (slack) in the attachments increases the shocks when it is suddenly taken up.
- "Relation of Draft Gear Capacity to Rough Handling": tests by the U.S. Railroad Administration and the Norfolk & Western on two 40-ton cars whose draft gears close at an impact speed of 2 mph: reaction force 20,000 lb at 1 mph, 40,000 lb at 1.5 mph, 70,000 lb at 2 mph (gears close), 630,000 lb at 2.5 mph; after the gears close, 25% more speed gave 800% more force.

## Derived for the game (calculation, not printed figures)
- A 1909 spring draft gear at 25,000 lb (middle of 19,000–30,000) over 2 in of travel (middle of the user-sourced 1.5–2.5 in) stores about 25,000 in-lb; two gears meet at each coupling, about 4,200 ft-lb together.
- Closing speed at which the gears go solid (equal-energy estimate): two loaded 14.3 t cars about 2.8 mph; two empty cars (5.4 t) about 4.6 mph; a loaded car striking a much heavier train about 2.0 mph. Matches the 2-4 mph range used as a stand-in.

## Long-travel draft gear (decided 2026-12-06; calculation, not printed figures)
- The slider sets energy capacity against the 1909 gear; stiffness stays at 4× the 1909 gear (50,000 lb/in per car end); travel = 2 in × √(setting ÷ 4): 1 in at 1×, 2 in at 4×, 3.6 in at 13× (the default). Solid force per coupling 100,000 lb × √(setting ÷ 4): 50,000 / 100,000 / 180,000 lb.
- Closing speeds at which the gear goes solid, from the slack model with friction gear (damping 0.19): two loaded cars 3.7 / 7.4 / 13.2 mph at 1× / 4× / 13×; two empties 6.0 / 11.9 / 21.5; empty car into a loaded cut 4.8 / 9.5 / 17.1; C-19 into a loaded cut 2.8 / 5.5 / 10.1. These replace the undamped 4× estimates (5.6 / 9.2 / 4 mph). Striking a standing cut behaves like striking one car, since slack separates the cars.
- 3.6 in exceeds the recorded 1.5–2.5 in of period gear: a gameplay choice. Scripts/draft_gear_long_travel_test.py.
