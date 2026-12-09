---
type: index
status: active
tags: [gdd/index]
created: 2026-11-26
---

# Railroad Game (working title): Design Vault

> **One-line pitch:** Build a railroad across a tabletop diorama of the American frontier (1871 to the late 1920s), then drive your own steam engines to haul cargo between the industries that produce and need it.
> **Current stage:** `concept`
> **Engine / platform:** Unreal Engine (source build) / Windows, Mac, Linux, Steam Deck
> **Team:** solo

## How to use this vault
1. Copy this whole folder into Obsidian as a vault (or as a subfolder of an existing one).
2. In Obsidian, set **Settings → Core plugins → Templates** to use the `Templates` folder.
3. Duplicate the folder per game, or rename these notes per game.
4. Fill docs **in stage order**, not top to bottom. Every note carries `solo-essential` and `stage` in its frontmatter so you can filter.
5. The prototype is the source of truth. If a doc and the game disagree, update the doc or cut the feature.

**Legend:** ⭐ solo essential | 🔹 add when the project grows | ▫️ team, publisher, or commercial only

## 01 Concept (stage: concept)
- ⭐ [[Game Projects/Railroad Game/01-Concept/One-Pager|One-Pager]]: the whole game on one page
- ⭐ [[Game Projects/Railroad Game/01-Concept/Design Pillars|Design Pillars]]: 3-5 rules that settle arguments
- 🔹 [[Game Projects/Railroad Game/01-Concept/Game Concept Document|Game Concept Document]]: expanded 3-5 page pitch
- 🔹 [[Game Projects/Railroad Game/01-Concept/Player Personas|Player Personas]]
- 🔹 [[Game Projects/Railroad Game/01-Concept/Competitive Analysis|Competitive Analysis]]
- ▫️ [[Game Projects/Railroad Game/01-Concept/Pitch Deck Outline|Pitch Deck Outline]]

## 02 Design (stage: prototype → production)
- ⭐ [[Game Projects/Railroad Game/02-Design/Game Design Document (GDD)|Game Design Document (GDD)]]: the hub; links to everything below
- ⭐ [[Game Projects/Railroad Game/02-Design/Core Loop|Core Loop]]
- ⭐ [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]]
- ⭐ [[Game Projects/Railroad Game/02-Design/Progression and Economy|Progression and Economy]]
- 🔹 [[Game Projects/Railroad Game/02-Design/Systems Index|Systems Index]]: one note per system (use the [[Game Projects/Railroad Game/Templates/System Design Doc|System Design Doc]] template)
- 🔹 [[Game Projects/Railroad Game/02-Design/Controls and Input|Controls and Input]]
- 🔹 [[Game Projects/Railroad Game/02-Design/Balance Notes|Balance Notes]]
- 🔹 [[Game Projects/Railroad Game/02-Design/Multiplayer and Social Design|Multiplayer and Social Design]]
- 🔹 [[Game Projects/Railroad Game/02-Design/Accessibility|Accessibility]]

## 03 Content
- 🔹 [[Game Projects/Railroad Game/03-Content/World Bible|World Bible]]
- 🔹 [[Game Projects/Railroad Game/03-Content/Narrative Outline|Narrative Outline]]
- 🔹 [[Game Projects/Railroad Game/03-Content/Characters Index|Characters Index]]
- 🔹 [[Game Projects/Railroad Game/03-Content/Level and Content Design|Level and Content Design]]
- ⭐ [[Game Projects/Railroad Game/03-Content/Content Lists|Content Lists]]: index of the data pages (goods and production, cargo values, locomotive roster, engine data, rolling stock, hauling benchmarks, unlocks, purchase prices)

## 04 Presentation
- 🔹 [[Game Projects/Railroad Game/04-Presentation/UI-UX Design|UI-UX Design]]
- 🔹 [[Game Projects/Railroad Game/04-Presentation/Art Bible|Art Bible]]
- 🔹 [[Game Projects/Railroad Game/04-Presentation/Audio Design|Audio Design]]
- ▫️ [[Game Projects/Railroad Game/04-Presentation/Localization|Localization]]

## 05 Technical
- ⭐ [[Game Projects/Railroad Game/05-Technical/Technical Design Document|Technical Design Document]]
- 🔹 [[Game Projects/Railroad Game/05-Technical/Data and Save Systems|Data and Save Systems]]
- 🔹 [[Game Projects/Railroad Game/05-Technical/Networking|Networking]]
- 🔹 [[Game Projects/Railroad Game/05-Technical/Tools and Pipeline|Tools and Pipeline]]
- 🔹 [[Game Projects/Railroad Game/05-Technical/Performance Budget|Performance Budget]]

## 06 Production
- ⭐ [[Game Projects/Railroad Game/06-Production/Scope and Roadmap|Scope and Roadmap]]: includes MVP and the cut list
- ⭐ [[Game Projects/Railroad Game/06-Production/Road to Playtest|Road to Playtest]]: everything left before the first playtest
- ⭐ [[Game Projects/Railroad Game/06-Production/Risk Register|Risk Register]]
- ⭐ [[Game Projects/Railroad Game/06-Production/Prototype Log|Prototype Log]]
- ⭐ [[Game Projects/Railroad Game/06-Production/Decision Log|Decision Log]]
- 🔹 [[Game Projects/Railroad Game/06-Production/Playtest Plan and Log|Playtest Plan and Log]]
- 🔹 [[Game Projects/Railroad Game/06-Production/QA Test Plan|QA Test Plan]]
- 🔹 [[Game Projects/Railroad Game/06-Production/Changelog|Changelog]]
- 🔹 [[Game Projects/Railroad Game/06-Production/Release Checklist|Release Checklist]]

## 07 Business
- 🔹 [[Game Projects/Railroad Game/07-Business/Market Analysis|Market Analysis]]
- 🔹 [[Game Projects/Railroad Game/07-Business/Monetization Plan|Monetization Plan]]
- 🔹 [[Game Projects/Railroad Game/07-Business/Budget and Schedule|Budget and Schedule]]
- 🔹 [[Game Projects/Railroad Game/07-Business/Legal and Licensing|Legal and Licensing]]
- 🔹 [[Game Projects/Railroad Game/07-Business/Marketing and Store Page|Marketing and Store Page]]
- ▫️ [[Game Projects/Railroad Game/07-Business/Post-Launch Plan|Post-Launch Plan]]

## Reference
- [[Game Projects/Railroad Game/00-Index/Examples and References|Examples and References]]: real GDDs and templates to study
- Templates live in `Templates/` (system, character, item, enemy, quest, level, playtest, decision, experiment)

## Suggested order for a solo project
1. [[Game Projects/Railroad Game/01-Concept/One-Pager|One-Pager]] → [[Game Projects/Railroad Game/01-Concept/Design Pillars|Design Pillars]] → [[Game Projects/Railroad Game/02-Design/Core Loop|Core Loop]]
2. Build the riskiest piece; log it in [[Game Projects/Railroad Game/06-Production/Prototype Log|Prototype Log]] and [[Game Projects/Railroad Game/06-Production/Risk Register|Risk Register]]
3. [[Game Projects/Railroad Game/02-Design/Game Design Document (GDD)|Game Design Document (GDD)]] + [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]] as systems stabilize
4. [[Game Projects/Railroad Game/06-Production/Scope and Roadmap|Scope and Roadmap]] with a hard MVP and cut list
5. Everything else when a decision gets too big to hold in your head, or someone else needs it

## Optional: Dataview dashboard
If you use the Dataview plugin:
```dataview
TABLE type, status, stage, solo-essential
FROM ""
WHERE solo-essential = true
SORT stage ASC
```
