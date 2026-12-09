---
type: production
status: draft
stage: production
solo-essential: false
tags: [gdd/production, gdd/qa]
created:
---

# QA Test Plan

## Test scope
Platforms, builds, languages, input devices.

## Test areas
| Area | Key cases | Priority | Status |
|---|---|---|---|
| Core loop | | P0 | |
| Save / load | | P0 | |
| UI / menus | | P1 | |
| Settings | | P1 | |
| Multiplayer | | P1 | |
| Accessibility | | P2 | |
| Localization | | P2 | |

## Test cases
| ID | Steps | Expected | Pass/Fail | Build |
|---|---|---|---|---|

## Regression checklist
Run before every build that goes to testers.
- [ ] New game → quit → continue
- [ ] Settings persist
- [ ] No hard crashes in core loop for 30 minutes

## Bug triage
- **P0:** crash, data loss, blocker
- **P1:** major feature broken
- **P2:** minor / cosmetic
- **P3:** polish

## Bug tracker
Where and how bugs are filed. Required fields: build, steps, expected, actual, evidence.

## Exit criteria for each milestone
Tie to [[Game Projects/Railroad Game/06-Production/Scope and Roadmap|Scope and Roadmap]].

Related: [[Game Projects/Railroad Game/06-Production/Release Checklist|Release Checklist]], [[Game Projects/Railroad Game/02-Design/Accessibility|Accessibility]]
