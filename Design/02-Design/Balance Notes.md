---
type: design
status: draft
stage: production
solo-essential: false
tags: [gdd/design, gdd/balance]
created: 2026-11-26
---

# Balance Notes

## Balance philosophy
- **No early explosion of wealth.** Prices climb gently along the chains, so early goods stay cheap.
- **Long chains are worth more.** Gold is the most involved chain and dwarfs everything else on purpose; it's only reachable in the late game.
- **A full car's value matters as much as a unit's price.** How many units fit on each car is part of balancing, not just the price.
- **Heavy lots favor cash, light lots favor XP** (observed, not a rule): cash is per tonne and XP per unit, so heavy goods pay more per load and light goods earn more XP per car (at more loads). It fell out of the values; nothing needs to enforce it.
- **Starter routes pay little.** Logs, Seeds and Water are the starter runs; farms needing two inputs and map spacing limit how far they carry a player.
- **Difficulty is a dial** (see [[01-Concept/Design Pillars|Design Pillars]]).

## Key formulas
```
payment          = tonnes delivered × price per tonne × (1 − penalties)
                   (Stagecoach and Automobile each, passengers by the head, mail by the sack)
                   (weather 20% + spoilage 20%, added; no distance term)
full-car value   = tonnes per car × price per tonne
price per tonne  = 10 × (cost × group factor ÷ 10)^0.7, then the bulk, freshness,
                   precious and craft factors
cost             = 1.25 × value of the inputs (materials, fuel, supplies),
                   split between co-products by value share
                   (raw anchors $10 a tonne; ground goods $10 + supplies ÷ 10)
units per car    = car capacity ÷ lot weight (whichever of weight or volume fills first)
```
Every term and factor is defined in [[03-Content/Cargo Values#Prices from inputs (decided 2026-12-07; values for playtesting)|Cargo Values, "Prices from inputs"]] (decided 2026-12-07).

## Tuning levers
| Lever | Where | Effect |
|---|---|---|
| Group factors and the value curve | [[03-Content/Cargo Values\|Cargo Values]] | Value of each good from its inputs |
| Raw anchors; bulk, freshness, precious and craft factors | [[03-Content/Cargo Values\|Cargo Values]] | Raw goods; light or bulky goods; Milk, Eggs, Fruit; gold and silver; Stagecoach and Automobile |
| Lot sizes | [[03-Content/Rolling Stock\|Rolling Stock]] | Units per car, so value per car |
| Car ratings (weight, volume, slots) | [[03-Content/Rolling Stock\|Rolling Stock]] | Units per car; which car suits which good |
| Recipe ratios | [[03-Content/Goods and Production\|Goods and Production]] | How much hauling each output needs, and its price |
| Empty car weight slider | [[02-Design/Mechanics\|Mechanics]] | How much car weight limits train length |
| Resale value setting | [[02-Design/Progression and Economy\|Progression and Economy]] | Full value for now (decided 2026-11-29); revisit as the economy develops |
| Economic difficulty *(idea)* | [[02-Design/Progression and Economy\|Progression and Economy]] | Easy doubles outputs; Hard doubles inputs |
| Map presets and spacing | [[02-Design/Progression and Economy\|Progression and Economy]] | Industry count and haul distances |

## Watch list
| Item | Why | Check when |
|---|---|---|
| Coal supply | Coal Mine supplies by size (2026-12-07): props at Small, Tools from Medium, Minecarts at Large; Coal is the most-used fuel and input | First economy playtest |
| Production times | Pinned: setting production times should help balance the chains | Production pass |
| Level pace (K = 170 for 30 levels) | Aimed at ~40 h to finish the base game; depends on real trip times | First progression playtest |
| Starting Coal at generated coaling towers (1.4 t, 2026-12-07) | Sets how long a Bell's Gap start can run before Coal can be supplied (a Small Coal Mine needs only props since 2026-12-07) | First progression playtest |
| Starter routes | A Flat 5 of Logs $20 (2 logs since the round-down rule), a Box 5 of Seeds $40, a Water tank 1,000 gal of Water about $38 (3.8 t at $10 a tonne); payoff time depends on engine and car prices | Once purchase prices are set |
| Passenger fares | $20 base fare and one multiplier per car (2026-12-07, Cargo Values); check coach and parlor earnings per trip against freight | First economy playtest |
| Level pace vs loading times | On the tonnage yardstick, chutes take about 1–5 min per train, vehicles 2–8 min and water and oil 4–14 min, against the 15–20 min one-way starter trips the level curve assumes; real trip times also depend on map size | First progression playtest |
| Water vs Logs starter routes | Water loads fast by spout and pays a bit more per 5-ton car than crane-loaded Logs; it could become the obvious first route | First economy playtest |
| Unloading times | Rule decided 2026-12-05 (speed by car type; gondolas tip); times not set yet; they count toward the same per-trip time | Unloading pass |

## Known imbalances
| Issue | Severity | Source (playtest / data) | Planned fix |
|---|---|---|---|

## Change log
| Date | Change | Reason | Result |
|---|---|---|---|
| 2026-11-28 | Tiers placed by recipe score; prices per tonne; hand-truck lots capped at 1 t | Historical values made easy goods (Books, Tools, Cheese, Hops) too valuable | Top non-gold L car is Copper Sheets ($4,500); Books $2,646, Tools $2,034 |
| 2026-12-09 | Formulas, levers and watch list brought onto prices from inputs (decided 2026-12-07); stale rows dropped | Vault audit (C-02, C-04, C-05, C-22) | – |

Related: [[02-Design/Progression and Economy|Progression and Economy]], [[03-Content/Content Lists|Content Lists]], [[06-Production/Playtest Plan and Log|Playtest Plan and Log]]
