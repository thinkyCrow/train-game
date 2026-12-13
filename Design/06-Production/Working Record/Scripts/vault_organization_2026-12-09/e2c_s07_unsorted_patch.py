"""2026-12-09, on the user's word (Working Record/Decisions, rows 39 to 41).
D-03 / D-08: E2c's equipment table and pace targets become links to their homes (E2b, Progression and Economy), after checking
  every figure in them is there. The "what the player does" tables stay.
S-07: engine and platforms moved from Scope and Roadmap to the Technical Design Document; the trademark research moved from the
  Pending Decisions Log to Legal and Licensing (text unchanged, links left behind); the four risks other notes name are logged
  as Risk Register rows (name and link only; scores and owner blank).
Unsorted: emptied, after checking each snippet is in the 2026-12-09 snapshots (and the two status lists' facts in the design notes).
Usage: VAULT=<vault root> python3 e2c_s07_unsorted_patch.py"""
import re
from vo import *
WR = '06-Production/Working Record/'
LU = '02-Design/Systems/Loading, unloading and payment.md'
PE = '02-Design/Progression and Economy.md'

# ---- E2c ----
s = rd(LU); home = s[:s.index('## E2c')]
p = rd(PE); pe = p[p.index('## Industry loading upgrades'):p.index('## The map')]
a = s.index('**Loading equipment**'); b = s.index('**What goes in a car**')
pace_old = s[s.index('**Pace targets.**'):].split('\n')[0]
for block in (s[a:b], pace_old):
    for n in set(re.findall(r'\d[\d,]*(?:\.\d+)?', block)):
        assert n in home or n in pe, n
PEL = '[[02-Design/Progression and Economy\\|Progression and Economy]]'
eq_new = ('**Loading equipment** (linked to where each rule and value lives, 2026-12-09, Audit D-08)\n\n'
          '| Equipment | Where the rule and values are |\n|---|---|\n'
          f'| Platform cranes: tiers, maximum lift per tier, industry points | {PEL}, "Industry loading upgrades" |\n'
          '| Crane timing, sizes, the 5.25 t maximum lift, no wear | E2b above, "Loading model" and "Platform (site) cranes" |\n'
          f'| Steam cranes and pumps | E2b above, "Upgrades are global" and "Steam pumps"; {PEL}, "Industry loading upgrades" |\n'
          '| Tipples, grain chutes, water columns, oil racks and spout counts | E2b above, "Chutes, spouts and racks" |\n\n')
s = s[:a] + eq_new + s[b:]
pace_new = ('**Pace targets.** Loading: [[02-Design/Progression and Economy|Progression and Economy]], "Industry loading upgrades", "Loading yardstick" '
            '(targets and fill times by level). Unloading: E2 above (unloading times). Open cars unload quickest.')
assert s.count(pace_old) == 1; s = s.replace(pace_old, pace_new)
intro_old = '**The sections above, Rolling Stock and Progression and Economy are the authority where they differ.**'
assert s.count(intro_old) == 1
s = s.replace(intro_old, intro_old + ' Equipment values and pace targets are linked to their home, not repeated (2026-12-09, Audit D-08).')
wr(LU, s); print('ok E2c')

# ---- S-07: engine and platforms ----
SR = '06-Production/Scope and Roadmap.md'; TDD = '05-Technical/Technical Design Document.md'
ENG = 'Unreal Engine source build; UE 5 or UE 6 still to choose'
PLAT = 'Windows, Linux and Mac built from the start (priority in that order; Linux covers Steam Deck); cross-play from the start; VR after 1.0'
TL = '[[05-Technical/Technical Design Document\\|Technical Design Document]]'
sub(SR, f'| Engine | {ENG} |', f'| Engine | In {TL}, "Engine and tooling" (moved there 2026-12-09) |')
sub(SR, f'| Platforms | {PLAT} |', f'| Platforms | In {TL}, "Platforms and target specs" (moved there 2026-12-09) |')
sub(TDD, 'Decided so far: [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan" (the Platforms row).',
    f'**Decided (2026-12-04, Roadmap chat; moved here from [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan", 2026-12-09):** {PLAT}')
sub(TDD, 'Decided so far: [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan" (the Engine row).\n\n', '')
sub(TDD, '- Engine / version:\n', f'- Engine / version: {ENG} (decided 2026-12-04, Roadmap chat; moved here from Scope and Roadmap, "Release plan", 2026-12-09)\n')

# ---- S-07: trademark research ----
PD = WR + 'Pending Decisions Log.md'; LL = '07-Business/Legal and Licensing.md'
pd = rd(PD)
i = pd.index('- **Trademarks and copyright (raised 2026-12-05'); j = pd.index('- **For the Freight cars chat (tank-car chat, 2026-12-07)')
moved = pd[i:j].rstrip('\n')
assert moved.count('\n- **') == 1 and '- **Railroad names on tank cars' in moved
pd = pd[:i] + '- **Trademarks and copyright; railroad names on tank cars:** moved, text unchanged, to [[07-Business/Legal and Licensing|Legal and Licensing]], "IP and trademark" (2026-12-09, Audit S-07).\n' + pd[j:]
wr(PD, pd); print('ok Pending log')
sub(LL, 'Researched so far: [[06-Production/Working Record/Pending Decisions Log|Pending Decisions Log]], "Directions from the user (not yet decisions)" (trademarks and copyright; railroad names on cars), and [[06-Production/Working Record/Handoffs/Handoff - Naming and Sumpter Valley dates|Handoff - Naming and Sumpter Valley dates]].',
    'Researched so far (moved here, text unchanged, from the Pending Decisions Log, "Directions from the user (not yet decisions)", 2026-12-09, Audit S-07):\n\n' + moved +
    '\n\nAlso: [[06-Production/Working Record/Handoffs/Handoff - Naming and Sumpter Valley dates|Handoff - Naming and Sumpter Valley dates]].')
sub(LL, 'The "Researched so far" line under "IP and trademark" was added the same day (S-07).',
    'The "Researched so far" part under "IP and trademark" was moved in the same day from the Pending Decisions Log (S-07).')

# ---- S-07: risks ----
RR = '06-Production/Risk Register.md'
OP = '[[01-Concept/One-Pager\\|One-Pager]]'; CL = '[[02-Design/Core Loop\\|Core Loop]]'; P1 = '[[06-Production/Prototype 1 Scope\\|Prototype 1 Scope]]'
sub(RR, 'Risks that other notes say to log here, not yet logged: [[01-Concept/One-Pager|One-Pager]], "Biggest unknown" (two); [[02-Design/Core Loop|Core Loop]], "Why is each loop fun?" (the design risk "too big to drive alone"); [[06-Production/Prototype 1 Scope|Prototype 1 Scope]], "Suggested, not decided" (networked train physics as the riskiest part).',
    'R1 to R4 are the risks other notes said to log here (logged 2026-12-09, Audit S-07). Each source note keeps the risk\'s wording and what it says to do about it; likelihood, impact and owner are not set yet.')
sub(RR, '| R1 | | | | | | | | open |\n| R2 | | | | | | | | open |',
    f'| R1 | Hand-driving feel and readability, cozy to hardcore ({OP}, "Biggest unknown") | design | | | | In the source note | | open |\n'
    f'| R2 | Track laying on diorama terrain: satisfying or fiddly ({OP}, "Biggest unknown") | design | | | | In the source note | | open |\n'
    f'| R3 | A network too big to drive alone ({CL}, "Why is each loop fun?") | design | | | | In the source note | | open |\n'
    f'| R4 | Networked train physics, the riskiest part of Prototype 1 ({P1}, "Suggested, not decided") | tech | | | | In the source note | | open |')
sub(RR, 'The one line that points to risks named in other notes was added the same day (S-07).',
    'Rows R1 to R4, the risks other notes name, were added the same day (S-07).')

# ---- Unsorted ----
U = rd(UNSORTED); k = U.index('\n## From ')
wr(UNSORTED, U[:k].rstrip('\n') + '\n\n**Cleared 2026-12-09** on the user\'s word (Working Record/Decisions, row 41), once each of the 12 snippets was found in the Version History snapshots of 2026-12-09; the facts in the two status lists (from Rolling Stock and Mechanics) are in the design notes. Nothing is waiting here.\n')
print('ok Unsorted')

# ---- records ----
F = WR + 'Folder Guide.md'
sub(F, '| Release plan, platforms, prototype order and the chats not yet started |', '| Release plan, prototype order and the chats not yet started |')
sub(F, '| Prototype 1 scope: what the first build tests and leaves out (2026-12-06) | 06-Production/Prototype 1 Scope.md |',
    '| Prototype 1 scope: what the first build tests and leaves out (2026-12-06) | 06-Production/Prototype 1 Scope.md |\n'
    '| Engine and platforms (moved from Scope and Roadmap 2026-12-09) | 05-Technical/Technical Design Document.md |\n'
    '| Trademark and copyright research (moved from the Pending Decisions Log 2026-12-09) | 07-Business/Legal and Licensing.md |\n'
    '| Risks, scored and tracked | 06-Production/Risk Register.md |')
sub(F, '`systems_index_columns_patch.py`,', '`systems_index_columns_patch.py`, `e2c_s07_unsorted_patch.py`,')
A = AUDIT
sub(A, 'Open: Mechanics E2c still restates the tiers and pace targets (see D-08) |', 'Done 2026-12-09: E2c\'s equipment table and pace targets are links too (D-08, decision 39) |', count=2)
sub(A, '`02-Design/Systems/Loading, unloading and payment.md`) | Open |',
    '`02-Design/Systems/Loading, unloading and payment.md`) | Done 2026-12-09, on the user\'s word (decision 39): links. Every figure in E2c\'s equipment table and pace targets was checked in E2b or Progression and Economy first; the "what the player does" tables stay |')
sub(A, 'Open: which note is the home for each |', 'Done 2026-12-09, on the user\'s word (decision 40): engine and platforms moved to the Technical Design Document, the trademark research to Legal and Licensing, the four risks logged as Risk Register rows; the release path, Early Access and the target player stay where they are, with the pointers |', count=2)
append(WR + 'Decisions.md',
    '| 39 | 2026-12-09 | May E2c, a one-page summary, restate the crane tiers and pace targets (Audit D-03, D-08) | Links | Loading, unloading and payment, E2c: the equipment table and pace targets point to E2b and Progression and Economy (every figure checked there first); the "what the player does" tables stay |\n'
    '| 40 | 2026-12-09 | Home notes for content held elsewhere (Audit S-07) | As suggested: move engine and platforms and the trademark research to their template notes, log the risks; keep the release plan and the target player where they are | Technical Design Document (Platforms, Engine), Scope and Roadmap (two rows now links), Legal and Licensing (two Pending log bullets moved in), Pending Decisions Log (one link line), Risk Register (R1 to R4, scores blank), Folder Guide |\n'
    '| 41 | 2026-12-09 | The text kept in Unsorted | Delete it, as long as it still exists elsewhere | All 12 snippets found in the 2026-12-09 snapshots; the facts in the two status lists found in the design notes. Unsorted emptied. Script e2c_s07_unsorted_patch.py |')
O = WR + 'Open Items/Vault organization - Open Items.md'
sub(O, '- **D-03 and D-08:** whether Mechanics E2c, a one-page summary, may restate the crane tiers.\n', '')
sub(O, ' **S-07:** which note is the home for the engine and platforms, the Early Access and DLC model, the risks, the target player and the trademark research (pointers added).', '')
sub(O, '- **Unsorted:** [[06-Production/Working Record/Unsorted|Unsorted]] holds the text the steps took out of notes. The user decides what to keep, re-home or delete.\n', '')
append('06-Production/Version History/Version History.md', '| 2026-12-09 | Loading, unloading and payment (E2c), Scope and Roadmap, Technical Design Document, Legal and Licensing, Pending Decisions Log, Risk Register, Unsorted; Decisions (rows 39 to 41), Audit, Folder Guide, Vault organization – Open Items | On the user\'s word: E2c\'s equipment table and pace targets now link to their homes (D-08); engine and platforms and the trademark research moved, text unchanged, to their template notes and four risks logged (S-07); Unsorted emptied after each snippet was found in the snapshots. No value or rule changed. Snapshot 2026-12-09 1917 before E2c links, S-07 moves and clearing Unsorted |')
