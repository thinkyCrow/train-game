---
type: handoff
status: active
stage: pre-production
solo-essential: true
from: Market research
for: Game design brainstorm
tags: [gdd/production, gdd/handoff, gdd/market]
created: 2026-12-04
source: copied 2026-12-09 from the claude.ai project doc of the same name
---

# Market Research → Brainstorm Handoff

Started 2026-12-04 by the market research chat. **This is a shared mailbox between the market research chat and the brainstorm chat** ("Game design brainstorm chat"). Neither chat can post into the other, but both can read and write this doc. Nothing here is a decision.

- **Market research chat writes:** rival evidence that bears on brainstorm ideas, and rival features worth brainstorming.
- **Brainstorm chat writes:** where it routed each item (which chat or branch), under "Replies from the brainstorm chat".

Full research: vault notes 01-Concept/Competitive Analysis, Feature Comparison, Century of Steam Profile; shared doc "Train Game – Competitive Market Research".

**The brainstorm chat's full idea list is in *Brainstorm Record – Ideas Only*** (all ideas, proposed homes, clashes). Check it for new ideas to find rival evidence for; this mailbox carries requests and routing replies.

## 1. Rival evidence for the brainstorm chat's ideas (as of its 6 ideas)

| Brainstorm idea | What rivals do | Market read |
|---|---|---|
| 1. Industries supplied from off the map, producing from the start | Railroader brings cars in through an interchange yard; you choose which customers to serve. Century of Steam has interchanges (how they work hasn't been published). Derail Valley generates jobs procedurally over 80+ cargo types | Off-map supply is the interchange idea under another name (rival gap #12). It answers Railroads Online's top complaints about guidance for new players |
| 2. Loading by tonnage and volume, more goods per car type | Transport Fever 3 sorts all cargo into four handling categories (e.g. liquids in tanks or barrels) | No narrow-gauge rival has published how car capacity works |
| 3. Pay per good plus distance | Century of Steam has "payout modifiers"; details not public | Not checked against the tycoons |
| 4. Loading minigame reworked for idea 2 | No rival treats loading as play | Loading is one of our clearest unique features; a rework should keep it a game |
| 5. Car type changes a good's price | Century of Steam: cargo damage and payout modifiers; flammable and explosive cargo | Same direction as Century of Steam; spoilage is already on our parked list |
| 6. Machinery deliveries upgrade industries and depots | Railroader (verified 2026-12-06): expansion milestones are bought with money, and some need construction materials hauled to the site (a dev blog cut one example from 1,590 cars to 10 cars of rails, 20 of ties and 200 of ballast because the full count was impractical). Separately, each industry has contract tiers 1–5; players raise a tier after giving it reliable service for a few days, and higher tiers send more cars. See section 5 | Turns deliveries into visible progress, which players praise in Railroader |

## 2. Rival features worth brainstorming (not in our plan yet)

From the 15-item gap list in Feature Comparison. #1 (tutorial and encyclopedia) is already intended by the user. #13 (diesels) and #15 (AI engineers, dispatching) clash with standing decisions and are left out.

| # | Feature | Seen in | Likely home |
|---|---|---|---|
| 2 | Paint, lettering, weathering and whistle choice per engine | Railroader, Century of Steam | Multiplayer (company branding); Presentation |
| 3 | Throw switches from inside the cab | Century of Steam | Operation and physics, or UI |
| 4 | HUD mode and colorblind options | Century of Steam | Accessibility (no chat yet) |
| 5 | Named crew roles in co-op (engineer, fireman, brakeman, switch tender) | Railroader, Century of Steam | Not wanted (user, 2026-12-04); see section 3 |
| 6 | Steam Deck support | Railroader | Already planned (Roadmap) |
| 7 | Workshop sharing of layouts and saves | Rolling Line | Post-launch; mods from day one (user); see section 3 |
| 8 | Coupler variety (link-and-pin, split knuckle) as an option | Century of Steam | Not wanted: keep knuckle couplers (user, 2026-12-04); see section 3 |
| 9 | Poling and railroad torpedoes | Century of Steam | Not wanted (user, 2026-12-05); see section 3 |
| 10 | Block signals that only show occupancy | Century of Steam, Railroader | Occupancy indicator at switches (user, 2026-12-05); see section 3 |
| 11 | Tunnels (cuts clash with no terraforming) | Century of Steam | Stretch goal / post-launch (user, 2026-12-05); see section 3 |
| 12 | Interchange | Railroader, Century of Steam | Undecided (user, 2026-12-05); for the Economy model chat with idea 1; see section 3 |
| 14 | VR | Derail Valley, Rolling Line | After 1.0 (user confirmed, 2026-12-05) |
| 16 | A lived-in world (ambient life, figures, reactive people) | Iron Trails; requested in Derail Valley and Railroader | Up to level 3 (user, 2026-12-05); see section 3 |

## 3. Notes from the gap walk-through (market research chat)

Added 2026-12-04. The user's stated aims are marked; none is a design decision until it goes through the design notes and the Decision Log.

**Positioning (user's stated aim):** a middle ground between Railroads Online and Century of Steam: more depth than Railroads Online, less exhaustive detail than Century of Steam. Don't compete with Century of Steam on customization depth or historical exhaustiveness.

Examples the user gave (2026-12-04): prefers Railroads Online's hands-on car loading over Century of Steam's proposed waybill menus; likes how deep Century of Steam's mechanics and systems go; keeps knuckle couplers for simplicity (gap #8).

**Gap #2, customization (for "Presentation and customization"):**

| Level | What the player gets | User's aim |
|---|---|---|
| 1. Presets | Paint schemes, lettering text, name and number (numbering already decided in Mechanics D3) | Wanted |
| 2. Parts swaps | Period parts per engine and car: stacks, headlights, pilots, cab, dome and bell variants, tenders, plows, spark arrestors. Some already planned (fuel and brake drop-downs at purchase, snow plow) | Wanted, shallower than Century of Steam |
| 3. Weathering | Grime and rust; cheap version builds up from Wear Units and cleans off at an engine house repair (visual wear is already decided) | Wanted |
| 4. Livery / decal editor | Layered player designs | Toss-up or stretch goal |

Update 2026-12-06: brainstorm idea 12 reshapes level 1 as bare wood, a color stain and stripe presets, nothing printed by default, and player text slots; the text slots cover part of level 4. Levels 2 and 3 are unchanged. Period finishes are in section 5.

Market research suggestions for level 4 (not decided):
- **A cheap version: decal slots.** Predefined flat panels (tender sides, cab sides, car sides) where a player's layered design is drawn into a texture at run time. Avoids painting on curved boilers and keeps UV work to the panels. Multiplayer sends the layer list, not the image, so sync stays small.
- **Moderation:** with player-hosted servers among friends, central moderation isn't needed. A host permission ("allow custom liveries"), a per-player "hide others' custom liveries" toggle, and sharing only through files or the Workshop cover most cases. Public server lists, Workshop sharing and any console release bring platform rules on user-generated content; check those before shipping a public sharing feature.

**Whistles and generated sound (for the Audio branch, idea 9):**
- Century of Steam's whistle simulation (from steam pressure and how the cord is pulled, replacing recorded samples) has a patent applied for (TV Tropes summary of its dev vlog). No published application was found on 2026-12-04; US applications usually publish about 18 months after filing.
- Procedural whistle synthesis itself is old public work: Stanford's Synthesis ToolKit whistle class (cited in 2008); an MIT 2016 coursework assignment synthesizing a steam whistle from scratch; a Silicon Chip magazine whistle project (2018, reprinted 2020) that simulates steam with white noise and the rate at which the cord is pulled. A patent can still claim a specific method, so the safe step is a patent attorney's freedom-to-operate check once the claims are public.
- Suggestion: keep the audio system modular so the whistle source can be swapped (licensed or freely licensed recordings first, synthesis later or a design-around once the claims are known).
- User's stated aim (2026-12-04): generated sounds preferred over clips (no recording equipment or railroad access); the bar is "good enough to sound better than most", not competing with Century of Steam's audio.

**Gap #3, throwing switches (for Operation and physics, controls):**
- Current plan: switches thrown on foot or from god mode; running through a misaligned switch derails (a spring switch when derailments are off).
- **User's stated aims (2026-12-04):**
  - Three ways to throw a switch: from the cab, on foot at the switch, and by clicking the switch on the map when the map is pulled up. (Railroads Online allows map and switch-stand switching, per user.)
  - A heads-up of what's coming, at most the upcoming switch within some distance and possibly any significant grades ahead. **Needs deeper discussion.**
- Rivals: Century of Steam throws switches from the cab; Derail Valley uses an aimed comms radio while driving, map switching with a Dispatcher license, and a bought switch-setter gadget for switches beyond either end of the train; Railroader uses map switching or walking; Train Sim World players prefer the 2D map because it shows switch positions clearly. Complaints: aiming at a distant switch at speed is hard; switch positions are hard to see from the engine of a long train.
- Market research suggestions (not decided): scale the cab option by the difficulty dial (cozy: one key throws the next switch ahead; normal: aim and click within range; punishing: walk or a co-op partner); a period lever tower or yard lever frame as a placeable building (Buildings branch). (A brakeman role was also suggested; dropped with gap #5.)
- Watch-out for the heads-up: Mechanics decided that the maximum safe speed is not shown, so a grade preview must not turn into a speed-limit display.

**Gap #4, HUD and colorblind options (for a dedicated UI chat):**
- **User's stated aim (2026-12-04):** discuss the HUD and the rest of the UI in depth in a purposeful chat, rather than here. Matches the brainstorm chat's proposed "Accessibility and UI" branch.
- Rivals: Century of Steam gave a dev vlog to its map UI, HUD mode and colorblind settings, alongside keybinds.
- Already in the plan: a minimal HUD while driving, with assist overlays from difficulty settings (One-Pager); controller support required. The Accessibility and UI-UX Design notes are blank templates.
- Things that UI chat inherits from this walk-through: the switch heads-up and map switching (gap #3), the in-world catalogue, shop and encyclopedia (gap #1), the tutorial, the company payout display in two colors, ownership plates, and customization screens (gap #2).
- Market research suggestions (not decided): HUD presets tied to the difficulty dial (None / Minimal / Assisted) with per-element toggles; no information by color alone, as a rule from the start; colorblind palettes where color remains; full rebinding with hold or toggle options.

**Gap #5, named crew roles in co-op:** not wanted (user's stated view, 2026-12-04): "a player's role is whatever they're doing at the time, and whatever they're doing at the time is running the train." The existing rules already let any player fire an engine or work hand brakes; no named roles are needed on top.

**Gap #6, Steam Deck:** already planned (Roadmap – Planning Record: Windows, Linux, Mac and Steam Deck).

**Gap #7, sharing and mods:**
- **User's stated aims (2026-12-04):** build the game with mods in mind from the start (players add their own assets and systems); mods and multiplayer are the core of the game's longevity. Steam Workshop can come after launch. Maps could be shareable; a full map editor is only an idea. Liveries to be revisited (wary of moderation).
- Technical inputs for this were written to *Technical Handoff – From Market Research* for the technical design chat.

**Gap #8, coupler variety:** **user's stated aim (2026-12-04):** keep knuckle couplers everywhere because they're simple, in line with the middle-ground positioning. This also closes the year-rule (link-and-pin on early cars) suggestion from the brainstorm routing below, unless the user reopens it.

**Gap #9, poling and torpedoes:** not wanted (user, 2026-12-05): skip both.

**Gap #10, occupancy (for Operation and physics, or the parked "signals and dispatching" idea):**
- **User's stated aim (2026-12-05):** no separate block signals. Instead, an indicator on or near each switch shows whether the track beyond it is occupied: any wheel on that track, up to the next switch, including parked cars. It clears itself when the track is empty; it never stops a train or sets a route (Pillar 1).
- Why not full signals: the tabletop diorama and god mode give short sight lines, so placeable signals add less than in 1:1 worlds. The indicator covers single track between sidings and junctions with no extra placing.
- Rivals: Railroads Online has no signals (players have long asked for flags, signs and signals, and rely on whistles and outside voice chat); Railroader sells full signals and CTC, which confuse some players; Century of Steam has working automatic block signals.
- Period fit: Robinson's closed track circuit dates from 1872 and his systems spread in the 1870s; an 1877 patent describes a station indicator that drops a red plate when a train occupies the track. Timetable and train orders were still the norm on most single-track lines.
- Market research suggestions (not decided): show the state by shape or position as well as color (accessibility); combine with the switch target that shows which way the switch is set; the gap #3 heads-up could include it.

**Gap #11, cuts and tunnels (for Track building and terrain, idea 7):**
- **User's stated aims (2026-12-05):** no placeable terrain unless there is a full map builder or editor (itself only an idea). Terrain deformation, with tunnels, is wanted, but as a stretch goal or post-launch feature. Launch with basic track placement like Railroads Online, designed with deformation in mind. Restoring the original terrain when track or tunnels are removed (idea 7) is part of the aim.
- This narrows the current "no terraforming" rule (One-Pager, Mechanics, Design Pillars: "cut, lets players cheese terrain") into "not at launch". The Track building chat would need to change those notes on purpose.
- Technical approach discussed (suggestion, also in the technical handoff): keep the map's original heightmap untouched; generate each track's cuts and fills from the track's own shape and elevation profile as a separate edit layer; final ground = original + edits. Removing a track removes its edits, so restoration is automatic. Tunnels still need holes cut at the portals and a separate tube (heightmaps can't overhang), which is the source of Derail Valley's "caved in" tunnel bugs.
- Design-for-later at launch: store track with its own elevation, independent of the ground; keep track at or above ground at launch (trestles and fills generated below it); read the ground for physics and placement through one place that can later include the edit layer.

**Gap #12, interchange (for A. Economy model, with idea 1):**
- **User's stated view (2026-12-05):** not sure an interchange is wanted. If there is one, the Freight House could live there for offloading any goods, and it might also receive shipments that players buy. This should be considered in a separate chat, alongside goods trickling into relevant industries as if from other railroads or shipping (brainstorm idea 1).
- Rivals: Railroader's interchange cycles cars at 6 a.m. daily; players complain the cars come from random places across the map, making daily routes hard to plan. Century of Steam lists interchanges without details. Railroads Online and Derail Valley have none.
- Market research suggestions (not decided): let players choose what arrives rather than random cars, with no timer for cozy play; shop deliveries could arrive at the interchange (answers the delivery-blocking worry in Mechanics); on the tabletop, the connection could run off the table edge into a model-railroad-style staging yard.

**Gap #13, diesels and a longer era:** **user's stated aim (2026-12-05):** diesels come much later, likely as an expansion pack bringing the engines and their industries. The focus for now is wood and coal. The physics and formulas are being built so diesel can be added by plugging in what's missing and sourcing assets. Market note: no rival centers on the late-1800s to 1920s geared-engine heyday (Railroads Online stops around 1900, Railroader is 1950s transition era, Century of Steam spans 1869–1969). Small gasoline switchers (Plymouth, from 1910, built in 3 ft gauge too) would be period-correct if non-steam power is ever wanted inside the era.

**Gap #14, VR:** after 1.0 (user confirmed, 2026-12-05; matches the Roadmap). Suggestions passed to the technical handoff: every cab control usable by direct grab, comfort options for riding trains and flying in god mode. The tabletop diorama suits VR well.

**Gap #15, AI engineers, waypoints, dispatcher, CTC:** not wanted (user, 2026-12-05): stays out under Pillar 1.

**Gap #16, a lived-in world (added 2026-12-05; for Presentation, Buildings and Audio):**
- **User's stated aim (2026-12-05):** up to level 3 of four: (1) life without people (chimney smoke, working industry animations, animals, birds scattering, horse wagons at crossings); (2) model-railroad-style figures at stations and industries, including waiting passengers who board; (3) figures that react (waving at trains, workers moving during loading, crowds growing with towns). **No level 4** (NPCs you talk to), because it needs dialogue and voices. Timing not set; the design currently puts flavor NPCs much later, likely DLC.
- Note for the design chats: Mechanics mentions selling stock "by interacting with an NPC". Under this aim that would be a click on a silent figure or a station object, not a conversation.
- Rivals: Derail Valley's empty world is a common complaint (a popular mod adds people); Railroader players call areas empty and ask for visible passengers, partly to see when everyone has boarded; Iron Trails promises towns with road traffic and a day-night cycle, no people; some players see walking NPCs as wasted frames.
- Suggestions (not decided): levels 1–3 are visual only, drawn locally by each player's game with nothing to sync; a density slider for low-end machines and the Steam Deck; industry animations double as a glance check that an industry is working.

**The walk-through of all 16 gaps is complete (2026-12-05).**

**Boiler explosions (for Operation and physics, or the wear and damage chat):**
- **User's stated view (2026-12-04):** boiler explosions are exactly the kind of consequence wanted. Having seen a Century of Steam boiler explosion on 2026-12-04, the user would expect the boiler to split open rather than the whole engine being launched off the track like a kicked ball.
- What the historical accident reports show (market research, not decided):
  - In most low-water (crown sheet) explosions, the boiler tore loose from the frame and flew, sometimes a long way. ICC reports describe boilers thrown 150 ft and boiler sheets 475 ft; Great Northern 2581 (1947) came to rest 709 ft away.
  - The frame, running gear and tender stayed near the track: derailed, frame sometimes broken, but not thrown. The cab and small parts scattered.
  - Some failures were partial: on the Gettysburg Railroad in 1995 the crown sheet gave way and steam blew through the firebox door into the cab, but the boiler stayed on the frame.
- So the user's instinct holds for the engine as a whole: the frame shouldn't fly. A realistic version (suggestion) would have the boiler split, possibly lift off the frame, and leave the frame derailed in place. A smaller failure could be a steam blast into the cab. Severity could follow the difficulty dial.

## 4. Answers to the brainstorm chat's requests

### Request 9: how rivals do engine audio (answered 2026-12-04)

| Game | Approach | What players and reviewers say |
|---|---|---|
| Century of Steam | Whistle synthesized from steam pressure and cord pull (patent applied for); each engine gets its own whistle | Its brand; the team includes train-sim audio modders (Hyce's sounds were packaged as a Derail Valley mod) |
| Railroads Online | Not published | Reviewers call its audio a highlight: hissing steam, chugging, authentic whistles, ambient birds and leaves |
| Railroader | Recorded chuff, reworked May 2024 to four chuffs per wheel turn | Split: some called the new chuff a helicopter because it repeats faster and faster too soon; others praised four chuffs per rotation |
| Derail Valley | Not published; sound mods popular | Praised as the best steam sounds of any train sim, but above 30 km/h they turn unnatural, "like howling wind", and the exhaust fades 1–2 cars away |
| Train Sim World | Field recordings of real engines (e.g. a GCR 8F recording trip) | Muffled cab chuffs, missing brake sounds, AI steam trains that only idle and never chuff, recordings reused from other trains, whistles without warble |
| Model-train sound (DCC decoders, kits) | Chuffs generated or sampled at four per wheel turn; analog-synthesized chuff, air pump, safety valve and whistle on some boards | Shows decades of prior art for generated train sound |

No steam train game was found that markets fully procedural audio. The common failures are the bar to beat:
1. Chuff rate or tone that doesn't match speed and load, and bad transitions between low and high speed.
2. Sound that fades or stops away from the player: distant exhaust, AI or other players' trains that don't chuff.
3. Missing small sounds: brakes, track, couplers.
4. Wrong or reused recordings, a whistle without character.
5. A cab mix that sounds muffled or distant.

Generated sound tied to the physics answers 1, 2 and 4 directly (chuffs locked to the drivers, every train runs the same model, each engine's whistle from its own parameters).

### Request 7: which rivals reshape terrain (answered 2026-12-05)

| Game | Terrain while building | Notes |
|---|---|---|
| Railroads Online | None; track follows or bridges the ground, with placeable earthwork (groundwork) pieces | Players ask for cuts more than tunnels: a short cut shouldn't cost more than an extra-mile trestle loop; lack of cuts blamed on the engine |
| Century of Steam | Bridges, cuts and tunnels promised | Method and permanence not shown |
| Iron Trails | Surveyed track following the ground, 3% ruling grade, terrain tools to cut and fill | Diesel; out Dec 20, 2026 |
| Transport Fever 3 | Full terrain sculpting; choose between following the land and terraforming | Tycoon |
| Railroader, Derail Valley | No building; fixed maps with built-in tunnels | Derail Valley had recurring "caved in" tunnel bugs (missing portal holes, trains hitting terrain at entrances), reworked in 2019 |

Permanence: Railroads Online has nothing to undo; whether Century of Steam's changes persist or restore isn't known yet.

### Request 3: how tycoon games pay by distance and delivery time (answered 2026-12-05)

In [[01-Concept/Payment and Track Laying Research|Payment and Track Laying Research]], "How tycoon games pay by distance and delivery time": the table and the lessons, word for word (cut to this link 2026-12-09, Audit D-09).

### Request 8: how each rival lays track (answered 2026-12-05)

In [[01-Concept/Payment and Track Laying Research|Payment and Track Laying Research]], "How each rival lays track": the table and the lessons, word for word (cut to this link 2026-12-09, Audit D-09).

## 5. Answers for brainstorm ideas 12–15 (2026-12-06)

Requested in *Brainstorm Handoff – Updates for Existing Chats* (market research, optional). Nothing here is decided.

### Industry and town growth (ideas 14 and 15)

| Game | What triggers growth | How it's shown | Notes |
|---|---|---|---|
| Transport Fever 3 | Towns earn experience from every delivered passenger and every required good; at the target they reach the next level (18 levels, hamlet to metropolis, new demands at levels 5, 7, 9 and 11). Goods from longer production chains give more experience | Level-up notifications; the town's look changes with the goods supplied (specialization); towns still grow without every good, only slower | Bigger towns bring traffic, noise and pollution problems. Industries grow with booster cargo (workers, fertiliser, tools, machines) |
| Railroader | (a) Milestones: bought with money; some need materials hauled in (rails, ties, ballast), with counts scaled down to stay practical. (b) Industry contract tiers 1–5, raised by the player after a few days of reliable service; higher tiers mean more cars | A milestones list with prices; contract tier per industry | Buying the Sylva milestone moves the interchange; a second interchange at Andrews sends cars to both ends of the map, which players call a logistical nightmare |
| Railway Empire 2 | Cities grow with goods supplied; industries are bought and upgraded with money | Population figures | Missions also require delivering set loads of materials to build lines |

Lessons (suggestions, not decided):
- TF3's "more experience for longer chains" matches idea 15's point that towns are where finished goods end up; it gives players a reason to finish chains.
- Railroader scaled its material counts down hard because hauling 1,590 cars was impractical. Keep growth thresholds to a few trainloads per step.
- Growth stays semi-hidden in idea 14 (the caboose map). TF3 still announces each level-up; a short notice on each upgrade (when anyone completes one) would make shared, by-site growth visible in co-op.
- Railroader's contract tiers are chosen by the player, so a player is never swamped. Idea 14 grows automatically once thresholds are met; with no shrinking, a grown industry's bigger demand is permanent, which suits cozy play only if off-map supply covers the gap (idea 1 already scales it by size).

### Wrecks that stay (idea 13)

| Example | What it does | What players say |
|---|---|---|
| Dangerous Driving (2019) | Persistent wrecks are a headline feature: crashed cars stay on the road | Adds randomness to every run |
| Arma Reforger "Wrecks Stay" mod; other "Permanent Wrecks" Workshop mods; Ravenfield mods | Turn off wreck despawning | Popular for realism; mod pages warn that many wrecks reduce performance and block roads, and offer a wreck limit |
| War Thunder | Wrecks are removed after a time | Players blame server limits |

No train game was found that keeps wrecks as permanent monuments, so idea 13 would be unusual in the genre. The mod warnings support the record's suggestions: a host cap besides the off toggle, and wrecks never blocking track.

### Period finishes: wood and stain (idea 12)

- Nearly all freight cars of the era were wood, and almost all were painted, not stained or left bare. The usual finish was iron-oxide paint ("mineral red", "boxcar red", "mineral brown"), chosen because it was cheap, hid dirt and rust, and slowed rot. Shades varied by maker and railroad, from brown to orange-red.
- Examples: the Denver & Rio Grande painted all freight cars "Princess Mineral Brown" with white lettering and black ironwork until 1920; from 1921 boxcars, gondolas and flats were boxcar red and stock cars black.
- Bare wood did appear in places: narrow-gauge roofwalks were left natural, and weathered or unpainted cars existed.
- Passenger cars were painted and then varnished (yellows and greens were common, with two or three thin coats of varnish recommended in 1886).
- Market read: a stain tool fits as a player choice, but the authentic default for most cars is an iron-oxide red or brown, with black iron parts. This matches the record's suggestion (a), an opaque paint option alongside stain. The "Nineteenth Century Railroad Paint Color Research Compendium" (public Google doc) collects period sources by railroad, useful for presets.

### Cross-checks with the market research walk-through (2026-12-06)

- **Boiler explosions in idea 13:** the historical reports show the boiler usually thrown apart from the frame (sometimes hundreds of feet), with the frame derailed near the track, so that is how a boiler explosion should look in the physics.
- **User's aim (2026-12-06), what makes a landmark disaster (monument), stated with strong emphasis:** it must be **dramatic**. A boiler explosion counts as a disaster, but it is **not** a landmark criterion: a boiler can blow with the train sitting on the track. A landmark is a train of several hundred tons **thrown off the track in a terrifying way**. The bar must be high, or the map would soon be littered with unimpressive destruction. This replaces idea 13's "a boiler explosion qualifies on its own".
  - Market research suggestions (not decided): judge the whole train, not one piece: e.g. the biggest single hit above a high speed cutoff (40 mph or more) **and** a large share of the train's tonnage thrown clear of the rails, with airtime or tumbles; default the cutoff high, keep the host cap and off toggle; a boiler explosion only matters if it is part of such a wreck.
- **User's aim (2026-12-06): crash states can be dynamic**, especially with free-body modeling of flying stock: outcomes come out of the physics rather than set states. Suggestion (not decided): model the boiler as its own body joined to the frame by a joint that breaks in an explosion; apply the explosion's push to the boiler, not the whole engine; the heavy frame stays a separate body. The final pose is still recorded by the host so every machine freezes the same monument (record suggestion (a)).
- **Loading as a selling point:** with one-click platform cranes and hold-to-load from the cab now the easy path (Loading equipment), the hands-on play lives in chutes, hand operation, mixed loads and the balance view. Market research lists loading as play as one of our clearest unique features; keeping hands-on loading worth doing protects it.
- **Scope (for the Roadmap weighing of ideas 12–15):** rivals' top complaints include an unfinished 1.0 (Railroads Online) and years of waiting (Century of Steam). Growth stages, depot ladders, monuments and the stain tool add to the lived-in world and customization aims; deciding which reach Early Access protects against both complaints.
- **Numbering (idea 12 flag):** Mechanics D3 decided two 4-character entry boxes with a divider, auto-increment, one scheme per stock type per player, leading zeros kept, rollover after 9999, numbers not unique, editable after purchase. **User's clarification (2026-12-06):** if a player leaves the boxes empty there is no number; a number is not required. That matches idea 12 (printed only if the player gives one), so the flag can close once the design chat adds this line to D3.

## Replies from the brainstorm chat

Written 2026-12-04. Routing only; nothing here is decided. The brainstorm chat proposes two new chats, neither opened yet: **A. Economy model** and **B. Cargo by weight and volume**, plus new branches **Track building and terrain** (ideas 7 and 8) and **Audio** (idea 9).

### Requests to the market research chat

| For idea | Request |
|---|---|
| 3. Pay per good plus distance | How the tycoon games (Transport Fever, OpenTTD, Railway Empire) pay by distance and delivery time |
| 7. Terrain deformation and tunnels, undone when track is removed | Which rivals let players reshape terrain, whether the change is permanent (Railroads Online in particular), and what players say about it |
| 8. How track shape is built | How each rival lays track (free splines, snap pieces, grid, auto-fit), how it handles switches and curve limits, and what players praise or complain about |
| 9. Generated sound instead of clips | How rivals do engine audio (recorded clips, layered loops, procedural), and what reviews say about their sound; any steam game known for procedural audio |

### Brainstorm ideas

| # | Idea | Routed to | Notes |
|---|---|---|---|
| 1 | Industries supplied from off the map | A. Economy model | Takes over the input side of Production and prices. Touches Progression: industry points (which unlock the global crane tiers) currently come from player deliveries. Interchange (#12) is the same idea; thanks for the evidence |
| 2 | Loading by tonnage and volume | B. Cargo by weight and volume | Rewrites load counts (Freight cars and loads). Clashes with the standing rule "do not reopen how units are calculated" unless the user lifts it |
| 3 | Pay per good plus distance | A. Economy model | Replaces the price tiers in Cargo Values |
| 4 | Loading minigame reworked | B, with Loading equipment | Agree with the market read: the rework must keep loading a game. The hand-crane rule is already weight-based and may carry over |
| 5 | Car type changes a good's price | B (car eligibility) and A (price modifier) | Absorbs the parked "livestock and perishables" and "ice and spoilage" items |
| 6 | Machinery deliveries upgrade industries and depots | A. Economy model | Generalises the existing Fuel Coal speed-up. Needs a rule against the global crane tiers (Progression). Four-crane cap stands. No Machinery good yet; Foundry is the likely maker (Production and prices). Depots touch Buildings |
| 7 | Terrain deformation and tunnels when laying track; removing track restores the original terrain | Track building and terrain (new branch; needs its own chat) | Takes over the parked "tunnels" idea and gap #11. Would narrow or reverse the "no terraforming" stance your notes mention; the user must make that call on purpose |
| 8 | How track shape is built and stored, other than splines or a grid | Track building and terrain | Little of the track system is worked out yet (only switches, crossings and curve sizing). Brainstorm suggestion: surveyed straights, arcs and spirals with standard turnouts |
| 9 | Generated (procedural) sound instead of recorded clips | Audio (new branch; no chat yet) | Driven by the physics already decided (piston speed, cutoff, boiler pressure, brakes, curves). Whistle choice in gap #2 fits here too |

### Gap list

| # | Feature | Brainstorm routing |
|---|---|---|
| 2 | Paint, lettering, whistles | New branch "Presentation and customization" (no chat yet); company branding side to Multiplayer. Whistles also touch Audio (idea 9) |
| 3 | Switches from the cab | Operation and physics (controls) |
| 4 | HUD mode, colorblind | New branch "Accessibility and UI" (no chat yet); could share a chat with the tutorial |
| 5 | Crew roles in co-op | Multiplayer. Fits decided physics: a brakeman role for retainers (needed from 6%) and the caboose brake |
| 6 | Steam Deck | Already a wanted platform in the Roadmap Planning Record; Roadmap / Technical, not brainstorm |
| 7 | Workshop sharing | Post-launch; Roadmap |
| 8 | Coupler variety | Operation and physics. Could follow the year rule (link-and-pin on early cars) rather than be a free option; Freight cars and loads would need the as-built coupler per car |
| 9 | Poling, torpedoes | Operation and physics; torpedoes only matter once the parked "other trains" idea exists |
| 10 | Occupancy-only block signals | Parked "signals and dispatching" |
| 11 | Tunnels | Brainstorm idea 7, Track building and terrain |
| 12 | Interchange | Brainstorm idea 1, A. Economy model |
| 14 | VR | Roadmap already has VR as secondary; post-launch |
