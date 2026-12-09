# Handoff – Unloading cranes and gondola unloading

From the **Freight cars and loads** chat to the **Loading equipment** chat, 2026-12-06. Related: [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]] (E2, E2b, E2c), [[Game Projects/Railroad Game/03-Content/Rolling Stock|Rolling Stock]], Pending Decisions Log ("Loading and capacities").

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
