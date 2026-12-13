---
type: index
status: active
stage: concept
solo-essential: true
tags: [gdd/index]
created: 2026-11-26
---

# Railroad Game (working title): Design Vault

> **One-line pitch:** Drive your own steam engines across a tabletop diorama of the American frontier (1871 to the late 1920s), hauling cargo between the industries that produce and need it, and build the railroad that gets you there.
> **Current stage:** `Prototype 1` (scoped 2026-12-06, not started)
> **Engine / platform:** Unreal Engine (source build) / Windows, Mac, Linux, Steam Deck
> **Team:** solo

## How to use this vault
1. Start at [[06-Production/Working Record/Start Here|Start Here]]: each chat claims one topic there and reads only that topic's notes. Technical and build chats start at [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]] instead.
2. The rules, the folder structure, naming, frontmatter and which template to use are in [[00-Index/Conventions|Conventions]]. How to work in the vault is in [[06-Production/Working Record/Working Rules|Working Rules]].
3. In Obsidian, set **Settings → Core plugins → Templates** to use the `Templates` folder.
4. Fill docs **in stage order**, not top to bottom. Every note carries `solo-essential` and `stage` in its frontmatter so you can filter.
5. The prototype is the source of truth. If a doc and the game disagree, update the doc or cut the feature.

**Legend:** ⭐ solo essential | 🔹 add when the project grows | ▫️ team, publisher, or commercial only

## 01 Concept (stage: concept)
- ⭐ [[01-Concept/One-Pager|One-Pager]]: the whole game on one page
- ⭐ [[01-Concept/Design Pillars|Design Pillars]]: 3-5 rules that settle arguments
- 🔹 [[01-Concept/Game Concept Document|Game Concept Document]]: expanded 3-5 page pitch
- 🔹 [[01-Concept/Player Personas|Player Personas]]
- 🔹 [[01-Concept/Competitive Analysis|Competitive Analysis]]
- 🔹 [[01-Concept/Feature Comparison|Feature Comparison]]: rivals against our plan, system by system
- 🔹 [[01-Concept/Century of Steam Profile|Century of Steam Profile]]: the closest rival, how it is meant to play
- 🔹 [[01-Concept/Payment and Track Laying Research|Payment and Track Laying Research]]: how rivals pay by distance and lay track
- ▫️ [[01-Concept/Pitch Deck Outline|Pitch Deck Outline]]

## 02 Design (stage: prototype → production)
- ⭐ [[02-Design/Game Design Document (GDD)|Game Design Document (GDD)]]: the hub; links to everything below
- ⭐ [[02-Design/Core Loop|Core Loop]]
- ⭐ [[02-Design/Mechanics|Mechanics]]: the hub for the system notes; its table says which note holds each section (A1 to E4)
- ⭐ [[02-Design/Progression and Economy|Progression and Economy]]
- 🔹 [[02-Design/Systems Index|Systems Index]]: one note per system (use the [[Templates/System Design Doc|System Design Doc]] template). The system notes, in `02-Design/Systems/`:
  - ⭐ [[02-Design/Systems/Driving controls|Driving controls]]
  - ⭐ [[02-Design/Systems/Braking|Braking]]
  - ⭐ [[02-Design/Systems/Train simulation, wheel slip and sanding|Train simulation, wheel slip and sanding]]
  - ⭐ [[02-Design/Systems/Derailments and rerailing|Derailments and rerailing]]
  - ⭐ [[02-Design/Systems/Firebox, steam and water|Firebox, steam and water]]
  - ⭐ [[02-Design/Systems/Fuel and water supply|Fuel and water supply]]
  - ⭐ [[02-Design/Systems/On foot and god mode|On foot and god mode]]
  - ⭐ [[02-Design/Systems/Component maintenance|Component maintenance]]
  - ⭐ [[02-Design/Systems/Weather|Weather]]
  - ⭐ [[02-Design/Systems/Calendar|Calendar]]
  - ⭐ [[02-Design/Systems/Random events|Random events]]
  - ⭐ [[02-Design/Systems/Track|Track]]
  - ⭐ [[02-Design/Systems/Engine houses and buildings|Engine houses and buildings]]
  - ⭐ [[02-Design/Systems/Buying engines and rolling stock|Buying engines and rolling stock]]
  - ⭐ [[02-Design/Systems/Industries|Industries]]
  - ⭐ [[02-Design/Systems/Loading, unloading and payment|Loading, unloading and payment]]
  - ⭐ [[02-Design/Systems/Cargo damage and loss|Cargo damage and loss]]
  - ⭐ [[02-Design/Systems/Passengers|Passengers]]
- 🔹 [[02-Design/Controls and Input|Controls and Input]]
- 🔹 [[02-Design/Balance Notes|Balance Notes]]
- 🔹 [[02-Design/Multiplayer and Social Design|Multiplayer and Social Design]]
- 🔹 [[02-Design/Accessibility|Accessibility]]

## 03 Content
- 🔹 [[03-Content/World Bible|World Bible]]: setting and places (Map and world design; not started)
- 🔹 [[03-Content/Level and Content Design|Level and Content Design]]: the maps (Map and world design; not started)
- ⭐ [[03-Content/Content Lists|Content Lists]]: index of the data pages (goods and production, cargo values, locomotive roster, engine data, rolling stock, hauling benchmarks, unlocks, purchase prices)

## 04 Presentation
- 🔹 [[04-Presentation/UI-UX Design|UI-UX Design]]
- 🔹 [[04-Presentation/Art Bible|Art Bible]]
- 🔹 [[04-Presentation/Audio Design|Audio Design]]
- ▫️ [[04-Presentation/Localization|Localization]]

## 05 Technical
- ⭐ [[05-Technical/Technical Design Document|Technical Design Document]]
- 🔹 [[05-Technical/Data and Save Systems|Data and Save Systems]]
- 🔹 [[05-Technical/Networking|Networking]]
- 🔹 [[05-Technical/Tools and Pipeline|Tools and Pipeline]]
- 🔹 [[05-Technical/Performance Budget|Performance Budget]]
- 🔹 [[05-Technical/Terrain|Terrain]]

## 06 Production
- ⭐ [[06-Production/Scope and Roadmap|Scope and Roadmap]]: release plan, stages and milestones
- ⭐ [[06-Production/Road to Playtest|Road to Playtest]]: everything left before Prototype 2
- ⭐ [[06-Production/Prototype 1 Scope|Prototype 1 Scope]]: what the first build tests and leaves out
- ⭐ [[06-Production/Working Record/Start Here|Working Record: Start Here]]: the topic claim table design chats start from; [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]]: the claim table for technical and build chats; [[06-Production/Working Record/Folder Guide|Folder Guide]] and [[06-Production/Working Record/Working Rules|Working Rules]] explain the rest of the Working Record; [[06-Production/Working Record/Unsorted|Unsorted]] holds text taken out of notes on 2026-12-09 that has no home yet
- ⭐ [[06-Production/Risk Register|Risk Register]]
- ⭐ [[06-Production/Prototype Log|Prototype Log]]
- ⭐ [[06-Production/Decision Log|Decision Log]]
- 🔹 [[06-Production/Playtest Plan and Log|Playtest Plan and Log]]
- 🔹 [[06-Production/QA Test Plan|QA Test Plan]]
- 🔹 [[06-Production/Changelog|Changelog]]
- 🔹 [[06-Production/Release Checklist|Release Checklist]]

## 07 Business
- 🔹 [[07-Business/Market Analysis|Market Analysis]]
- 🔹 [[07-Business/Monetization Plan|Monetization Plan]]
- 🔹 [[07-Business/Budget and Schedule|Budget and Schedule]]
- 🔹 [[07-Business/Legal and Licensing|Legal and Licensing]]
- 🔹 [[07-Business/Marketing and Store Page|Marketing and Store Page]]
- ▫️ [[07-Business/Post-Launch Plan|Post-Launch Plan]]

## Reference
- [[00-Index/Conventions|Conventions]]: how the vault is laid out, how notes are named, the frontmatter and which template to use
- [[00-Index/Examples and References|Examples and References]]: real GDDs and templates to study
- Templates live in `Templates/` (topic note, open items, handoff, data page, system design doc, research note, source transcription, experiment and playtest session); which one to use and where to save the note is in Conventions, "Templates"

## Suggested order for a solo project
1. [[01-Concept/One-Pager|One-Pager]] → [[01-Concept/Design Pillars|Design Pillars]] → [[02-Design/Core Loop|Core Loop]]
2. Build the riskiest piece; log it in [[06-Production/Prototype Log|Prototype Log]] and [[06-Production/Risk Register|Risk Register]]
3. [[02-Design/Game Design Document (GDD)|Game Design Document (GDD)]] + [[02-Design/Mechanics|Mechanics]] as systems stabilize
4. [[06-Production/Scope and Roadmap|Scope and Roadmap]] with the release stages and milestones
5. Everything else when a decision gets too big to hold in your head, or someone else needs it

## Optional: Dataview dashboard
If you use the Dataview plugin:
```dataview
TABLE type, status, stage, solo-essential
FROM ""
WHERE solo-essential = true
SORT stage ASC
```
