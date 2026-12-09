---
type: concept
status: draft
stage: concept
solo-essential: false
tags: [gdd/concept, gdd/market]
created: 2026-12-04
---

# Century of Steam: how it's meant to play

Researched 2026-12-04 from the Steam page and news, Studio 346's dev vlog index, press and forum reports. Most gameplay detail lives in Patreon and YouTube videos that couldn't be opened, so this is what the text around them says. Shared copy: Century of Steam tab of [Train Game – Competitive Market Research](https://claude.ai/artifact/SUmRDBgJKwEwUyQgg6focw).

Century of Steam is a **first-person, simulation-first narrow-gauge railroad** where you build your line in real time, run small operations with historically exact equipment, and serve industries with a tycoon layer on top. It aims at our exact audience and is being built with more historical rigour and a larger following than any rival. Its weak points so far: no release date after 3½ years, a scope the team itself worries about, and an industry system that onlookers call complicated.

## Team, audience and status

| Item | What's known | Source |
|---|---|---|
| Team | Studio 346, led by Mark "Hyce" Huber (Colorado Railroad Museum, train-sim YouTuber); several members worked on Railroads Online; a research team and historians (e.g. Matt Mihalo) | [Notebookcheck 2023](https://www.notebookcheck.com/Century-of-Steam-Neuer-Bahnsimulator-mit-Multiplayer-Co-Op-Modus-will-Lok-Historie-genau-abbilden.737168.0.html); [r/trainsim](https://redlib.cypherpunktools.com/r/trainsim/comments/1jqwbzs/century_of_steam_is_looking_fantastic); [dev vlogs](https://www.studio346.net/cosdvlogs.html) |
| Following | About 62,000 Steam wishlists and 7,000 followers; 22,100 YouTube subscribers; announcement trailer 121,000 views | [SteamData.AI](https://steamdata.ai/game/2517940/century-of-steam) |
| Funding and cadence | Patreon; vlogs reach patrons a month before YouTube, roughly every one to two months since 2023 | [Steam news](https://steamcommunity.com/app/2517940/allnews/) |
| Engine | Unreal Engine 5 (moving from 5.4 to 5.7 in 2026) | Steam news |
| Release | None set. "Not 2025"; Notebookcheck called 2026 unlikely; a date only once the game feels complete; next public demo Jan 30–31, 2027 at Amherst | [Notebookcheck 2025](https://www.notebookcheck.com/Century-of-Steam-wird-Rangieren-mit-Stossbaum-erlauben.1094904.0.html); [Steam forum](https://steamcommunity.com/app/2517940/discussions/0/3824173836663750856/) |

## How it plays, system by system

| System | What has been shown or stated | Compared with our plan |
|---|---|---|
| Setting | 3 ft American narrow gauge, 1869 to 1969; maps Ponderosa and San Juan; smaller operations rather than Railroader-sized networks | Same gauge; we stop in the late 1920s and are steam only |
| Equipment | Steam (Lima Shays, K-37, C-19 No. 346, EBT Mikados, NCO and SP Ten-Wheelers, Mason bogies, a Baldwin steam motor) and diesels (ALCo DL535E, GE 50-ton, GE shovel-nose); models change detail by year | Heavy overlap on D&RGW, EBT and White Pass; our year rule is the same idea |
| Driving and steam | Simulated valve events; coal, wood and oil firing; water simulation; injectors; boiler explosions; a whistle synthesised from steam pressure and how the cord is pulled | We match the force model and firing; their whistle and firing fidelity are their brand |
| Train handling | Knuckle, bent-link and split-knuckle couplers; Westinghouse and automatic air brakes; poling; railroad torpedoes | We chose knuckle couplers only, for simplicity |
| Building | Real-time track and infrastructure building is "a core feature"; bridges, cuts, tunnels, plowing; turntables and a modular roundhouse; track tools still unfinished in Aug 2025, with "new track items" in the works; not in the 2023 demo. Reported by players, unverified: a mid-2026 Patreon video showed an overhead map of player-placed track, bridges, switches and water towers, but not the laying itself; a hint about a diamond crossing at any angle | We forbid cuts and fills |
| Signals | Working automatic block signals | Pillar 1 rules out signals as automation; occupancy-only signals are a separate question |
| Industries and economy | Industry UI, cargo transfers between industries, cargo damage, payout modifiers, wrecked cargo and equipment handling, flammable and explosive cargo, interchanges; "tycoon elements"; onlookers call it more in-depth than Railroader or Derail Valley, and a bit complicated | Comparable chains; our loading tiers and Freight House are simpler to read |
| Weather | Snowdrifts that stop strong engines; plows; weather-reactive engines and scenery | We plan weather, a snow plow attachment and snow on track |
| Customization | Paint, plows, lettering, weathering, murals, heralds and emblems: "trillions" of combinations per engine | Far ahead of our company branding |
| Multiplayer | Single and multiplayer, both needing an internet connection for Steam; co-op splits jobs (driver, coupler, switch tender); multiplayer unfinished in Aug 2025 | Ours is required for 1.0 and has companies, ownership and permissions designed |
| Interface | Throw switches from inside the cab; teleport back to the cab; HUD mode; colourblind options; keybinds; map UI; a recent "Simple Controls and Straight Air Brakes" dev vlog | We have auto-load from the cab, nothing on switches from the cab; Accessibility note still a blank checklist |
| Progression | Not shown; a player's "career mode?" question is unanswered | Our 30 levels, carried unlocks and difficulty dial have no stated counterpart |

## What it hasn't shown

- A progression or career structure, or how a new player is taught.
- Any cozy or difficulty settings.
- Finished track tools and finished multiplayer.
- Price or modding plans. Platforms: PC only; the studio does not intend to support consoles, and controller and VR support may come later ([studio page](https://www.studio346.net/centuryofsteam.html)).

## What it means for us

| | Detail |
|---|---|
| Where it will beat us | Historical depth, firing and sound fidelity, customization, an audience of 62,000 wishlists, diesels and a longer era |
| Where we can beat it | A cozy-to-punishing dial; a clear 30-level path; crane loading as play; the diorama look; companies and unlocks that carry between servers; a release date |
| Watch | The Amherst demo (Jan 30–31, 2027): track tools, industries, difficulty; whether its industries stay "complicated" |
| Avoid | Competing on fidelity alone, where a museum-backed team with a head start will win |

Related: [[Game Projects/Railroad Game/01-Concept/Competitive Analysis|Competitive Analysis]], [[Game Projects/Railroad Game/01-Concept/Feature Comparison|Feature Comparison]]
