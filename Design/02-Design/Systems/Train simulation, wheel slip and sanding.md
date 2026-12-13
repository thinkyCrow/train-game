---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Train simulation, wheel slip and sanding

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (sections A1d, A1e and A1c), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, A1d" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## A1d. Train simulation model (decided 2026-11-29)
- **Each car is its own mass that moves only along the track** (one dimension), linked to its neighbors by **couplers modeled as springs with a slack gap and a damper**. Per-car forces: grade, curve resistance, rolling resistance, brakes, coupler force. The car's 3D position and rotation come from a **track lookup**.
- **Built this way from the start** (not a single-body train first), so systems that use per-car values don't need rework later.
- **Derailments are rule-based:** cars stay on the rails until a check fails (tipping, wheel climb as sideways ÷ downward force, curve overspeed, coupler force); only then does a car switch to full 3D physics.
- **Visual detail is animation:** trucks turning, wheels spinning, sway, jolts and wheel squeal come from track lookups and don't affect the physics (but shouldn't contradict it).
- **Every moving train is fully simulated**, visible or not (processing cost is small). **Parked trains skip the simulation** until bumped, moved or otherwise needed.
- Coupler substeps (several small physics steps per frame) as needed for stiffness.

## A1e. Wheel slip (decided 2026-11-30; values to playtest)
- **When:** the engine's drive force exceeds **grip × weight on drivers** (grip from the rail-condition table in A1c, including sand).
- **While slipping:** pull drops to **65% of the grip limit**; the wheels spin faster than the train moves (racing exhaust beats, sparks); steam and water use rise to the **full-steam rate**; tread wear builds up (for the wear system).
- **Wheel speed drives it (decided 2026-11-30):** the game tracks how fast the driving wheels spin compared with the train. Steam and water use follow **wheel speed** (capped at the full-steam rate), so use tapers as the wheels slow. The wheels speed up while drive force is above the sliding grip and slow down while it's below; **the bigger the gap, the faster they slow** (easing off a little tapers slowly, shutting off drops quickly). One tuning value: how heavy the spinning wheels and rods feel.
- **Recovery:** easing the regulator below the grip limit, or applying sand, ends the slip; grip returns when wheel speed matches train speed.
- **Damage:** from a **sudden regrip** while the wheels spin much faster than the train moves (a jolt through the train's slack and a chance of running-gear damage, scaled by how fast they were spinning), and from **long slips** (extra wear and damage risk). No extra penalty for sanding during a slip. **Slip heat (decided 2026-12-06, Wear and damage chat; starting values):** tread wear follows the **slip energy** (slipping force × the speed difference between wheel and rail), calibrated so a typical 30-second slip costs about what 5 minutes of running does; **tire heat** builds while slipping and cools afterwards, as braking heat does, and past a threshold hits the wheels' DU (a tire working loose); the regrip is checked as a hit on the drivetrain (8 × piston thrust, C3). Spinning in place leaves **rail burns** as a visual mark (and sliding with locked wheels leaves **shined patches**); the dips such burns cut in the rail wait for track damage (A1f).

## A1c. Sanding and rail grip (decided 2026-11-29; values to playtest)
- **Rail grip (adhesion)** sets how much of an engine's weight on drivers can become pull before the wheels slip. Sand raises it.

| Rail condition | No sand | Gravity sander | Air sander |
|---|---|---|---|
| Dry | 25% | 30% | 33% |
| Wet | 15% | 22% | 27% |
| Icy, snowy or leaf-covered | 5% | 10% | 15% |

- **Sanders follow the same rules as brakes:** engines come with what they had historically; early engines have **gravity sanders** (a cab lever and a sand dome; less effective in crosswinds and at speed), the **air sander** is **always an optional upgrade** (no engine came with one as standard): **$100 flat**, unlocking at **level 8** with the SV Baldwin 10-26-E (the same engine as the air brake upgrade). It runs off the air compressor, so it's **limited to engines that can take air brakes and requires air brakes to be installed** (no air sander without air brakes). On an engine without air brakes, the full air upgrade is $150 + $100 = **$250**.
- **Conditions in the game:** **icy** and **snow-covered** track will exist (snow builds up while it snows; the snow plow attachment clears it). **Leaf-covered** track is possible if fall leaf drop is modeled. **Oily** track isn't planned.
- Sand helps most in bad conditions (wet rail back to about dry levels; ice and leaves back to about wet levels). On dry rail it only helps engines whose limit is grip, mainly when starting and crawling.
- **Shop benchmarks use dry, unsanded rail (25%)**, with a note saying so; how much more a sanded engine can pull is left for players to discover.
- **Sand supply (decided 2026-12-05; values for playtesting):** sand weighs about **100 lb per cu ft** (*Railway Mechanical Engineer*, 1923). **Dome capacities by engine size** (kept as the values for 1.0, decided 2026-12-05: no per-engine capacities are published): small (starters, Porters, small geared) **3–5 cu ft (300–500 lb)**; medium (C-16 to C-19, mid geared) **6–10 cu ft (600–1,000 lb)**; large (K-classes, Lima Shay 70-3, Uintah) **12–20 cu ft (1,200–2,000 lb)**. **Use rate 4–8 lb a minute while sanding** (stand-in: modern British fixed-rate sanders, about 2 kg/min each). **Two sand domes (decided 2026-12-05):** an engine built with two sand domes carries **double** its size band's sand; every other engine has one, with no upgrade to a second. On the roster only **EBT No. 12** (two sand domes in Baldwin's builder's photo). **Shays** carry their sand in a box at the back of the engine (Lima practice), filled from above like a dome, so their sand fill point is at the rear. **Refill at the Sand Tower's spout**, worked like the water spout: about **a minute** for a few hundred pounds. **No extra drag on the cars behind (decided 2026-12-05, for now):** sand only raises the engine's grip until the subject is revisited with better sources (no figure found; lab work shows crushed sand stays on the rail through many wheel passes, so the trailing cars do roll over it). **Control (decided 2026-12-05):** an **on/off toggle**: a lever in the cab or a switch on the driver UI. Sand pours (at the use rate) while it's on and stops while it's off.
