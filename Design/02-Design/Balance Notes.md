---
type: design
status: draft
stage: production
solo-essential: false
tags: [gdd/design, gdd/balance]
created:
---

# Balance Notes

## Balance philosophy
- **No early explosion of wealth.** Prices climb gently through the tiers, so early goods stay cheap.
- **Long chains are worth more.** Gold is the most involved chain and dwarfs everything else on purpose; it's only reachable in the late game.
- **A full car's value matters as much as a unit's price.** How many units fit on each car is part of balancing, not just the price.
- **Heavy lots favor cash, light lots favor XP** (observed, not a rule): cash is per tonne and XP per unit, so heavy goods pay more per load and light goods earn more XP per car (at more loads). It fell out of the values; nothing needs to enforce it.
- **Starter routes pay little.** Logs, Seeds and Water are the starter runs; farms needing two inputs and map spacing limit how far they carry a player.
- **Difficulty is a dial** (see [[Game Projects/Railroad Game/01-Concept/Design Pillars|Design Pillars]]).

## Key formulas
```
payment          = units delivered × price per unit × (1 − penalties)
                   (weather 20% + spoilage 20%, added; no distance term)
full-car value   = units per car × price per unit
price per unit   = tier price per tonne × lot weight
                   (goods counted by the item and tier 0 goods: tier price per unit)
units per car    = car capacity ÷ lot weight (whichever of weight or volume fills first)
score            = chain depth + log2(raw units) + type bonus − 0.25 × uses (uses capped at 4)
price tier       = goods placed by score, at most 4 per tier; overflow moves up a tier
```
Scoring terms are defined in [[Game Projects/Railroad Game/03-Content/Cargo Values|Cargo Values]].

## Tuning levers
| Lever | Where | Effect |
|---|---|---|
| Tier prices | [[Game Projects/Railroad Game/03-Content/Cargo Values\|Cargo Values]] | Value of each good |
| Fixed prices | [[Game Projects/Railroad Game/03-Content/Cargo Values\|Cargo Values]] | Stagecoach, Automobile, gold goods |
| Lot sizes | [[Game Projects/Railroad Game/03-Content/Rolling Stock\|Rolling Stock]] | Units per car, so value per car |
| Car ratings (weight, volume, slots) | [[Game Projects/Railroad Game/03-Content/Rolling Stock\|Rolling Stock]] | Units per car; which car suits which good |
| Recipe ratios | [[Game Projects/Railroad Game/03-Content/Goods and Production\|Goods and Production]] | How much hauling each output needs |
| Empty car weight slider | [[Game Projects/Railroad Game/02-Design/Mechanics\|Mechanics]] | How much car weight limits train length |
| Resale value setting | [[Game Projects/Railroad Game/02-Design/Progression and Economy\|Progression and Economy]] | Full value for now (decided 2026-11-29); revisit as the economy develops |
| Economic difficulty *(idea)* | [[Game Projects/Railroad Game/02-Design/Progression and Economy\|Progression and Economy]] | Easy doubles outputs; Hard doubles inputs |
| Map presets and spacing | [[Game Projects/Railroad Game/02-Design/Progression and Economy\|Progression and Economy]] | Industry count and haul distances |

## Watch list
| Item | Why | Check when |
|---|---|---|
| Coal supply | Every 2 Coal needs 1 Lumber + 1 Cattle + 1 Minecarts (~5 raw units per Coal), yet Coal is the most-used fuel and input | First economy playtest |
| Production times | Pinned: setting production times should help balance the chains | Production pass |
| Level pace (K = 170 for 30 levels) | Aimed at ~40 h to finish the base game; depends on real trip times | First progression playtest |
| Starting Coal at generated coaling stations (1.4 t, 2026-12-07) | Sets how long a Bell's Gap start can run before Coal can be supplied (a Small Coal Mine needs only props since 2026-12-07) | First progression playtest |
| Starter routes | A Flat 5 of Logs $20 (2 logs since the round-down rule), a Box 5 of Seeds $40, a Tank 5 of Water $30; payoff time depends on engine and car prices | Once purchase prices are set |
| Passenger value | Single $10 value for now; meant to vary later | Passenger design pass |
| Level pace vs loading times | On the tonnage yardstick, chutes take about 1–5 min per train, vehicles 2–8 min and water and oil 4–14 min, against the ~10 min per round trip the level curve assumed; real trip times also depend on map size | First progression playtest |
| Water vs Logs starter routes | Water loads fast by spout and pays a bit more per 5-ton car than crane-loaded Logs; it could become the obvious first route | First economy playtest |
| Unloading times | Rule decided 2026-12-05 (speed by car type; gondolas tip); times not set yet; they count toward the same per-trip time | Unloading pass |
| Small high-wall gondolas (East Broad Top 7) | Metal slots are a share of the rating (40% for high walls; the reverse of ore), not from volume | If car weights are shown to players |

## Known imbalances
| Issue | Severity | Source (playtest / data) | Planned fix |
|---|---|---|---|

## Change log
| Date | Change | Reason | Result |
|---|---|---|---|
| 2026-11-28 | Tiers placed by recipe score; prices per tonne; hand-truck lots capped at 1 t | Historical values made easy goods (Books, Tools, Cheese, Hops) too valuable | Top non-gold L car is Copper Sheets ($4,500); Books $2,646, Tools $2,034 |

Related: [[Game Projects/Railroad Game/02-Design/Progression and Economy|Progression and Economy]], [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]], [[Game Projects/Railroad Game/06-Production/Playtest Plan and Log|Playtest Plan and Log]]
