---
type: concept
status: draft
stage: concept
solo-essential: false
tags: [gdd/concept, gdd/market]
created: 2026-12-04
---

# Feature Comparison: rivals against our plan

> **Dated research (decided 2026-12-09):** the rival findings in this note are as researched on 2026-12-04 and are not kept current. The "Our plan" column of "System by system" is kept current (last updated 2026-12-09); the plan itself lives in the [[01-Concept/One-Pager|One-Pager]], [[06-Production/Scope and Roadmap|Scope and Roadmap]] and the design notes.

Researched 2026-12-04. Our side comes from [[01-Concept/One-Pager|One-Pager]], [[01-Concept/Design Pillars|Design Pillars]], [[02-Design/Core Loop|Core Loop]], [[02-Design/Mechanics|Mechanics]], [[02-Design/Progression and Economy|Progression and Economy]] and [[02-Design/Multiplayer and Social Design|Multiplayer and Social Design]]. Rival details and sources: [[01-Concept/Competitive Analysis|Competitive Analysis]]. Shared copy (Design comparison tab): [Train Game – Competitive Market Research](https://claude.ai/artifact/SUmRDBgJKwEwUyQgg6focw).

**Everything under "pull" is a suggestion, not a decision.** Ideas worth brainstorming are passed to the brainstorm chat through the [[06-Production/Working Record/Handoffs/Handoff - Market research and brainstorm mailbox|Handoff - Market research and brainstorm mailbox]].

## At a glance

Our plan already matches or exceeds the rivals on physics, track building, firing and co-op structure. It differs on purpose in three places: **no automation** (Railroader's AI engineers and dispatching are ruled out by Pillar 1), **a tabletop diorama** instead of a 1:1 open world, and **one game from cozy to punishing** through the difficulty dial.

| | Count | Examples |
| --- | --- | --- |
| Systems where we match the best rival | 7 | Track tools, steam force model, derailments, wear, firing, passengers, co-op scale (16) |
| Systems only we plan | 8 | Difficulty dial, diorama framing, crane loading tiers, wrecking cranes, companies with payout shares, unlocks that carry between games, geared families, fuel deliveries that stock stations |
| Rival features our plan lacks | 15 | Tutorial and encyclopedia, paint and lettering, switches from the cab, accessibility options, crew roles, Steam Deck, Workshop sharing, coupler variety, poling, block signals, tunnels, interchange, diesels, VR, AI dispatching |

## System by system

RO = Railroads Online, CoS = Century of Steam, RR = Railroader, DV = Derail Valley.

| System | What rivals offer | Our plan | How we differ | What we could pull |
| --- | --- | --- | --- | --- |
| Track building | RO: track, switches, turntables, trestles, embankments, vegetation clearing. CoS: bridges, cuts and tunnels (track tools still in progress, Aug 2025). RR, DV: none | Free track, the last system built (prototypes use prelaid track); freehand or length-and-radius curves; 30 ft tightest curve; advised and practicable curve limits for every engine and car; bridges of any length; turntables and wyes; axe and pick for clearing; **no terraforming** | We forbid cuts and fills, so terrain stays a real obstacle; track costs nothing | Decide whether tunnels (on the ideas list) answer CoS's cuts and tunnels without breaking the no-terraforming rule |
| Driving controls | RO: first-person regulator, valves, brakes. CoS: detailed firing; whistle sound driven by steam pressure. RR: real valve gear and cutoff; AI can drive. DV: full cab sim, VR hands | Regulator and reverser 0–100% as a simple view of a detailed force model; grab levers or a shortcut mode; controller required; cozy auto-cutoff and a cutoff assist; automatic injector by default | Only we plan one control set that runs from cozy to full cutoff skill | Pressure-driven whistle (CoS) for Audio Design; Steam Wheels' one-lever cosy mode as a reference for our cozy preset |
| Firing and fuel | RO and CoS: wood and coal; CoS also oil. DV: hand firing | Wood and coal (one Coal for engines and industries); oil later; tenders hold their real as-built fuel and water; fuel free to take; stations stocked by delivering Cordwood and Coal, paid at market price | Fuel supply is its own delivery chain | CoS's wood-firing research shows firing detail sells to this audience |
| Operations and automation | RR: AI engineers, waypoints, CTC, waybills, interchange, dispatcher. DV: job booklets and shunting | **No automation** (Pillar 1); trains can run unattended on set levers; no signals as automation | Deliberate opposite of RR; the network is as busy as players keep it | RR's switch-list clarity for showing what each car carries and where it goes |
| Economy and chains | RO: timber, ore, coal, cattle, gold; industries placed freely. CoS: commodities flow between industries; cargo damage and payout modifiers; interchanges. RR: customers and interchange. DV: 80+ procedural cargo types | Prices from inputs (2026-12-07), paid by the tonne; recipes with co-products; input and output stores; industries and settlements grow from delivered goods; Freight House for anything; no pay by distance; weather and spoilage penalties; damage cuts pay | Comparable depth; ours ends at a Freight House rather than an interchange | RO's free industry placement (our "build new industries" is already a later bonus) |
| Loading | None of the four describes loading as a system | Platform crane tiers H1–H5 (global, by industry points), one-click; chutes, tipples and racks with hold-to-load from the cab; receiving cranes; steam cranes and pumps; mixed loads by weight and volume | Unique | Keep it visible and satisfying; it has no rival benchmark |
| Progression | RO: money and XP. CoS: equipment across 1869–1969, models change by year. RR: money reopens a real route. DV: licenses | 30 levels; engines unlock by real year; unlocks carry between games via the profile; global crane tiers; industries grow Small to Large and settlements Village to City | Ours is a guided path through history | RR-style milestones as short goals per level; DV-style licenses would duplicate levels |
| Wear and maintenance | RR: oiling, hotboxes, repair tracks, all switchable; AI checks hotboxes. DV: damage, boiler explosions, repair costs | 100 Durability Units per part, failure risk rising as DU fall, Repair all, repair costs off by default, hot boxes on in Normal (a setting; decided 2026-12-06) | As deep as DV; more switchable than either | RR's pattern: each chore is one simple action, has a light consequence, and can be turned off |
| Derailments and recovery | RO: physics derailments. DV: derailments and collisions with full consequences | Force-based wheel climb, tipping, override; rerailer tool or paid wrecking crew; wrecking cranes after 1.0 | Comparable until the wrecking cranes arrive after 1.0 | – |
| Multiplayer | RO: 16 players, unreliable sync. CoS: co-op (still in progress, Aug 2025). RR: crews, jobs, a dispatcher role. DV: none | Required for 1.0; dedicated servers from day 1, hosted by players; 16 players; cross-play; permission sets; ownership plates; companies with payout shares; a second player can fire | Richer social structure than any rival | RR's crew roles; RO's lesson that switch state, car positions and refuelling must sync from day one |
| World and framing | RO: 4 open maps. CoS: several North American maps incl. San Juan. RR: one real route, ~50 miles. DV: 256 km². Rolling Line: a model railway in a room | 16 km² tabletop diorama; god mode; seasons, day and night, an in-game calendar; weather planned | Only Rolling Line shares the model-railroad frame, and it has no economy | Rolling Line's 96% rating suggests the frame appeals |
| Customization | CoS: highly customizable engines and cars. RR: tender and coach lettering, paint, whistles. DV: gadgets, restoring derelicts | Company name, colors and logo; ownership plates; player-set road numbers; presets, parts swaps and weathering wanted (user's aim; Presentation and customization, not started) | Less per-engine choice | Paint, lettering and whistle choice per engine, using company branding |
| Passengers | RO: passenger cars. RR: local passenger trains | Passengers with destinations, no time limit; $20 base fare with one multiplier per car; settlements grow from delivered passengers among their other slots | Comparable | – |
| Learning aids | RO: tutorial and in-game wiki (added late). RR: interactive tutorial (2025). DV: manual and tutorials | Tutorial and in-game encyclopedia intended (user's aim); tutorial due by the demo (Scope and Roadmap) | Behind | An in-game encyclopedia fed by our sourced engine and car data |
| Modding and sharing | RR: experimental. Rolling Line: thousands of Workshop layouts | Mod-friendly from day one: engines, stock and goods load from data through the mod path (user's aim); Workshop after launch; editable saves | On par in intent | Workshop sharing of layouts and saves |
| Platforms and input | RO: PC, PS5, Xbox. RR: PC, Mac, Linux, Steam Deck. DV: PC and VR | Windows, Mac, Linux and Steam Deck, cross-play from the start; controller required; VR after 1.0; consoles further off | Controller-first already | Target Steam Deck verification early |

## Where our plan is already unique

| Feature | Where it lives | Why it stands out |
| --- | --- | --- |
| One game from cozy to punishing, most values on sliders | Design Pillars (Pillar 3) | Rivals offer toggles; none designs every system with both ends defined |
| Tabletop diorama with god mode | One-Pager; Design Pillars (Pillar 2) | A visual identity no rival shares with an economy attached |
| Builder and engineer with no automation | One-Pager; Design Pillars (Pillar 1) | Sharpest split from Railroader and the tycoons |
| Crane, chute and rack loading tiers that the whole map earns | Mechanics E2b; Progression and Economy | No rival treats loading as play |
| Wrecking cranes (after 1.0, decided 2026-12-09), plus a rerailer tool and a paid crew | Mechanics A1f, C3 | Recovery as gameplay, from casual to hands-on |
| Companies with payout shares and ownership plates | Multiplayer and Social Design | Co-op with a light business layer |
| Unlocks that carry between games | Multiplayer and Social Design; Progression and Economy | Joining a friend's server never means starting over |
| Geared engine families with their own speed rules and benchmarks | Engine Data; Hauling Benchmarks; Mechanics | Century of Steam has shown one Shay; nobody builds around all three families |

## Gaps against the rivals

Fifteen things rivals have that our plan doesn't (a sixteenth, a lived-in world, added 2026-12-05), in the order we're walking through them. Century of Steam added six (see [[01-Concept/Century of Steam Profile|Century of Steam Profile]]). The status column records what is decided.

| # | Rival feature | Seen in | Pillar fit | First take | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Tutorial and in-game encyclopedia | RO, RR, DV | Fits Pillar 3 (cozy players need it) | Add; the tutorial is only on the ideas list | Already intended (user, 2026-12-04): a tutorial, and an encyclopedia built from the vault's gameplay notes that shows how things work under the hood |
| 2 | Paint, lettering, weathering and whistle choice per engine | RR, CoS | Fits Pillar 2 | Add, built on company branding | User's aim (2026-12-04): levels 1–3 (presets, parts swaps shallower than CoS, weathering); livery editor a stretch goal; generated whistle sound wanted but CoS's patent-pending method must be checked. Details in the brainstorm handoff doc |
| 3 | Throw switches from inside the cab | CoS | Fits Pillar 1 | Add; we already load from the cab | User's aims (2026-12-04): three ways to throw a switch: from the cab, on foot at the switch, and by clicking it on the map when the map is up. A heads-up of what's coming, at most the upcoming switch within some distance and possibly significant grades ahead; needs deeper discussion |
| 4 | HUD mode and colorblind options | CoS | Fits Pillar 3 | Fill in the blank Accessibility note | User's aim (2026-12-04): discuss the HUD and the rest of the UI in depth in a dedicated UI chat; notes passed on in the brainstorm handoff doc |
| 5 | Crew roles in co-op (engineer, fireman, brakeman, switch tender) | RR, CoS | Fits Pillar 1 | Name the roles we already allow | Not wanted (user, 2026-12-04): a player's role is whatever they're doing at the time, which is running the train |
| 6 | Steam Deck support | RR | Fits (controller already required) | Add as a platform target | Already planned (Roadmap – Planning Record) |
| 7 | Workshop sharing of layouts and saves | Rolling Line | Fits Pillar 2 | After 1.0, with modding | User's aims (2026-12-04): mods built in from the start (assets and systems); mods and multiplayer are the core of longevity; Workshop after launch; maps could be shareable (map editor only an idea); liveries to revisit. Technical inputs in [[06-Production/Working Record/Handoffs/Handoff - Market research for Technical design\|Handoff - Market research for Technical design]] |
| 8 | Coupler variety (link-and-pin, split knuckle) | CoS | Clashes with our knuckle-only decision | Maybe as a punishing-end option | User's aim (2026-12-04): keep knuckle couplers everywhere for simplicity, matching the middle-ground positioning |
| 9 | Poling and railroad torpedoes | CoS | Fits Pillar 1 | Small, flavorful extras | Not wanted (user, 2026-12-05): skip both poling and torpedoes |
| 10 | Block signals that show occupancy only | CoS, RR | Fits if they never drive the train | Consider for co-op safety | User's aim (2026-12-05): no separate signals; an indicator on or near each switch showing whether the track beyond it is occupied (any wheel on it, up to the next switch); clears itself when the track empties |
| 11 | Cuts and tunnels | CoS | Cuts clash with "no terraforming"; tunnels are on the ideas list | Consider tunnels only | User's aims (2026-12-05): no placeable terrain (only with a full map editor, itself only an idea); terrain deformation with tunnels wanted as a stretch goal or post-launch feature; launch with basic track placement like Railroads Online, designed so deformation can be added later. Conflicts with the current "no terraforming" rule (One-Pager, Mechanics, Design Pillars), which the design notes would have to change on purpose |
| 12 | Interchange as a source of cars and demand | RR, CoS | Neutral | Optional; the Freight House covers "sell anything" | Undecided (user, 2026-12-05). Ideas: the Freight House could live at an interchange, which might also receive shipments players buy. To be considered in a separate economy chat together with goods trickling into industries as if from other railroads or shipping (brainstorm idea 1) |
| 13 | Diesels and a longer era | CoS | Clashes with our 1871–late 1920s period | Keep out; diesel-steam stays a later idea | User's aim (2026-12-05): diesels much later, likely as an expansion pack bringing engines and their industries; the focus for now is wood and coal. The physics and formulas are meant to make adding diesel a matter of plugging in what's missing plus assets |
| 14 | VR | DV, Rolling Line | Neutral, costly for a solo developer | After 1.0 | Confirmed by the user (2026-12-05): VR after 1.0 (matches the Roadmap) |
| 15 | AI engineers, waypoints, dispatcher, CTC | RR | Clashes with Pillar 1 | Keep out | Not wanted (user, 2026-12-05): AI dispatching stays out (Pillar 1) |
| 16 | A lived-in world: ambient life, figures, reactive people (added 2026-12-05) | Iron Trails (road traffic); requested in DV and RR | Fits Pillar 2 (tabletop diorama) | Levels: 1 life without people, 2 model-railroad figures, 3 figures that react, 4 NPCs you talk to | User's aim (2026-12-05): up to level 3; no level 4, since interactive NPCs need dialogue and voices. Timing not set (the design currently puts flavor NPCs much later, likely DLC) |

## What to pull, ranked (suggestions)

| Rank | Suggestion | Pulled from | Note it would touch |
| --- | --- | --- | --- |
| 1 | Multiplayer sync as a release gate: switch state, car positions and refuelling agree for every player | Railroads Online's failures | 05-Technical/Networking |
| 2 | Each chore is one action, a light consequence, and a setting (cylinder cocks, hot boxes, sanding) | Railroader's oiling and hotboxes | Mechanics C1; difficulty dial |
| 3 | In-game encyclopedia: engine cards with builder, year, source and hauling benchmarks | Railroads Online's wiki | UI-UX Design |
| 4 | Tutorial moved from the ideas list into the 1.0 plan | Railroader's 2025 rework | Road to Playtest; UI-UX Design |
| 5 | Paint, lettering and whistle choice, built on company branding | Railroader, Century of Steam | Multiplayer and Social Design; Art Bible; Audio Design |
| 6 | ~~Crew roles named in co-op~~ (not wanted, user 2026-12-04) | Railroader | – |
| 7 | Short goals per level | Railroader's milestones | Progression and Economy |
| 8 | Steam Deck target | Railroader | Technical Design Document |
| 9 | Pressure-driven whistle | Century of Steam | Audio Design |
| 10 | Workshop sharing of layouts and saves, after 1.0 | Rolling Line | Post-Launch Plan |

Ranked lower or left out: tunnels (decide against the no-terraforming rule first), an interchange (the Freight House covers it), VR (cost), AI engineers or dispatching (Pillar 1).

Related: [[01-Concept/Competitive Analysis|Competitive Analysis]], [[07-Business/Market Analysis|Market Analysis]]
