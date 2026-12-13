"""Audit STRUCTURE items S-04 (headings), S-06, S-07 (pointers), T-04 and T-05.
Stock text that is removed goes to Working Record/Unsorted, word for word. No decided text changes.
Usage: VAULT=<vault root> python3 structure_s_t_patch.py"""
from vo import *
# ---- S-04 headings
PP = '03-Content/Purchase Prices.md'
sub(PP, '## Purchase prices\n**Decided:**\n', '## Purchase prices\n\n### Decided\n')
sub(PP, '\n**Engine prices (decided 2026-11-28; recalculated 2026-12-03 for the 59 as-built engines; working values, era handling pending)**\n', '\n### Engine prices (decided 2026-11-28; recalculated 2026-12-03 for the 59 as-built engines; working values, era handling pending)\n')
sub(PP, '\n**Car prices (by ton class; decided 2026-12-02, written 2026-12-03)**\n', '\n### Car prices (by ton class; decided 2026-12-02, written 2026-12-03)\n')
sub('03-Content/Car Prototypes.md', '\nUser-sourced candidate prototypes for each car slot (names and looks decided;', '\n## Car table (in unlock order)\n\nUser-sourced candidate prototypes for each car slot (names and looks decided;')
# ---- S-06 Content Lists
CL = '03-Content/Content Lists.md'
s = rd(CL); a = s.index('## Sources\n') + len('## Sources\n'); b = s.index('\nRelated: [[02-Design/Progression and Economy')
lst = s[a:b].strip('\n'); assert lst.startswith('- Locomotive roster:') and lst.count('\n') == 32, lst.count('\n')
SRC = '06-Production/Working Record/Sources/content_lists_web_sources.md'
wr(SRC, '''---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record]
created: 2026-12-09
---

# Web sources behind the data pages (from Content Lists)

**Source:** the "Sources" list of `03-Content/Content Lists.md`, moved here on 2026-12-09 (Audit, S-06) because an index note is not the place for a source list. The list is unchanged. It is a list of links by subject, not a transcription.

''' + lst + '\n')
wr(CL, s[:a] + 'The web sources behind the data pages are listed in [[06-Production/Working Record/Sources/content_lists_web_sources|content_lists_web_sources]] (moved 2026-12-09).\n' + s[b:])
print('ok Content Lists sources moved')
sub(CL, 'e.g. `cargo_logs`, `ind_logging_camp`, `loco_jupiter`', 'e.g. `cargo_logs`, `ind_logging_camp`')
unsorted('Content Lists, "Naming and ID conventions"', 'S-06: a placeholder example; no engine of that name is in the roster', 'The third example ID: `loco_jupiter`')
# ---- S-07 pointers from each home note to where the content is recorded now
SR = '[[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan"'
TDD = '05-Technical/Technical Design Document.md'
sub(TDD, '## Platforms and target specs\n', '## Platforms and target specs\nDecided so far: ' + SR + ' (the Platforms row).\n\n')
sub(TDD, '## Engine and tooling\n', '## Engine and tooling\nDecided so far: ' + SR + ' (the Engine row).\n\n')
sub('07-Business/Monetization Plan.md', '## Model\n', '## Model\nDecided so far: the release path (Demo, Early Access, 1.0) and the Early Access scope are in ' + SR + '. A suggestion for DLC, not decided, is in [[07-Business/Market Analysis|Market Analysis]], "Price points (checked 2026-12-04)".\n\n')
sub('06-Production/Risk Register.md', 'Prototype the scariest unknowns first.\n', 'Prototype the scariest unknowns first.\n\nRisks that other notes say to log here, not yet logged: [[01-Concept/One-Pager|One-Pager]], "Biggest unknown" (two); [[02-Design/Core Loop|Core Loop]], "Why is each loop fun?" (the design risk "too big to drive alone"); [[06-Production/Prototype 1 Scope|Prototype 1 Scope]], "Suggested, not decided" (networked train physics as the riskiest part).\n')
sub('01-Concept/Player Personas.md', 'Keep to 2-3. Base on real people or real players of comparable games, not guesses.\n', 'Keep to 2-3. Base on real people or real players of comparable games, not guesses.\n\nThe target player as described so far: [[01-Concept/One-Pager|One-Pager]], "Target player". The market side: [[07-Business/Market Analysis|Market Analysis]], "Target market".\n')
sub('07-Business/Legal and Licensing.md', '## IP and trademark\n', '## IP and trademark\nResearched so far: [[06-Production/Working Record/Pending Decisions Log|Pending Decisions Log]], "Directions from the user (not yet decisions)" (trademarks and copyright; railroad names on cars), and [[06-Production/Working Record/Handoffs/Handoff - Naming and Sumpter Valley dates|Handoff - Naming and Sumpter Valley dates]]. The display-name rule is in [[03-Content/Car Prototypes|Car Prototypes]], "Display names".\n\n')
# ---- T-04 stock sections that do not fit
A = '04-Presentation/Audio Design.md'
sub(A, '| Ambient | | | | |\n| Combat / impacts | | | | |\n', '| Ambient | | | | |\n')
sub(A, '## Voice\nVO plans, barks, localization needs.\n\n', '')
unsorted('Audio Design, "Sound effects" and "Voice"', 'T-04: stock sections that do not fit', '| Combat / impacts | | | | |\n\n## Voice\nVO plans, barks, localization needs.')
sub('04-Presentation/UI-UX Design.md', '| Pause | | | | |\n| Inventory | | | | |\n', '| Pause | | | | |\n')
unsorted('UI-UX Design, "Screen inventory"', 'T-04: stock row that does not fit', '| Inventory | | | | |')
sub('02-Design/Accessibility.md', '- [ ] Adjustable timing / QTE alternatives', '- [ ] Adjustable timing')
unsorted('Accessibility, "Motor"', 'T-04: stock wording that does not fit', 'The end of the line "- [ ] Adjustable timing / QTE alternatives": "/ QTE alternatives"')
sub('02-Design/Controls and Input.md', 'Buffer windows, coyote time, aim assist, dead zones, input latency budget.', 'Buffer windows, dead zones, input latency budget.')
unsorted('Controls and Input, "Input feel targets"', 'T-04: stock wording that does not fit', 'From the line "Buffer windows, coyote time, aim assist, dead zones, input latency budget.": "coyote time, aim assist,"')
sub('05-Technical/Data and Save Systems.md', 'Format (ScriptableObjects, DataAssets, JSON, CSV)', 'Format (DataAssets, JSON, CSV)')
unsorted('Data and Save Systems, "Static game data"', 'T-04: a Unity term; the engine is Unreal', 'From the line "Format (ScriptableObjects, DataAssets, JSON, CSV), schema, validation, hot-reload.": "ScriptableObjects,"')
# ---- T-05 unfilled stock notes marked "not started"
ban = '> **Not started** (marked 2026-12-09; Audit, T-05). The headings and prompts below are the vault\'s stock template and have not been filled in for this game.'
extra = {'06-Production/Risk Register.md': ' The one line that points to risks named in other notes was added the same day (S-07).', '01-Concept/Player Personas.md': ' The one line that points to the target player was added the same day (S-07).',
         '07-Business/Monetization Plan.md': ' The "Decided so far" line under "Model" was added the same day (S-07).', '07-Business/Legal and Licensing.md': ' The "Researched so far" line under "IP and trademark" was added the same day (S-07).',
         '02-Design/Game Design Document (GDD).md': ' The links to the other notes work.'}
notes = ['02-Design/Game Design Document (GDD).md', '06-Production/Changelog.md', '06-Production/Risk Register.md', '01-Concept/Player Personas.md', '01-Concept/Game Concept Document.md', '01-Concept/Pitch Deck Outline.md',
         '06-Production/Playtest Plan and Log.md', '06-Production/QA Test Plan.md', '06-Production/Release Checklist.md', '04-Presentation/Localization.md', '05-Technical/Performance Budget.md', '05-Technical/Tools and Pipeline.md',
         '07-Business/Budget and Schedule.md', '07-Business/Legal and Licensing.md', '07-Business/Marketing and Store Page.md', '07-Business/Monetization Plan.md', '07-Business/Post-Launch Plan.md']
import re
for p in notes:
    s = rd(p); m = re.search(r'^# .*\n', s, re.M); assert m and s.count('\n# ') == 1, p
    wr(p, s[:m.end()] + '\n' + ban + extra.get(p, '') + '\n' + s[m.end():]); print('ok banner', p)
