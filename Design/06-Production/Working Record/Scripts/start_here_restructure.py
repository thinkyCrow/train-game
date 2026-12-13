# Restructure of Working Record/Start Here.md, 2026-12-09.
# Splits the old Start Here (archived as Archive/Start Here - written 2026-12-09.md) into
# Topics/, Open Items/, Folder Guide, Working Rules, Ideas - Not Scheduled, a lean Start Here and Audit.md.
# Run from the vault root:  python3 "06-Production/Working Record/Scripts/start_here_restructure.py"
import os, re, glob

WR = "06-Production/Working Record"
ARCH = WR + "/Archive/Start Here - written 2026-12-09.md"
TODAY = "2026-12-09"
old = open(ARCH, encoding="utf-8").read().split("\n")
pending = open(WR + "/Pending Decisions Log.md", encoding="utf-8").read()

def wl(path, label=None, table=False, check=True):
    assert (not check) or os.path.exists(path.split("#")[0] + ".md"), path
    label = label or path.split("/")[-1]
    return "[[%s%s%s]]" % (path, "\\|" if table else "|", label)

PH = {
 "conf": "Conflicts and values that need a decision",
 "op": "Operation and physics (opened 2026-12-03)",
 "load": "Loading and capacities (Loading equipment chat, 2026-12-05)",
 "eng": "Engines and tenders (handed over from Operation and physics, 2026-12-03)",
 "pass": "Passengers and mail cars (Freight cars chat, 2026-12-05)",
 "names": "Car names and SV dates (Freight cars chat, 2026-12-05)",
 "fr": "Handed on by the Freight cars chat (2026-12-06)",
 "mp": "Multiplayer (Multiplayer chat, opened 2026-12-06)",
 "wear": "Wear and damage (Wear and damage chat, opened 2026-12-06)",
 "pp": "Production and prices: agreed directions (seventh chat, 2026-12-06; not final)",
 "eco": "Economy and growth (Economy and growth chat, opened 2026-12-06)",
 "wearh": "Handed on by the Wear and damage chat (2026-12-06)",
 "cmg": "Cargo Mini Game (Cargo Mini Game chat, opened 2026-12-06)",
 "user": "Directions from the user (not yet decisions)",
 "older": "Older open items carried over",
 "sugg": "Suggestions and ideas (not decided)",
 "def": "Deferred to their own chats",
}
for h in PH.values():
    assert "\n## " + h + "\n" in pending, h
def P(k):
    return "[[%s/Pending Decisions Log#%s|Pending log: %s]]" % (WR, PH[k], PH[k].split(" (")[0].split(":")[0])

HF = {
 "naming": "Handoff - Naming and Sumpter Valley dates",
 "tech": "Handoff - Technical design (prototype 1)",
 "unload": "Handoff - Unloading cranes",
 "wear": "Handoff - Wear and Damage",
 "pp": "Production and Prices Handoff - Updates for Other Chats",
 "techmr": "Technical Handoff - From Market Research",
 "mrb": "Market Research - Brainstorm Handoff",
 "bh": "Brainstorm Handoff - Updates for Existing Chats",
}
def H(k, note=""):
    return wl(WR + "/Handoffs/" + HF[k], HF[k]) + ((" (" + note + ")") if note else "")
def D(path, note=""):
    return wl(path) + ((" (" + note + ")") if note else "")
BR = wl(WR + "/Brainstorm Record - Ideas Only", "Brainstorm Record - Ideas Only")
ROADREC = "claude.ai project doc *Roadmap – Planning Record*"

# name, status, claimed, kind, tags, scope, needed_by, read, handoffs, pend, open_now, log
T = []
def topic(*a):
    T.append(dict(zip("name status claimed kind tags scope needed read handoffs pend open log".split(), a)))

topic("Map and world design", "Open", "", "Game design", ["gdd/world", "gdd/levels"],
 "The maps: size, towns and cities, where industries sit, grades and route lengths, scenic areas, transfer stations, and the prebuilt map for the demo and Early Access. Setting and places, not story. Layouts of the industries themselves are in Industries.",
 "Before the vertical slice. **Next pick** (the user's preference, 2026-12-06: the map has come up in many chats).",
 [D("01-Concept/One-Pager", "16 km² minimum diorama, several towns and cities"), D("06-Production/Road to Playtest", "curated maps plus a generator"), D("03-Content/Hauling Benchmarks", "the 1 / 2 / 4 / 6% grades"), D("03-Content/World Bible", "blank template"), D("03-Content/Level and Content Design", "blank template"), BR + " (ideas 12–15)"],
 [H("pp", "section \"Map and world design\": fibre regions, lines by size, supplier ratios"), H("bh", "reserved plots, room at both ends of stations")],
 ["fr", "eco", "user"],
 ["Map size, spacing between industries and route lengths.",
  "The prebuilt map for the demo and Early Access: layout, where industries sit, grades against the 1 / 2 / 4 / 6% benchmarks, reference descents by map size, a prototype test loop.",
  "Trip times: Progression's 40-hour level curve rests on guessed trip times.",
  "Map rules: stamp mills by flowing water (Pending log, directions from the user).",
  "From Economy and growth: two transfer stations on opposite edges; at least three scenic areas on every map; reserved upgrade spots at industries and settlements.",
  "From Freight cars: scenic areas picked at map generation; hazards the cupola view flags (suggestion)."],
 [])

topic("Difficulty dial and settings", "Open", "", "Game design", ["gdd/balance"],
 "Design Pillar 3 (the same game from cozy to punishing): gathering the sliders and toggles decided across chats into presets, fail states by difficulty, and assist overlays.",
 "Before the demo. The One-Pager MVP needs one preset plus the settings that make up the dial.",
 [D("01-Concept/Design Pillars"), D("02-Design/Core Loop", "fail states by difficulty"), D("02-Design/Mechanics", "the sliders decided so far"), D("02-Design/Balance Notes"), BR + " (ideas 12–15)"],
 [H("bh", "monument toggle, cutoff slider, replacement-cost slider")],
 ["wearh"],
 ["Gather the sliders decided across chats (overspeed wear, draft gear, coupler strength, max lift, curve limits, wear rate and more) into presets.",
  "Fail states by difficulty; assist overlays; derailments on or off (spring switches).",
  "Sliders and settings handed on by Wear and damage (Pending log)."],
 [])

topic("Industries", "Open", "", "Game design", ["gdd/world", "gdd/mechanics"],
 "Industry layouts: buildings and platforms per good, a track for each platform, platform widths, tipple and chute spacing, receiving platforms, unloading zones. Recipes and stores are with Production and prices; where industries sit on the map is with Map and world design.",
 "Before the vertical slice, with Map and world design.",
 [D("02-Design/Mechanics", "E2, E2b, E2c: loading and unloading"), D("03-Content/Goods and Production", "recipes, stores 300 t / 350 m³ at Small"), D("02-Design/Progression and Economy", "industry growth and reserved spots"), "claude.ai project doc *Loading and Unloading – How It Plays*, \"Still open\"", BR + " (ideas 12–15)"],
 [H("pp", "lines by size, machine slots"), H("bh", "reserved plots sized for the largest stage")],
 ["fr", "eco"],
 ["Buildings and platforms per good (1–2 platforms per building, one good each) and a track for each platform.",
  "Platform widths (how many cars unload at once); tipple and chute spacing.",
  "Receiving platforms for similar goods; unloading zones.",
  "Grain platforms: which grain industries get a chute, a sack crane, or both (from Freight cars)."],
 [])

topic("Audio", "Open", "", "Game design and technical", ["gdd/audio"],
 "Engine and world sound: generated sound driven by the physics, the whistle, the mix, and the CPU budget for 16 players.",
 "Basic sound before the demo.",
 [D("04-Presentation/Audio Design"), BR + " (idea 9)"],
 [H("mrb", "request 9: how rivals do engine audio; whistles and generated sound"), H("techmr", "section 4: audio inputs")],
 ["wearh"],
 ["Generated sound instead of clips (suggested: a hybrid of short grains shaped by the physics).",
  "Whistle source kept swappable (Century of Steam patent application).",
  "The five common rival failures to beat; CPU budget for 16 players.",
  "Warning sounds for worn parts and boiler explosions (from Wear and damage)."],
 [])

topic("Passengers and mail", "Open", "", "Game design", ["gdd/economy", "gdd/mechanics"],
 "Passenger and mail pacing: how passengers and mail are produced, how often, and what they pay over a session. The passenger cars themselves, seats and fare tiers were set in Freight cars and loads; town growth slots in Economy and growth.",
 "Before Early Access (basic passengers and settlement growth to Town are in Early Access, decided 2026-12-06).",
 [D("03-Content/Cargo Values", "fares and mail"), D("03-Content/Car Prototypes", "passenger lineup"), D("02-Design/Progression and Economy", "settlement growth, passenger slots"), D("06-Production/Scope and Roadmap"), BR + " (ideas 12–15)"],
 [H("pp", "section \"Passengers and mail\"")],
 ["pass", "fr", "pp", "user", "def"],
 ["Passenger and mail pacing (the one item Production and prices left open).",
  "The three small passenger-line cars (deferred).",
  "Parlor and open observation car prices (Pending log).",
  "Passengers and Mail count toward industry points, but the second crane tier arrives at 30 points, which one coach load would pass.",
  "Idea, not decided: passengers produced by deliveries (Pending log, Production and prices)."],
 [])

topic("Buildings", "Open", "", "Game design", ["gdd/world", "gdd/economy"],
 "Player-placed and map buildings: depots, the office, stations, water towers and fuel stations as buildings, and their prices.",
 "Before Early Access (placeholder prices before then).",
 [D("03-Content/Purchase Prices"), D("02-Design/Mechanics"), D("02-Design/Progression and Economy", "depot steps in settlement growth"), BR + " (ideas 12–15)"],
 [H("bh", "the office, depot stages, the hub")],
 ["eco", "older", "def"],
 ["Building prices against the $2,000 starter cash; the depot price; whether the train depot building stays.",
  "A possible lever tower or yard lever frame (market gap #3).",
  "From Economy and growth: an office with copies of the map and records at the main train yard, settlement stations and transfer stations; the notice board."],
 [])

topic("Art direction and asset pipeline", "Open", "", "Art and production", ["gdd/art", "gdd/pipeline"],
 "Visual style, level of detail and performance budgets, modular parts for swaps, wear-driven materials, and how engines and cars get made (buy, commission or build).",
 "Before asset production starts, after the loop is proven. Assets are the main remaining cost (about 25% of the roster for Early Access).",
 [D("04-Presentation/Art Bible", "blank template"), D("05-Technical/Performance Budget", "blank"), D("05-Technical/Technical Design Document", "\"Damage visuals\""), D("06-Production/Decision Log", "reference rule, 2026-12-06")],
 [],
 ["wearh"],
 ["Visual style; level of detail and budgets (VRAM, smoke, foliage).",
  "Modular parts for swaps; wear-driven materials.",
  "How engines and cars are made; placeholders for the roster not yet in Early Access.",
  "Rail burns and shined patches as visual marks (from Wear and damage)."],
 [])

topic("Business and launch", "Open", "", "Business", ["gdd/business", "gdd/marketing"],
 "Store page, wishlists, demo timing, price band, DLC policy, Early Access messaging and community.",
 "Store page by mid-2027.",
 [D("07-Business/Market Analysis"), D("07-Business/Marketing and Store Page", "blank"), D("07-Business/Monetization Plan", "blank"), D("07-Business/Budget and Schedule", "blank"), D("07-Business/Post-Launch Plan", "blank"), D("07-Business/Legal and Licensing", "blank; the business side: entity, engine and asset licences"), D("06-Production/Scope and Roadmap")],
 [H("techmr", "DLC in multiplayer")],
 ["fr"],
 ["Steam store page, wishlists, a demo timed to a Steam Next Fest.",
  "Price band; DLC policy; Early Access messaging (roster placeholders, track building plans); community.",
  "Later items: console release, scenario / career mode, VR after 1.0.",
  "Age rating and casualties: confirm the rating (from Freight cars and Legal)."],
 [])

topic("Presentation and customisation", "Open", "", "Game design", ["gdd/art", "gdd/ui"],
 "How engines, cars and the world look to the player and what players can change: presets, parts swaps, weathering, text slots, and the lived-in world.",
 "After the demo; parts of it for Early Access.",
 [D("02-Design/Mechanics", "D3 numbering"), BR + " (ideas 12–15)"],
 [H("mrb", "gap #2 customisation levels, gap #16 lived-in world, period finishes"), H("bh", "idea 12: wood bases, stain, text slots")],
 [],
 ["Market gap #2: presets, parts swaps, weathering from Durability Units; a livery editor is a stretch goal; moderation notes.",
  "Market gap #16: a lived-in world, levels 1–3, no dialogue.",
  "Whistle choice overlaps Audio."],
 [])

topic("Track building and terrain", "Open", "", "Game design and technical", ["gdd/mechanics", "gdd/technical"],
 "How players lay track: track shape and storage, laying tools, switches, the terrain approach, and deformation and tunnels later.",
 "**Last system** (decided). Only the track data model is needed earlier, from Technical design, plus an earlier tech spike.",
 [D("02-Design/Core Loop", "track is free"), D("01-Concept/One-Pager"), D("06-Production/Road to Playtest"), D("01-Concept/Payment and Track Laying Research"), BR + " (ideas 7 and 8)"],
 [H("mrb", "requests 7 and 8, gap #11"), H("techmr", "section 2b: terrain deformation later")],
 ["wearh"],
 ["Track shape and storage (suggested: surveyed straights, arcs and spirals with standard turnouts).",
  "Laying tools: live radius, grade and length; lock radius, hold grade, parallel offset. Switches.",
  "Terrain approach; deformation and tunnels as a stretch goal or post-launch, with launch designed for it. This narrows the \"no terraforming\" rule on purpose.",
  "The One-Pager MVP and Road to Playtest still put track laying in the early stages; the Roadmap chat is reconciling them with the prelaid-track decision.",
  "A monument hides under track laid across it (from Wear and damage)."],
 [])

topic("Freight cars and loads", "Claimed", "2026-12-03", "Game design", ["gdd/data", "gdd/mechanics"],
 "Freight cars, passenger cars and cabooses: which exist, their figures and display names, what each may carry and how much. Cranes, chutes and racks are with Loading equipment; tanks with Tank cars and liquids; passenger pacing with Passengers and mail.",
 "In progress.",
 [D("03-Content/Rolling Stock"), D("03-Content/Car Prototypes"), D("03-Content/Purchase Prices"), D("03-Content/Unlocks by Level"), D("02-Design/Mechanics", "E2b, E3")],
 [H("pp", "section \"Freight cars and loads\"; status Open"), H("bh", "caboose map, office copy, car stencils; status Open"), H("unload", "\"Stakes and log cars\" suggestions"), H("naming", "sections 4–5, done")],
 ["fr", "load", "names", "pass", "user"],
 ["Hog decks: write the double decks into Rolling Stock and close the row (Pending log, \"Handed on by the Freight cars chat\"; Production and Prices handoff status).",
  "Loads for the new goods from Production and prices still to confirm.",
  "Barrel loads and car types for Tallow and Lubricating Oil (Pending log, directions from the user).",
  "Brainstorm handoff items: the caboose's posted map and car stencils.",
  "Stand as settled unless a source turns up: SV reefer and gondola years, Box 5 volume, Flat 15 year."],
 ["2026-12-06: branch list clear (reopened 2026-12-07 by the Production and prices handoff)."])

topic("Loading equipment", "Claimed", "2026-12-03", "Game design", ["gdd/mechanics"],
 "Platform cranes, steam cranes, chutes, tipples, racks, pumps, crane tiers and fill-time figures, and unloading. How loading plays is with Cargo Mini Game; which goods ride in which cars with Freight cars and loads.",
 "In progress.",
 [D("02-Design/Mechanics", "E2, E2b, E2c"), D("02-Design/Progression and Economy", "crane tiers, loading yardstick"), "claude.ai project doc *Loading and Unloading – How It Plays*"],
 [H("unload"), H("pp", "section \"Mechanics, Loading equipment and Engines and tenders\": hog loading")],
 ["load", "conf", "def"],
 ["Train crane table in Mechanics: marked paused, still in old car sizes and old levels (train cranes are not slated for 1.0).",
  "Level 1–2 buyable engines above the starters take about 8.3–8.5 min on H1: accept, or lower the 30-point H2 threshold? (Pending log, conflicts.)",
  "Unloading cranes handoff: check its \"Open for the Loading equipment chat\" list."],
 ["2026-12-07: own list clear; rolling-load decisions recorded."])

topic("Production and prices", "Claimed", "2026-12-03", "Game design", ["gdd/economy", "gdd/data"],
 "Recipes, families, bands, enhancers, fuel and heat, stores, and goods prices. What grows and what it takes is with Economy and growth; XP with Progression.",
 "In progress. Recorded 2026-12-07.",
 [D("03-Content/Goods and Production", "\"Production and prices rework\""), D("03-Content/Cargo Values", "\"Prices from inputs\""), wl(WR + "/Recipe Rework Draft") + " (working detail, sections 1–25)", "`Working Record/Scripts/prices/` (the price and recipe model)"],
 [H("pp", "written by this topic for the others"), H("bh", "status Done 2026-12-07")],
 ["pp", "fr", "conf"],
 ["Passenger and mail pacing (with Passengers and mail).",
  "Hogs price and Hog Farm band, with a balance recheck of the related trees (handed on by Freight cars, 2026-12-07).",
  "Other rows addressed to Production and prices in the Pending log, \"Handed on by the Freight cars chat\"."],
 ["2026-12-07: recorded (prices from inputs, recipes, one Coal, stores). Still open: passenger and mail pacing."])

topic("Progression", "Claimed", "2026-12-03", "Game design", ["gdd/economy"],
 "The XP curve, levels, unlocks and the industry-point thresholds for crane tiers. Economy and growth owns what grows and what it takes; Progression owns the XP and unlock side.",
 "In progress. Nothing decided yet in its chat.",
 [D("02-Design/Progression and Economy"), D("03-Content/Unlocks by Level")],
 [H("bh", "section \"Progression\"; status Open"), H("pp", "section \"Progression\"; for awareness")],
 ["conf", "load", "eco"],
 ["Whether fuel deliveries (Coal at coaling stations, Cordwood to the Woodshed, steam depots) give XP and industry points.",
  "Playtest the XP curve and the tier thresholds (H5 at about 6,500 points added 2026-12-05).",
  "Play after level 30.",
  "XP for goods sold by the ton (routed from Loading equipment, 2026-12-05).",
  "One rule for which deliveries earn XP, growth deliveries included (Brainstorm handoff).",
  "Trip times for the level curve (flag from Economy and growth; with Map and world design)."],
 [])

topic("Market research", "Claimed", "2026-12-04", "Research", ["gdd/market"],
 "Research only; no design notes changed. Competitors, positioning, praise and complaints, gaps and risks.",
 "Ongoing.",
 [D("01-Concept/Competitive Analysis"), D("01-Concept/Feature Comparison"), D("01-Concept/Century of Steam Profile"), D("07-Business/Market Analysis")],
 [H("mrb", "the mailbox shared with the brainstorm chat"), H("techmr", "written by this topic"), H("bh", "optional section; status Done")],
 ["cmg"],
 ["Compare our engines with the Railroads Online and Century of Steam rosters (overlaps so far: Bell's Gap 0-6-0; C-19, K-37, East Broad Top, White Pass).",
  "Century of Steam demo at Amherst, Jan 30–31, 2027.",
  "Hands-on check of rivals' loading.",
  "Platforms and price band.",
  "Feature Comparison loading row: correction flagged by Cargo Mini Game (Pending log)."],
 [])

topic("Wear and damage", "Claimed", "2026-12-06", "Game design", ["gdd/mechanics", "gdd/balance"],
 "Wear rates, the failure curve, which parts take which wear, repair prices, and the documented disasters. Operation and physics supplies the formulas; the damage visuals code is with Technical design; the wear sliders go to Difficulty dial and settings.",
 "Once the core loop works; before the demo if wear is in it.",
 [D("02-Design/Mechanics", "C1, C3, D1, A1b, A1f"), D("03-Content/Engine Data", "\"Boiler water\""), D("05-Technical/Technical Design Document", "\"Damage visuals\""), BR + " (ideas 12–15)"],
 [H("wear", "start here"), H("mrb", "wrecks that stay; boiler explosions")],
 ["wear", "wearh", "fr"],
 ["Repair prices: free until the economy is settled, then set after goods prices and delivery pay (with Economy and growth).",
  "Explosives car blast tuning (handed on by Freight cars, 2026-12-07).",
  "Rows still marked OPEN or PARTLY in the Pending log, \"Wear and damage\"."],
 [])

topic("Technical design", "Claimed", "2026-12-06", "Technical", ["gdd/technical"],
 "Architecture: server-authoritative simulation and sync, single player as a local server, cross-play and version matching, content from data files through the mod path, save and mod versioning, the dedicated server package, the build pipeline, and the track data model for prelaid track.",
 "First (blocks prototype 1).",
 [D("06-Production/Prototype 1 Scope"), D("05-Technical/Networking"), D("05-Technical/Technical Design Document", "blank apart from \"Damage visuals\""), D("05-Technical/Data and Save Systems", "blank"), D("05-Technical/Tools and Pipeline", "blank"), D("05-Technical/Performance Budget", "blank"), D("06-Production/Road to Playtest", "section 2: foundation tasks"), ROADREC],
 [H("tech", "start here: decisions T1–T12"), H("techmr")],
 ["wearh", "eco", "load"],
 ["Decisions T1–T12 in the prototype 1 handoff. Nothing decided yet in its chat.",
  "Sync of switch state, car positions and refills as release gates.",
  "Hooks for later terrain deformation, other power types and VR.",
  "Handed on: persisting and syncing rail marks (Wear and damage); players' trains shown live on maps (Economy and growth); the load placement algorithm (Loading equipment)."],
 [])

topic("Multiplayer", "Claimed", "2026-12-06", "Game design", ["gdd/multiplayer"],
 "The rules players meet: sessions and joining, join and leave, ownership and co-op in play, caboose bunks as fast travel. The replication and authority code is with Technical design.",
 "First, with Technical design.",
 [D("02-Design/Multiplayer and Social Design"), D("05-Technical/Networking"), D("01-Concept/One-Pager", "player presence")],
 [H("techmr", "section 3: multiplayer lessons from rivals")],
 ["mp", "wearh", "fr"],
 ["Open rows in the Pending log, \"Multiplayer\": empty dedicated servers; returning players; ghost train details; crew pay and XP by proximity; bunks outside companies; switch races; host permission list; chat and moderation; industry points and player count; calendar tied to the host; local profile trust.",
  "Sessions and matchmaking (blank).",
  "Networking note not edited since the fold-in beyond its topology line."],
 [])

topic("Economy and growth", "Claimed", "2026-12-06", "Game design", ["gdd/economy"],
 "What grows, what it takes and what it changes: industry growth in three sizes, settlement growth from village to city, machinery deliveries, pay by price, and off-map supply. Progression keeps XP and unlocks; Passengers and mail keeps the passenger side of towns; Production and prices keeps recipes.",
 "Direction needed before prototype 2.",
 [D("02-Design/Progression and Economy"), D("03-Content/Goods and Production"), D("02-Design/Core Loop", "track is free"), BR + " (ideas 1, 3, 6, 14, 15 and the price side of 5)"],
 [H("pp", "section \"Economy and growth\"; status Open"), H("bh"), H("mrb", "growth in rival games; request 3")],
 ["eco", "wearh", "fr"],
 ["Slot counts per industry (they waited on the recipe rework, now recorded).",
  "Machinery: specialized machines; how many machines each slot needs.",
  "Repair prices per part and wrecking-crew fees (from Wear and damage; after goods prices).",
  "Mail slot to add to the settlement slot table (Production and Prices handoff)."],
 [])

topic("Accessibility, UI and controls", "Claimed", "2026-12-06", "Game design (UX)", ["gdd/ui", "gdd/controls", "gdd/accessibility"],
 "What the player sees and touches: cab controls and their keyboard, controller and Steam Deck layouts, switch throwing, HUD presets, colourblind options, rebinding, the in-world catalogue and encyclopedia, the tutorial, and screens. The input system, UI framework and rebinding code are with Technical design; difficulty presets with Difficulty dial and settings.",
 "Starts during prototype 2; done before the demo.",
 [D("02-Design/Controls and Input"), D("02-Design/Accessibility", "blank template"), D("04-Presentation/UI-UX Design", "blank template"), D("02-Design/Mechanics", "E2c; focus model"), D("06-Production/Prototype 1 Scope", "cab controls needed for the first build"), "claude.ai project doc *Loading and Unloading – How It Plays*"],
 [H("mrb", "gaps #1, #3, #4, #10")],
 ["user", "fr", "wearh", "eco"],
 ["Nothing decided yet in its chat. Everything in the scope above is open.",
  "Display units: gallons and pounds as the default display, to confirm.",
  "Focus model inputs and panel layouts.",
  "Screens handed on by other chats: memorial death tally, caboose desk, waybill and cupola, growth screens and the Wanted board, wear warnings and the early / middle / late label."],
 [])

topic("Legal", "Claimed", "2026-12-05", "Legal (not a design topic)", ["gdd/legal"],
 "Copyright and trademark questions: which real names may appear, and what goes to a lawyer. Listed so no chat claims it again. The chat is titled \"Game copyright and trademark issues\".",
 "Ongoing. Check that chat for its current list.",
 [D("03-Content/Car Prototypes", "\"Display names\""), D("03-Content/Locomotive Roster", "\"Store names\""), D("07-Business/Legal and Licensing", "blank"), D("06-Production/Decision Log", "photo reference rule, 2026-12-06")],
 [H("naming", "written by this topic"), H("bh", "optional section; status Open")],
 ["user", "names"],
 ["Whether group 2–4 railroad names (e.g. D&RG) may appear in display names.",
  "Questions to take to a lawyer.",
  "A record of the legal research (offered; may since be done)."],
 [])

topic("Roadmap", "Claimed", "2026-12-04", "Production", ["gdd/scope"],
 "The release plan, stages, prototype order and the production notes: Scope and Roadmap with the MVP and cut lists, Road to Playtest, Risk Register, Prototype Log, Playtest Plan, QA Test Plan and Release Checklist. These notes belong to this topic, not a new one.",
 "Ongoing.",
 [D("06-Production/Scope and Roadmap"), D("06-Production/Road to Playtest"), D("06-Production/Prototype 1 Scope"), D("06-Production/Risk Register"), D("06-Production/Prototype Log"), ROADREC],
 [H("bh", "section \"Roadmap\"; partly done")],
 ["conf"],
 ["Reconcile the One-Pager, Core Loop and Road to Playtest with the prelaid-track decision and the stage names.",
  "Scope order: the MVP (one engine type) is smaller than the first playtest (four starters); needs one ordering (Pending log, conflicts).",
  "Weigh brainstorm ideas 12–15 for Early Access scope.",
  "The suggested order of topics is carried over below; it is a suggestion, not decided, except that track building is last."],
 [])

topic("Game design brainstorm", "Claimed", "2026-12-04", "Game design (ideas only)", ["gdd/design"],
 "The record of the user's ideas: where each would go, what it touches and what it clashes with. Nothing in it is decided; ideas move out only when the user decides them in the owning topic.",
 "Ongoing.",
 [BR + " (kept in step with the claude.ai project doc of the same name)", wl(WR + "/Ideas - Not Scheduled", check=False)],
 [H("bh", "written by this topic"), H("mrb", "the mailbox shared with Market research")],
 ["sugg", "wearh"],
 ["Idea 13's landmark test and replacement rules are now decided; the record can be marked (from Wear and damage)."],
 [])

topic("Engines and tenders", "Done", "", "Game design", ["gdd/data"],
 "The engine roster and tenders: as-built figures, tractive effort, speeds, prices, store names, curve data and performance tags.",
 "Done.",
 [D("03-Content/Engine Data"), D("03-Content/Locomotive Roster"), D("03-Content/Purchase Prices"), D("03-Content/Hauling Benchmarks"), D("03-Content/Unlocks by Level")],
 [H("naming", "section 2, done"), H("pp", "equipment prices against the new goods prices; for awareness")],
 ["eng"],
 ["Nothing open.",
  "Kept as labelled estimates unless a source turns up: Heisler cylinders; Climax B gear ratios; Climax three-truck grate; Shay A 10-ton weight; K-27 slope-back coal 7.71 t; *General Vallejo*; *Bully Boy* weight; BRB&L No. 5 capacities; Maine Forney; two-truck Shay lengths."],
 ["2026-12-03: claimed.", "2026-12-06: done; the branch list is clear."])

topic("Tank cars and liquids", "Done", "", "Game design", ["gdd/data", "gdd/mechanics"],
 "Tank cars, their sizes, names and prices, liquid loads in gallons and fill times.",
 "Done.",
 [D("03-Content/Rolling Stock"), D("03-Content/Car Prototypes"), D("03-Content/Purchase Prices"), D("02-Design/Mechanics", "racks, spouts and pumps")],
 [H("naming", "section 3, done")],
 ["op", "user"],
 ["Nothing open.",
  "To watch: tank-car books not yet consulted (Sloan, Grandt; Pending log)."],
 ["2026-12-03: claimed.", "2026-12-07: done; list clear."])

topic("Operation and physics", "Done", "", "Game design", ["gdd/mechanics"],
 "How trains run: the force model, speeds, air drag, brakes, slack, sanding, curve limits, double-heading and turning engines. Wear rates and damage are with Wear and damage.",
 "Done.",
 [D("02-Design/Mechanics", "A1, A1b, A1c, A2b, C1, C3"), D("03-Content/Engine Data", "\"Curve limits\", \"Running gear for curves\""), D("03-Content/Car Prototypes", "car curve limits")],
 [H("wear", "written by this topic"), H("bh", "status Done 2026-12-06")],
 ["op"],
 ["Nothing open on its own list.",
  "Curve-formula calibration still waits on sources.",
  "Rail weight is deferred with track damage.",
  "Rows marked OPEN in the Pending log, \"Operation and physics\", are playtest details and sources being sought."],
 ["2026-12-03: claimed.", "2026-12-06: done; this branch's list is done."])

topic("Cargo Mini Game", "Done", "", "Game design", ["gdd/mechanics", "gdd/loop"],
 "How loading plays now that goods go by weight and volume: the loading controls, full stops, liquids, and the loading method following the car. Cranes, chutes and fill times are with Loading equipment; car eligibility with Freight cars and loads.",
 "Done. Direction was needed before prototype 2.",
 [D("02-Design/Mechanics", "A4, E2, E2b, E2c"), D("03-Content/Rolling Stock", "\"Car types and what they carry\""), "claude.ai project doc *Loading and Unloading – How It Plays*", BR + " (ideas 4, 5, 10)"],
 [],
 ["cmg", "load"],
 ["Nothing open (user, 2026-12-06).",
  "Handed on: the goods-price map; a Feature Comparison correction for Market research (Pending log)."],
 ["2026-12-06: claimed (renamed from Cargo by weight and volume by the user).", "2026-12-06: done; this branch's list is clear (user)."])

names = [t["name"] for t in T]
assert len(names) == len(set(names)) == 27

# ---------- parse the old Start Here ----------
para = {}
notyet = None
for i, l in enumerate(old):
    m = re.match(r"^\*\*Selected for discussion \([^)]*\): ([^*]+?)\.?\*\*", l)
    if m:
        para[m.group(1).strip()] = (i + 1, l)
    if l.startswith("**Not yet started"):
        notyet = (i + 1, l)
rows = {}
ideas_row = None
start = next(i for i, l in enumerate(old) if l.startswith("| Branch |"))
for i in range(start + 2, len(old)):
    l = old[i]
    if not l.startswith("|"):
        continue
    c1, c2 = l.strip().strip("|").split(" | ", 1)
    n = c1.replace("**", "")
    n = re.split(r" ◀| \(", n)[0].strip()
    if n == "Ideas, not scheduled":
        ideas_row = (i + 1, c2.rstrip(" |"))
    else:
        rows[n] = (i + 1, c1.strip(), c2.rstrip(" |").strip())
fs = next(i for i, l in enumerate(old) if l.startswith("## Not finished in the fold-in"))
fold = {}
for i in range(fs + 4, len(old)):
    l = old[i]
    if not l.startswith("|"):
        break
    cells = [c.strip() for c in l.strip().strip("|").split(" | ")]
    fold.setdefault(cells[-1], []).append((i + 1, cells[0], " | ".join(cells[1:-1])))
assert set(para) <= set(names), set(para) - set(names)
assert set(rows) <= set(names), set(rows) - set(names)
assert set(fold) <= set(names), set(fold) - set(names)
assert notyet and ideas_row
print("paragraphs", len(para), "rows", len(rows), "fold-in rows", sum(len(v) for v in fold.values()))

def fm(typ, status, tags, created=TODAY):
    return "---\ntype: %s\nstatus: %s\ntags: [%s]\ncreated: %s\n---\n\n" % (typ, status, ", ".join(tags), created)
def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

RULES = wl(WR + "/Working Rules", check=False)
audit_topics = []
for t in T:
    n = t["name"]
    oi = WR + "/Open Items/" + n + " - Open Items"
    tp = WR + "/Topics/" + n
    # ---- Open Items file ----
    s = fm("open-items", t["status"].lower(), ["gdd/production", "gdd/open-items"] + t["tags"])
    s += "# %s – Open Items\n\n" % n
    s += "Topic note: [[%s|%s]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.\n\n" % (tp, n)
    s += "## Open now\n\n" + "\n".join("- " + o for o in t["open"]) + "\n\n"
    src = []
    if n in para or n in rows or n in fold or n == "Roadmap":
        s += "## Carried over from Start Here (%s)\n\n" % TODAY
        s += "Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under \"Open now\".\n\n"
        if n in para:
            s += "### From \"Open items by branch\"\n\n" + para[n][1] + "\n\n"; src.append("line %d" % para[n][0])
        if n == "Roadmap":
            s += "### From \"Open items by branch\": topics not yet started and the suggested order\n\n" + notyet[1] + "\n\n"; src.append("line %d" % notyet[0])
        if n in rows:
            s += "### From the branch table, \"Open items it inherits\"\n\nRow heading: %s\n\n%s\n\n" % (rows[n][1], rows[n][2]); src.append("line %d" % rows[n][0])
        if n in fold:
            s += "### From \"Not finished in the fold-in\"\n\n| Item | State |\n|---|---|\n" + "\n".join("| %s | %s |" % (a, b) for _, a, b in fold[n]) + "\n\n"; src += ["line %d" % x[0] for x in fold[n]]
    write(oi + ".md", s.rstrip("\n") + "\n")
    # ---- Topic note ----
    log = list(t["log"])
    if t["status"] == "Claimed":
        log = ["%s: claimed." % t["claimed"]] + log
    if t["status"] == "Open":
        log = ["%s: note created; not yet claimed." % TODAY]
    s = fm("topic", t["status"].lower(), ["gdd/production", "gdd/topic"] + t["tags"])
    s += "# %s\n\n" % n
    s += "**Kind:** %s\n\n**Scope:** %s\n\n**Needed by:** %s\n\n" % (t["kind"], t["scope"], t["needed"])
    s += "## Start reading\n\n" + "\n".join("- " + r for r in t["read"]) + "\n\n"
    s += "## Handoffs\n\n" + ("\n".join("- " + h for h in t["handoffs"]) if t["handoffs"] else "None yet.") + "\n\n"
    s += "## Open items\n\n- [[%s|%s – Open Items]]\n" % (oi, n) + "\n".join("- " + P(k) for k in t["pend"]) + "\n\n"
    s += "## Rules\n\n- %s\n\n" % RULES
    s += "## Log\n\nOne dated line each time the topic is claimed or released.\n\n" + "\n".join("- " + x for x in log) + "\n"
    write(tp + ".md", s)
    audit_topics.append((n, t["status"], ", ".join(src) if src else "none (new)"))

# ---------- Ideas - Not Scheduled ----------
s = fm("working-record", "active", ["gdd/production", "gdd/working-record", "gdd/design"])
s += "# Ideas – Not Scheduled\n\nIdeas no topic owns yet. Not a topic to claim. Moved unchanged from the last row of the old Start Here (%s). When one is taken up, add a row to Start Here or note it in the owning topic, and remove it here.\n\n%s\n" % (TODAY, ideas_row[1])
write(WR + "/Ideas - Not Scheduled.md", s)

# ---------- Working Rules ----------
ws = next(i for i, l in enumerate(old) if l.startswith("## Working rules"))
bul = []
for l in old[ws + 1:]:
    if l.startswith("## "):
        break
    if l.startswith("- "):
        bul.append(l)
assert len(bul) == 15, len(bul)
s = fm("working-record", "active", ["gdd/production", "gdd/working-record"])
s += "# Working Rules\n\nRead by every chat. Start Here holds the claim table and its six instructions; everything else about how to work is here.\n\n"
s += "## Where things go\n\n"
s += "- **The vault** is at `N:\\RailroadGame\\Design`. Attached to a chat it appears as the folder `Design`.\n"
s += "- **Start Here** takes claims, releases and new topic rows only.\n"
s += "- **Your topic's note** (`Working Record/Topics/`) gets one dated line under Log when you claim or release it.\n"
s += "- **Your topic's Open Items file** (`Working Record/Open Items/`) is the short list of what is left. Keep it current. The wording and detail of undecided items go in the Pending Decisions Log.\n"
s += "- **Handoffs** go in `Working Record/Handoffs/`, one file per handoff, saying who it is from, who it is for and the date. Link it from the receiving topic's note under Handoffs. Before starting, check for a Handoff or Open Items file that concerns your topic.\n"
s += "- **Decided items** go in the design notes and the Decision Log.\n"
s += "- **Do not use anything in the vault's root `Sources` folder unless the user tells you to.** `Working Record/Sources/` (the transcriptions the values rest on) is fine to use.\n"
s += "- **User Ideas.md** is the user's own file. Do not edit it except to mark an idea accepted or rejected.\n\n"
s += "## Frontmatter and tags\n\nEvery new note starts with frontmatter: `type`, `status`, `tags` and `created`. Tags use the vault's `gdd/…` family.\n\n"
s += "| Kind of note | type | Tags |\n|---|---|---|\n"
s += "| Topic note | topic | gdd/production, gdd/topic, plus the area tag its design notes use (for example gdd/multiplayer) |\n"
s += "| Open Items file | open-items | gdd/production, gdd/open-items, plus the area tag |\n"
s += "| Handoff | handoff | gdd/production, gdd/handoff, plus the area tag |\n"
s += "| Other Working Record note | working-record | gdd/production, gdd/working-record |\n"
s += "| Design note | as its folder's other notes | as its folder's other notes |\n\n"
s += "Keep a topic note's `status` in step with its row in Start Here (open, claimed, done).\n\n"
s += "## The user's standing rules: how to work\n\n" + "\n".join(bul[:5]) + "\n\n"
s += "## The user's standing rules: design\n\nThese repeat decisions recorded in the Decision Log and the design notes, which are the authority.\n\n" + "\n".join(bul[5:]) + "\n"
write(WR + "/Working Rules.md", s)

# ---------- Folder Guide ----------
def section(title):
    a = next(i for i, l in enumerate(old) if l.startswith(title))
    out = []
    for l in old[a + 1:]:
        if l.startswith("## "):
            break
        out.append(l)
    return out
where = [l for l in section("## Where things are now") if l.startswith("|")]
folder = [l for l in section("## What is in this folder") if l.startswith("|")]
keep = {}
for l in folder[2:]:
    keep[l.split(" | ")[0].strip("| ").strip()] = l.split(" | ", 1)[1].rstrip(" |").strip()
def k(prefix):
    key = [x for x in keep if x.startswith(prefix)]
    assert len(key) == 1, (prefix, key)
    return keep.pop(key[0])
frows = [
 ("Start Here.md", "The claim table and its six instructions. Nothing else."),
 ("Topics/", "One note per topic: scope, where to start reading, its handoffs, its open items and a log (%s)." % TODAY),
 ("Open Items/", "One file per topic: what is left, plus the history carried over from the old Start Here (%s)." % TODAY),
 ("Handoffs/", "Every handoff between chats (gathered %s). Three were copied in from the claude.ai project: Technical Handoff - From Market Research, Market Research - Brainstorm Handoff, Brainstorm Handoff - Updates for Existing Chats." % TODAY),
 ("Handoffs/Handoff - Technical design (prototype 1).md", k("Handoff - Technical design")),
 ("Handoffs/Handoff - Wear and Damage.md", k("Handoff - Wear and Damage")),
 ("Handoffs/Production and Prices Handoff - Updates for Other Chats.md", k("Production and Prices Handoff")),
 ("Handoffs/Handoff - Unloading cranes.md", "What Freight cars and loads hands Loading equipment on unloading cranes and gondola unloading, with the replies and the stakes and log car suggestions (2026-12-06)."),
 ("Handoffs/Handoff - Naming and Sumpter Valley dates.md", "What the Legal chat hands Engines and tenders, Tank cars and liquids and Freight cars and loads on display names and Sumpter Valley car dates (2026-12-05)."),
 ("Working Rules.md", "How to work in the vault: where things go, frontmatter and tags, and the user's standing rules."),
 ("Folder Guide.md", "This note."),
 ("Audit.md", "What was moved where when Start Here was cut down (%s)." % TODAY),
 ("Pending Decisions Log.md", k("Pending Decisions Log.md")),
 ("Ideas - Not Scheduled.md", "Ideas no topic owns yet."),
 ("User Ideas.md", "The user's handwritten ideas. Only the user edits it, except to mark an idea accepted or rejected."),
 ("Brainstorm Record - Ideas Only.md", k("Brainstorm Record")),
 ("Recipe Rework Draft.md", k("Recipe Rework Draft")),
 ("Handoff Checklist.md, Load Counts Draft.md, Sourcing Review Notes.md", k("Handoff Checklist.md")),
 ("Hauling Benchmarks - recalculated draft.md", k("Hauling Benchmarks - recalculated")),
 ("Archive/Start Here - written 2026-12-09.md", "The full Start Here as it stood before it was cut down."),
 ("Archive/Pending Decisions Log - written 2026-12-03.md", k("Archive/Pending Decisions Log")),
 ("Archive/ (other files)", k("Archive/ (other files)")),
 ("Scripts/prices/", k("Scripts/prices/")),
 ("Scripts/", k("Scripts/")),
 ("Sources/", k("Sources/") + " This is `Working Record/Sources/`. The vault's root `Sources` folder (the scanned books and catalogues) is not to be used unless the user says so."),
]
assert not keep, keep
s = fm("working-record", "active", ["gdd/production", "gdd/working-record", "gdd/index"])
s += "# Working Record – Folder Guide\n\n"
s += "The design notes are the authority. This folder holds the record of how the values were reached, the sources, the scripts, the handoffs and the open items. The fold-in of 2026-12-03 and the consistency pass that followed brought the design notes onto the ton classes, the current engine roster, the crane tiers and the 30 levels.\n\n"
s += "## Where decided content lives\n\n" + "\n".join(where) + "\n\n"
s += "## What is in this folder\n\n| File | What it is |\n|---|---|\n" + "\n".join("| %s | %s |" % r for r in frows) + "\n"
write(WR + "/Folder Guide.md", s)

# ---------- lean Start Here ----------
order = [t for t in T if t["status"] == "Open"] + [t for t in T if t["status"] == "Claimed"] + [t for t in T if t["status"] == "Done"]
s = "---\ntype: production\nstatus: active\ntags: [gdd/production, gdd/working-record, gdd/index]\ncreated: 2026-12-03\n---\n\n"
s += "# Working Record – Start Here\n\n"
s += "The vault is at `N:\\RailroadGame\\Design`. Attached to a chat, it appears as the folder `Design`.\n\n"
s += "1. Pick one Open topic. Change its Status to Claimed and add the date.\n"
s += "2. Read only that topic's note and what it links to. Check for its Handoff and Open Items files.\n"
s += "3. When you finish, set Status to Done or Open and add one line of notes to the topic's note, under Log.\n"
s += "4. If you find work that needs its own chat, add a row with a link to the note that holds the details. Check first that no existing topic covers it.\n"
s += "5. Only claim or release topics, or add a new topic row. Do not add anything else to this file.\n"
s += "6. Do not use anything in the vault's root `Sources` folder unless the user tells you to.\n\n"
s += "Each row is one line. Details belong in the linked note.\n\n"
s += "| Topic | Note | Status | Claimed |\n|---|---|---|---|\n"
for t in order:
    s += "| %s | %s | %s | %s |\n" % (t["name"], wl(WR + "/Topics/" + t["name"], t["name"], table=True), t["status"], t["claimed"])
write(WR + "/Start Here.md", s)

# ---------- frontmatter on existing untagged notes ----------
tagged = []
for f, tags, created in [
 ("Brainstorm Record - Ideas Only.md", ["gdd/production", "gdd/working-record", "gdd/design"], "2026-12-04"),
 ("Handoff Checklist.md", ["gdd/production", "gdd/working-record"], "2026-12-03"),
 ("Hauling Benchmarks - recalculated draft.md", ["gdd/production", "gdd/working-record", "gdd/data"], "2026-12-03"),
 ("Load Counts Draft.md", ["gdd/production", "gdd/working-record", "gdd/data"], "2026-12-03"),
 ("Pending Decisions Log.md", ["gdd/production", "gdd/working-record", "gdd/decisions"], "2026-12-03"),
 ("Recipe Rework Draft.md", ["gdd/production", "gdd/working-record", "gdd/economy"], "2026-12-06"),
 ("Sourcing Review Notes.md", ["gdd/production", "gdd/working-record", "gdd/data"], "2026-12-03"),
]:
    p = WR + "/" + f
    x = open(p, encoding="utf-8").read()
    if not x.startswith("---"):
        open(p, "w", encoding="utf-8").write(fm("working-record", "active", tags, created) + x); tagged.append(f)
p = "03-Content/Car Prototypes.md"
x = open(p, encoding="utf-8").read()
if not x.startswith("---"):
    open(p, "w", encoding="utf-8").write("---\ntype: content\nstatus: draft\nstage: production\nsolo-essential: true\ntags: [gdd/content, gdd/data]\ncreated: 2026-12-03\n---\n\n" + x); tagged.append("03-Content/Car Prototypes.md")

# ---------- Pending log: pointer that named the old Start Here sections ----------
p = WR + "/Pending Decisions Log.md"
x = open(p, encoding="utf-8").read()
o = "Details: Start Here, \"Not finished\" and \"Open items by branch\"."
assert x.count(o) == 1
x = x.replace(o, "Details: the topic's file in Working Record/Open Items.")
open(p, "w", encoding="utf-8").write(x)

# ---------- check the digest's carried shares before treating the digest as a duplicate ----------
shares = []
for f in glob.glob("0[23]-*/*.md"):
    for l in open(f, encoding="utf-8"):
        if "35%" in l and "40%" in l and ("45%" in l or "36%" in l):
            shares.append(f); break
print("carried shares found in:", shares)

# ---------- Audit ----------
def ln(title):
    return next(i for i, l in enumerate(old) if l.startswith(title)) + 1
a = fm("working-record", "active", ["gdd/production", "gdd/working-record"])
a += "# Audit – Start Here cut down, %s\n\n" % TODAY
a += "Start Here had grown to %d lines and about 68,000 characters. It was replaced by a claim table with six instructions. This note records where each piece went. The full old text is in `Archive/Start Here - written 2026-12-09.md`, and the vault as it stood is in the snapshot `2026-12-09 0330 before Start Here restructure.zip`. Line numbers refer to the archived copy.\n\n" % len(old)
a += "## Pieces of the old Start Here\n\n| # | Content | Old lines | What was done | Duplicate of |\n|---|---|---|---|---|\n"
pieces = [
 ("\"Updated\" line and Related links", "3", "Dropped", "00-Index/00 Home lists the same notes"),
 ("Status paragraph", "5", "Rewritten into Folder Guide (first paragraph). Its two \"still in old car sizes\" items: the train-crane table went to Loading equipment – Open Items; the basis column was closed 2026-12-07 (Production and prices row)", "Pending Decisions Log header says the same about the fold-in"),
 ("Reading-order sentence", "7", "Replaced by the instruction block in Start Here", "–"),
 ("\"Where things are now\" table, 17 rows", "%d–%d" % (ln("## Where things are now"), ln("## What is in this folder") - 2), "Moved unchanged to Folder Guide, \"Where decided content lives\". Each topic note's \"Start reading\" names its own notes", "Content rows also in 03-Content/Content Lists and 00 Home"),
 ("\"What is in this folder\" table, 13 rows", "%d–%d" % (ln("## What is in this folder"), ln("## Working rules") - 2), "Moved to Folder Guide with the descriptions unchanged; handoff rows repointed to Handoffs/; rows added for the new folders and for files the old table missed (User Ideas, the Naming and Unloading cranes handoffs)", "None"),
 ("Working rules, 5 process bullets", "%d–%d" % (ln("## Working rules") + 2, ln("## Working rules") + 6), "Moved unchanged to Working Rules, \"how to work\"", "Only here, except the \"Your idea\" ✓ rule (Decision Log header)"),
 ("Working rules, 10 design bullets", "%d–%d" % (ln("## Working rules") + 7, ln("## Working rules") + 16), "Moved unchanged to Working Rules, \"design\", marked as repeating the Decision Log. (The plan said not to move these; they were kept because they are short and one of them, not reopening how units are calculated, is a direction rather than a value.)", "Decision Log; most also in Mechanics, Engine Data, Rolling Stock"),
 ("Digest of the current state, 10 bullets and the crane tier table", "%d–%d" % (ln("## Digest of the current state"), ln("## Not finished in the fold-in") - 2), "Not moved. It stays in the archived copy only", "Design notes, by its own statement. Spot-checked 2026-12-09: XP curve, engine size bands, price formula, tender weight rule, car weight rule, yardstick shares, tier throughputs, hoist times, stall point, chute rates, raw anchors, piston speeds and the integrity factor were all found in the design notes or the Decision Log. Carried shares (35 / 40 / 45 / 36%%): %s" % ("found in " + ", ".join(shares) if shares else "NOT found on one line in 02-Design or 03-Content; check Mechanics, \"carried shares\", before relying on the archive")),
 ("\"Not finished in the fold-in\", 6 rows", "%d–%d" % (ln("## Not finished in the fold-in"), ln("## Open items by branch") - 2), "Each row moved unchanged into the Open Items file of the branch it names, under \"From 'Not finished in the fold-in'\". Still live: the train crane table (Loading equipment) and Networking (Multiplayer)", "The three rows marked Done are in Engine Data and Car Prototypes"),
 ("\"Open items by branch\": 13 \"Selected for discussion\" paragraphs", "%d–%d" % (min(v[0] for v in para.values()), max(v[0] for v in para.values())), "Each moved unchanged into its topic's Open Items file. Scope, boundaries and where to start were written into the topic note; what is still open was listed under \"Open now\"", "The \"Decided\" lists repeat the Decision Log and design notes. They were moved whole instead of being checked item by item"),
 ("\"Not yet started\" paragraph (next pick and suggested order)", str(notyet[0]), "Moved unchanged into Roadmap – Open Items. \"Next pick: Map and world design\" is in the Map and world design topic note; each topic note has a \"Needed by\" line", "Scope and Roadmap; claude.ai project doc Roadmap – Planning Record"),
 ("Branch table, \"Open items it inherits\", 25 rows", "%d–%d" % (min(v[0] for v in rows.values()), max(v[0] for v in rows.values())), "Each cell moved unchanged into its topic's Open Items file. The row's Selected / Not started marking became Status and Claimed in Start Here", "Overlaps the paragraphs above"),
 ("\"Ideas, not scheduled\" row", str(ideas_row[0]), "Moved unchanged to Ideas - Not Scheduled", "None found"),
]
for i, pc in enumerate(pieces, 1):
    a += "| %d | %s | %s | %s | %s |\n" % ((i,) + pc)
a += "\n## Topics\n\nEach topic has a note in Topics/ and a file in Open Items/. Roadmap and Game design brainstorm had chats but no row in the old table; rows were added so no chat claims them twice.\n\n| Topic | Status | Old Start Here lines carried into its Open Items file |\n|---|---|---|\n"
for r in audit_topics:
    a += "| %s | %s | %s |\n" % r
a += "\nStatus was set from the old markings: NOT STARTED became Open; SELECTED became Claimed with its date; a topic whose chat had said its list was clear or done, with nothing handed back since, became Done.\n\n"
a += "## Handoffs\n\n| File | What was done |\n|---|---|\n"
a += "| Handoff - Naming and Sumpter Valley dates, Handoff - Technical design (prototype 1), Handoff - Wear and Damage, Production and Prices Handoff - Updates for Other Chats | Moved from Working Record/ to Working Record/Handoffs/; frontmatter added; text unchanged |\n"
a += "| Handoff - Unloading cranes | Moved to Handoffs/ and replaced with the claude.ai project copy (*Unloading Cranes Handoff – From Freight Cars*), which held every line of the vault copy plus the replies and the stakes and log car sections (99 lines against 38) |\n"
a += "| Technical Handoff - From Market Research, Market Research - Brainstorm Handoff, Brainstorm Handoff - Updates for Existing Chats | Copied in from the claude.ai project, where they had lived only; frontmatter added. The project docs are unchanged, so two copies now exist |\n"
a += "| References | `Working Record/Handoff - …` paths repointed to `Working Record/Handoffs/…` in the Pending Decisions Log and Locomotive Roster |\n\n"
a += "## Frontmatter and tags added\n\nFrontmatter only; no text changed: " + "; ".join(tagged) + ". Every new note was written with frontmatter. User Ideas.md was left untouched.\n\n"
a += "## Other edits\n\n- Pending Decisions Log, \"Deferred to their own chats\": the pointer to Start Here's old sections now points to Working Record/Open Items.\n- Version History: snapshot row and a notes-changed row added.\n- Script: `Scripts/start_here_restructure.py`.\n\n"
a += "## Found on the way, not changed\n\n- The `Version History` folder held only its index note after the vault moved; the earlier snapshot zips listed in it were not in the folder.\n- Links written as `Game Projects/Railroad Game/…` in the design notes no longer match the vault root.\n- Chats' older commands use the folder name `Railroad Game`; it is now `Design`.\n- Roadmap – Planning Record and Loading and Unloading – How It Plays exist only as claude.ai project docs (the second is also Mechanics E2c).\n"
write(WR + "/Audit.md", a)

# ---------- Version History ----------
p = "06-Production/Version History/Version History.md"
L = open(p, encoding="utf-8").read().rstrip("\n").split("\n")
kk = max(i for i, l in enumerate(L) if l.startswith("| 20") and ".zip |" in l.split(" | ")[0] + " |")
L.insert(kk + 1, "| 2026-12-09 0330 before Start Here restructure.zip | 2026-12-09, about 03:30 (New York) | State before Start Here was cut down to a claim table (the vault's root Sources folder left out) |")
L.append("| 2026-12-09 | Working Record: Start Here (replaced), Topics/ and Open Items/ (new, 27 each), Handoffs/ (5 moved, 3 copied from the project), Folder Guide, Working Rules, Ideas - Not Scheduled, Audit (new); frontmatter on 7 Working Record notes and Car Prototypes; Pending log and Locomotive Roster (handoff paths) | Start Here cut down to instructions and a claim table; details in Working Record/Audit.md |")
open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("done; tagged:", tagged)
