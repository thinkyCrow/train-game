---
type: handoff
status: done
stage: pre-production
solo-essential: true
from: Freight cars and loads
for: Loading equipment
tags: [gdd/production, gdd/handoff, gdd/mechanics]
created: 2026-12-06
---

# Handoff – Unloading cranes and gondola unloading

From the **Freight cars and loads** chat to the **Loading equipment** chat, 2026-12-06. Related: [[02-Design/Mechanics|Mechanics]] (E2, E2b, E2c), [[03-Content/Rolling Stock|Rolling Stock]], Pending Decisions Log ("Loading and capacities").

**Done 2026-12-11 (the user, Loading equipment chat):** every item for Loading equipment is answered below and recorded. The "Stakes and log cars" suggestions at the end are for Freight cars and loads.

This came up while widening which goods may ride in gondolas. The unloading side belongs to Loading equipment, so it is handed over here. The Freight cars chat keeps the question of which goods may ride in which cars.

## Decided by the user (2026-12-06, Freight cars chat)

| # | Decision | Replaces |
|---|---|---|
| 1 | **Bundled and stacked goods come out of a gondola by crane**, the loading process in reverse. **Loose goods are still tipped out.** | Mechanics E2 car modifiers: gondola "×1 (tipped out, e.g. Pig Iron)" for every pushed or carried good |
| 2 | **Unloading cranes exist at receiving platforms** and rest **facing the train**, so unloading is as quick as it can be. Loading cranes rest facing the industry. The direction a crane faces is the visual cue that tells a loading platform from an unloading one. | No cranes at unloading spots (unloading so far was by base rate × car modifier) |
| 3 | **Intended effect:** wood and other stacked goods in gondolas unload slowly by crane, so a gondola is a natural but poor choice for lumber. Flats unload these goods quickly off the side. | – |

Related Freight-side decisions from the same discussion, for context. These are decided by the user but not yet written into the design notes (the Freight cars chat writes them):
- **Wood may ride in gondolas, loaded to no more than 10% over the height of the walls** (a volume limit). This makes low-side gondolas poor wood cars: about 2 t of lumber on the 5 to 10-ton low-sides, 8 t on the high 10 and high 15, 12–14 t on the high 25 and high 32.
- **Stakes become an option on flat cars.** A staked flat stacks wood up to 10% more than the height needed to reach its weight rating. Its load **rolls off when the stakes are tripped**, which is the fast unload.
- **Long goods (rails, beams, pipes, wood) are cut to the car's inside length.**
- **Box cars load and unload through side doors only** (no end doors), so rolling loading and unloading keep working.

## Which gondola goods are loose and which are stacked (suggestion, not decided)

| Unloading | Goods (gondola goods today plus the candidates being added) |
|---|---|
| Tipped out (loose) | Coal, Iron Ore, Copper Ore, Gold Ore; Pig Iron and Steel Billet (both ride loose in gondolas) |
| Lifted out by crane (bundled or stacked) | Copper Ingots (stacked bars, already a gondola good); candidates: Steel Beams, Rails, Iron Pipes, Lumber, Timber, Cordwood |
| Not carried in gondolas | Logs (they can't be tipped and can't roll over the walls. Suggested in the Freight cars chat; not decided) |

## Open for the Loading equipment chat

| Item | Notes |
|---|---|
| Receiving crane tiers | Whether receiving platforms use the H1–H5 tiers and industry points, a separate track, or follow the loading platform's tier at the same industry. The four-cranes-per-platform limit presumably applies. |
| Crane unloading time | "Loading in reverse" suggests the same hoist-curve timing as loading (15 s at a 2.9 t lift by hand, 13 s on steam). Mechanics E2 now says "crane goods unload in about half their loading time", which needs reconciling. |
| Does crane unloading reach beyond gondolas? | The user's decision covers gondolas. Today flats push goods off the side (×1), and box cars, reefers and express cars unload through the door (×0.5). Decide whether either uses the receiving cranes. |
| Staked flats in the unloading table | Wood off a staked flat "rolls off" when the stakes are tripped. Decide whether that uses the logs' rolled-off rate (2 s per piece) or a lot rate. |
| Platform layout | Cranes facing the train against facing the industry, and room for both kinds of platform at one industry. This overlaps the future Industries chat (platform layouts and widths). |
| Mechanics E2 table | Rewrite the gondola row of the car modifiers into "tipped (loose)" and "lifted (bundled or stacked)", once the crane timing is set. |

## Reply from the Loading equipment chat (2026-12-06)

All six items answered by the user and written into Mechanics E2 and E2c and the Decision Log (snapshot "2026-12-06 0115 before receiving cranes").

| Item | Decision (user, 2026-12-06) |
|---|---|
| Receiving crane tiers | **Same global tier as the loading cranes** (H1–H5: same crane counts, maximum lift and industry points); four-crane limit applies |
| Crane unloading time | **Same hoist-curve timing as loading: a lift that takes 15 s to load takes 15 s to unload.** Mechanics now says goods pushed off flats unload in about half their loading time, and stacked goods lifted out of gondolas take as long as loading |
| Beyond gondolas? | **No. Receiving cranes only reach into gondolas;** every other car pushes its load off or the load walks or rolls out. **Possible exception: Chickens** (coop racks); their loading hasn't been discussed and belongs to Freight cars and loads, so the unloading question goes with it |
| Staked flats | *Superseded later the same night (see the update below):* roll off at 2 s per piece |
| Platform layout | **To the future Industries chat**, with notes: cranes facing the train against facing the industry; room for both kinds of platform at one industry; platform widths decide how many cars unload at once |
| Mechanics E2 table | **Split done:** gondola, loose goods ×1 (tipped); gondola, bundled or stacked goods lifted out by the receiving cranes at loading timing |

**Also decided:** rolling unloads work with receiving cranes, only slower: they keep lifting until no valid car is in reach, and **if the train leaves mid-cycle they finish the lift and return to their rest position** (no 5 s wait, unlike loading cranes, since their purpose is different).

**For the Freight cars chat:** the loose / stacked split of gondola goods above is fine from the loading side; which goods ride in gondolas stays with you.

## Update from the Loading equipment chat (2026-12-06, later)

**Staked flats and log cars, revised (user):** when the stakes are tripped the **whole load drops at once: about 1 s to unstrap, then 2–3 s** for the load to fall (about 3–4 s per car, whatever the count). This replaces "2 s per piece" in the reply above. **Strapped bundles on unstaked flats** are pushed off at 2 s each, as planned. Both stay far faster than cranes. The earlier note about stakes not speeding up lumber no longer applies.

## Stakes and log cars: suggestions for the Freight cars chat to work (2026-12-06)

None of this is decided. It came out of the Loading equipment chat while settling unloading, and it belongs to Freight cars and loads (which cars carry what, and their limits).

### Two kinds of log car

A period source supports the split: the 1913 Seattle Car & Foundry catalogue (No. 3) sells logging cars built on **patent steel bunks and chock blocks**, separate from staked flats. A Google AI summary (no sources given) adds that 3 ft gauge staked cars usually carried **4–6 ft stakes with logs stacked to the stake tops and no chains**, while bunk ("cheese block") cars carried a **low 2–3 tier pyramid held by 1–2 wrapper chains**; unverified beyond the catalogue.

| Type | Our cars | How the load is held | Height | Unloading (decided, Loading equipment) |
|---|---|---|---|---|
| Staked car | Flats with stakes, Sumpter Valley log flats, Log 35 | Logs or stacked wood up to the stake tops, no chains (wire across the tops of tall stakes) | Stakes about 4–6 ft | Stakes tripped: about 1 s, then the load drops in 2–3 s |
| Bunk (skeleton) car | Carter log 8 | Chock blocks at the bunk ends, low pyramid, 1–2 wrapper chains | 2–3 tiers | Chains released, logs roll off (suggest the same whole-car time) |

### Stake height scaled with rating (estimate)

Stake height needed for the load to reach the car's weight rating, with green logs at 0.9 t/m³ and **about 65% of the stacked space being solid wood** (the usual rule of thumb for stacked round wood: a 128 cu ft cord holds roughly 80–90 cu ft of solid wood):

| Car | Rating | Stake height to reach it |
|---|---|---|
| Flat 5, Carter log 8 | 4.5 / 7.3 t | 2.4 ft |
| Flat 10 | 9.1 t | 2.7 ft |
| Flat 15 | 13.6 t | 4.1 ft |
| SV log 10, 22 ft | 10.9 t | 4.4 ft |
| SV log 15, 26 ft | 13.6 t | 4.7 ft |
| Flat 20 | 18.1 t | 4.9 ft |
| SV log 15, 22 ft | 13.6 t | 5.5 ft |
| Log 35 | 31.8 t | 7.9 ft |

Suggestion: **stakes 4–6 ft, scaled with rating** (small cars carry 4 ft stakes and stay weight-limited). **The Log 35 needs a choice:** about 8 ft stakes wired across the top (tall stakes with cross-wire are documented on later standard-gauge cars, not on narrow gauge), a chained pyramid above 6 ft stakes to reach its rating, or stay volume-limited at about 24 t of logs.

### Log volume (estimate)

Volume for log cars = deck length × width × stake height (or the pyramid height on bunk cars) × 0.65 solid wood. At stake height most log cars come out close to their weight rating, so green logs stay weight-limited in practice; volume matters for lighter wood (lumber). Example: SV log 15, 26 ft, at 4 ft 6 in stakes holds about 13.1 t against its 13.6 t rating.

### To check

- **The Log 35's recorded stakes:** Car Prototypes gives "3' 6" deck (8' 0" with stakes)", about 4 ft 6 in above the deck, but no source is recorded for the stake height. Check it against the East Broad Top source the row came from.
- **A period stake drawing:** the Car-Builder's Dictionary (1879 and 1895 are already in the vault's sources) is the likeliest place for stake dimensions.
- **The 8 ft load cap** discussed for staked flats (an earlier suggestion) is superseded by "stack to the stake tops" if the stake rule above is adopted.
