---
type: archive
status: superseded
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/archive]
created: 2026-12-01
---

# Pending vault updates
(All held decisions through 2026-12-01 17:59 were written to the vault; archive: pending_decisions_written_2026-12-01.md)

Open items:
- Lidgerwood / Universal clearances (user researching)
- Coupler single values; loading curve for manual heavy lifts; Mail unit check; wide L+ flat; chutes/spouts, hand trucks, livestock, autos/coaches rates; box/reefer stopped-train or ramp; tender rules reword done (Mountaineer exception)

## Held since vault write (2026-12-01)
- (19:32) DECIDED: chute and spout loading timed by weight per second (kg/s). Grain elevators not simulated (visual animation only, maybe).
- (19:57) DECIDED: multiplayer (rudimentary co-op) is part of the first playtest; game should encourage multiplayer. (Road to Playtest updated.)
- (19:57) USER DIRECTION (map): rolling hills with a mix of grades; bigger maps with wide open stretches for flat-out running; a few pre-generated, somewhat curated maps plus a map generator. Map session needed (trip-time assumptions in level curve may not fit 16 km²).
- Chute/spout direction under discussion: 4x real high rates in kg/s (coal 1,000, ore 1,320, water 660, kerosene 480, crude 420; grain at bulk rate ~1,000); viscosity modifier (1/visc)^(1/7) for liquids; liquids via racks/manifolds (one valve, several cars); player opens gates/valves by hand. Pacing notes: recheck K, define unloading times, watch Water vs Logs starter.
- (20:05) Logs stay crane-loaded (no rollways). Hand trucks confirmed dropped (cranes load box/reefer through the door) - vault mentions cleaned up 2026-12-01.
- (20:05) USER IDEA: Fuel Coal gets its own chute at the Coal Mine. Two chutes at mines spaced so one long car sits under both, filling large cars at twice the rate; small cars can't reach both. (Mixing issue: see chat - suggestion: each chute has a Coal / Fuel Coal selector.)
- (20:05) Sand towers wanted (not priced yet). Existing building prices: Woodshed $200, Coaling Tower $300, Water Tower $150, Telegraph Station $100. Coaling and sand towers feed by chute; water tower spout starts pouring past a downward angle (user idea).
- (20:12) DECIDED: two chutes of the SAME good, spaced so a long car sits under both (double rate for big cars). Coal vs Fuel Coal: separate tipple/track or selector - pending (see chat).
- (20:12) DECIDED: Sand Tower $150 (same as Water Tower); not needed to run, expected in hilly areas after long grades. Sand is a bottomless supply for now; no sand good (no new goods for now).
- (20:12) Chutes (like water spouts) open based on angle (user idea, confirmed).
- (20:12) DECIDED: Ice and Ice Houses = possible future update/DLC. For now reefers are assumed always fully iced (that's why there's no spoilage).
- (20:14) DECIDED: Coal Mine has one tipple over two loading tracks: track 1 Coal, track 2 Fuel Coal, each with two chutes (same good) spaced so a long car sits under both. Player picks the product by picking the track (no selector). Historical basis: tipples delivered sizes to cars on separate tracks.
- (20:19) DECIDED: Iron and Copper ore mines use the two-chute tipple on one track (same good), so large cars load faster; Gold Ore stays crane-loaded.
- (20:19) USER IDEA: oil loading racks at Oil Fields too; each spout has its own valve plus a master shut-off that closes all. Spout count to decide (see chat).
- (20:19) USER IDEA (disasters): a fire disaster; implementation and how players deal with it unknown - idea only. Note: lineside fires from sparks were dropped from 1.0 earlier.
- (20:22) CORRECTED IN VAULT: platform upgrades are GLOBAL - one industry level for all industries; 1 point per unit delivered to any industry (I had written "to that industry"). Fixed in Mechanics E2b, Progression, Decision Log.
- (20:30) DECIDED: liquid loading racks (Oil Field, Refinery) follow the global industry tiers by spout COUNT only (2 spouts H1/H2, 4 at H3/S1 and S2); per-spout rates stay constant all game (gravity doesn't improve). Chutes, hoppers and liquid flow rates are constant. Larger chutes as an upgrade rejected for now (would change size mid-pour). Each rack spout has its own valve + master shut-off.
- (20:30) CORRECTION (user): water was not loaded from oil-style racks. Water loads from elevated water-tower drop spouts and water columns (standpipes); track pans not used. Pumping Station: water columns fed from its tank (count TBD, suggested 2 fixed).
- (20:35) DECIDED: exception to "upgrades only take effect when idle": platform cranes can change mid-work (e.g. hand -> steam once S1 is unlocked and Fuel Coal is delivered, they start working faster). Extra cranes added to a platform appear with a short build animation (user idea). Visual difference hand vs steam: stack/boiler vs crank (decided earlier).
- (20:35) USER IDEA/DECIDED: water towers that players place use DROP SPOUTS (open by angle); the Pumping Station (water industry) has a water tower feeding WATER COLUMNS (standpipes) with a valve to open. Columns can also fill tenders. The split is mostly visual. Flow rate comparison: see chat.
- (20:37) DECIDED: hand-to-steam swap uses a short ~5 s build animation. If a steam platform runs out of Fuel Coal, its cranes revert to hand cranes with a similar ~5 s animation (and switch back to steam when coal is delivered). (Suggest: loading pauses during the 5 s.)
- (20:41) DECIDED: crane swaps pause loading (no change mid-lift). Coal delivered before a hand-swap build starts cancels it; delivered mid-build, the crane comes out steam again. USER IDEA: hide the build with a crate/box around the crane (exact animation later).
- (20:41) DECIDED: player-placed water towers come in two variants: drop spout (pours once pulled down far enough) or a swing pipe (column-style) opened with a valve.
- (20:41) DECIDED: chutes, hoppers and pipes keep flowing until the player turns them off (semi-hands-off; less automatic than one-click cranes). Open: what happens on overflow (see chat).
- (20:46) DECIDED (chute/spout/pipe flow rules): overflow spills and is lost (comes out of the store, earns nothing) and leaves a visual mess that fades after a while. If the industry store runs out, flow stops. A chute or valve left open with no car keeps dispensing until the store is empty (harsh but fair).
- (20:46) DECIDED: rolling loads allowed for every loading type except livestock (cattle/chickens need the car stopped at the ramp). Platform cranes already keep loading while a car with room is in range, so a skilled player can slow-roll a train through a platform. Note: train cranes may then need more utility (fine if they become partly flavor with some utility).
- (20:50) NOTE: Gold mine is the only industry without a platform so far (more later, with map/industry placement). USER LIKES: train cranes transferring loads between cars (idea).
- (20:52) DECIDED: loaders (Barnhart, Lidgerwood, Model C, Universal) may do minimal rerail work in manual mode within their ratings (empty/light cars, one end of small early engines; no outriggers so tipping risk applies).
- (20:56) DECIDED (bulk chutes): 2x real rate per chute, two-chute tipples (S cars reach one chute). Coal and Fuel Coal 500 kg/s per chute (M 10 s, L 15 s, L+ 19 s with 2 chutes; S 6 s); Iron and Copper Ore 660 kg/s per chute (M 9 s, L 14 s, L+ 19 s; S 5 s). Trains with 2 chutes: coal S 1.0 / M 1.7 / L 2.5 / XL 3.8 min; ore 0.8 / 1.5 / 2.3 / 3.4 min - about 45-85% faster than crane platforms on 1 t goods, level with cranes' best cargo late (spotting excluded).
- Still open for non-crane loading: grain chute rate (suggested bulk 1,000 kg/s, 1 chute through the door); Pumping Station water columns (suggested 2 fixed, 660 kg/s); oil rack rates (suggested Kerosene ~120 kg/s, Crude ~105 kg/s per spout, pipe area 1/4 of water x viscosity x density) and crude XL ~9 min over band; livestock (~4 s per head suggested) and Stagecoach/Automobile (~20-30 s each suggested) rates.
- (21:02) USER IDEA/DECIDED: Pumping Station uses a SINGLE water column, with two rates: gravity-fed (slower) and steam-pumped (faster); the steam pump needs Fuel Coal delivered like the steam platform cranes. Suggested: gravity 330 kg/s (2x real), steam pump 660 kg/s (4x real), pump available with S1 (third tier). Pump coal use TBD.
- (21:06) DECIDED: Pumping Station steam pump unlocks with S1 (third tier); same principle as steam cranes (runs at the steam rate while it has Fuel Coal, back to gravity when it runs out). Pump engine from the LIGHT class of the user's steam table (light dock/pier: 6x8 to 7x10, 80-100 psi) since pump engines were smaller. Exact figure and coal use: see chat.
- (21:10) DECIDED: player-placed water towers have no steam pump option (gravity only) - keeps the Pumping Station the place to fill tank cars.
- (21:10) DECIDED (oil racks): Kerosene ~120 kg/s, Crude Oil ~105 kg/s per spout (2x real for a pipe ~half a water column's area); spouts follow global tiers (2 at H1/H2, 4 from H3/S1). Tweak in playtesting (oil pays ~4x logs per car, may keep $/hr even).
- OPEN: crane steam duty assumption (engine working ~half of each lift) - user questions it; may readdress (cycle-based duty ~60-70%).
- OPEN: Pumping Station pump engine size (light class 6x8@80 vs 7x10@100) - depends on how often players pump; 9 industries use Water.
- (21:13) DECIDED: Pumping Station steam pump: light-class small engine 6x8 @ 80 psi, full stroke, running the whole time it pumps, coal x50 (~2.3 t/h while pumping); Fuel Coal depot holds one M car (~10 units) = ~4.3 h of pumping (~600 L / ~1,040 M tank cars, ~60 L-train fills). Rates: gravity 330 kg/s, steam 660 kg/s, single column. Crane steam duty stays at "about half the time" for now.
- (21:23) DECIDED: grain loads through one chute (box car door) at 1,000 kg/s: S 5 s, M 12 s, L 18 s per car; trains S 0.8 / M 2.0 / L 3.0 / XL 4.5 min.
- (21:23) Chickens are crane-loaded (stackable coop racks placed through the stock car door). USER IDEA: heavy cranes (Traveling Derrick, OZ) load a flat car's Stagecoaches/Automobiles in one lift on a slab (not strictly historical); self-loading stays.
- (21:30) DECIDED: Stagecoaches and Automobiles load by rolling on, ~30 s per vehicle, one at a time; "auto-loading" (player interacts with the vehicle and it rolls into place by itself, no NPCs). Slab one-lift idea parked for later. NPCs (flavor, busy look) = much later, likely DLC.
- (21:30) USER NOTE (livestock loading feel): animals nearest the chute go first and the herd pushes toward the opening; several animals move at once in single file (one entering the car while one or two walk the chute).
- (21:41) DECIDED: cattle load at 2 s per head (one ramp, car stopped; M car ~26 s, L ~32 s; trains M 4.3 / L 5.3 / XL 7.9 min). Vehicle roll-on rate: user trying 10 s per vehicle (15 s looked slow) - pending.
- (21:51) DECIDED: Automobile = Model T-size car (~11'2" x 5'6", ~1,200 lb); counts stay S 1 / M 2 / L 2. Touring car dropped. Stagecoach (Concord, 12'8" x 6'6", 2,500 lb) fits 2 on an M flat to scale (table has 1) - open. Price flag: Automobile $2,800 was set for a Model K-class car (see chat).
- (21:51) Finding: vehicles longer than the deck width can't turn square off a side ramp; a car-floor-height platform alongside (angle on) or end loading works. USER IDEA: automobiles roll straight out of the factory onto the cars (history: see chat).
- (21:56) DECIDED: vehicles load like cattle: the car is spotted at the loading point (no driving car to car along the train). Automobile stays $2,800 as a late-game reward (many materials, like gold); "Model T" only describes its size class, not a specific model. Wide-door box cars: only if historical references are found (none for narrow gauge so far; standard-gauge "automobile"/"buggy" box cars were 40-50 ft with wide or double doors).
- (22:02) DECIDED: vehicle roll-on rates: Stagecoaches 15 s each, Automobiles 13 s each (one at a time, car spotted at the loading point). Factory-exit layout accepted: factory door before the car along the track, ~14 ft dock at car-floor height, vehicles angle onto the flat. OPEN: Stagecoaches per M flat (fits 2 to scale; table says 1).
- (22:02) USER IDEA: an optional overlay (toggle on/off) showing loading points for each good, so players know where to stop a car to load.
- (22:06) DECIDED: Stagecoach M flat carries 2 (was 1) -> M car $2,400. Stagecoach model/size basis: 9-passenger Concord at the shorter measured size (~12'1" long, Heinz History Center coach, 145.5 in; ~6'6"-7'6" wide incl. hubs, ~9'7" tall, ~2,500 lb). Two per M flat = ~24'3" on a 26' deck. (Loading table, Content Lists value tables need the update.) Automobile size class: Model T (~11'2" x 5'6").
