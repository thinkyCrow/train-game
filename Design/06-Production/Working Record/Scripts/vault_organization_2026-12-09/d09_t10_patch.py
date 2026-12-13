"""2026-12-09, on the user's word (Working Record/Decisions, rows 36 and 37).
D-09: the market research mailbox's Request 3 and Request 8 were line for line the same as Payment and Track Laying Research.
They become links to it, after the script checks again that every line is there. The gap list was compared and is not a copy.
T-10: the Art Bible's "Characters" section is kept for now, for the player's on-foot character. No note text changes for it.
Usage: VAULT=<vault root> python3 d09_t10_patch.py"""
from vo import *
WR = '06-Production/Working Record/'
MB = WR + 'Handoffs/Handoff - Market research and brainstorm mailbox.md'
RN = '01-Concept/Payment and Track Laying Research.md'
LINK = '[[01-Concept/Payment and Track Laying Research|Payment and Track Laying Research]]'

def body(s, head, nxt):
    i = s.index(head); i = s.index('\n', i) + 1
    return s[i:s.index(nxt, i)]

h, r = rd(MB), rd(RN)
H3, H8, H5 = '### Request 3: how tycoon games pay by distance and delivery time (answered 2026-12-05)', '### Request 8: how each rival lays track (answered 2026-12-05)', '## 5. Answers for brainstorm ideas 12'
b3, b8 = body(h, H3, H8), body(h, H8, H5)
rl = set(l.strip() for l in r.splitlines() if l.strip())
for name, b in (('Request 3', b3), ('Request 8', b8)):
    lines = [l.strip() for l in b.splitlines() if l.strip()]
    missing = [l for l in lines if l not in rl]
    assert not missing, (name, missing)
    print(name, len(lines), 'lines, all in the research note')
new3 = f'\nIn {LINK}, "How tycoon games pay by distance and delivery time": the table and the lessons, word for word (cut to this link 2026-12-09, Audit D-09).\n\n'
new8 = f'\nIn {LINK}, "How each rival lays track": the table and the lessons, word for word (cut to this link 2026-12-09, Audit D-09).\n\n'
h = h.replace(H3 + '\n' + b3, H3 + '\n' + new3, 1).replace(H8 + '\n' + b8, H8 + '\n' + new8, 1)
assert h.count('Audit D-09') == 2
wr(MB, h); print('ok', MB)

A = AUDIT
GAP = ('Feature Comparison, "Gaps against the rivals", holds one status line per gap and the handoff\'s section 3 the walk-through notes behind them; '
       'they share the user\'s stated aims but neither is a copy of the other, so both are kept')
sub(A, '| Open: see D-09 in "Found while carrying out the plan" |',
    f'| Done 2026-12-09 (D-09, decision 36): the handoff\'s Request 3 and Request 8 are links to the research note. {GAP} |', count=2)
sub(A, 'To decide: keep it for the player character, or remove it | Open |',
    'To decide: keep it for the player character, or remove it | Done 2026-12-09, on the user\'s word (decision 37): kept for now, for the player\'s on-foot character |')
sub(A, 'was not compared | Open |',
    f'was not compared | Done 2026-12-09, on the user\'s word (decision 36): the two handoff sections cut to links, after checking again that every line is in the research note. Gap list compared: {GAP} |')
sub(A, 'T-04 done except the Art Bible (T-10);', 'T-04 done; the Art Bible\'s "Characters" kept for now (T-10, decision 37);')

DEC = WR + 'Decisions.md'
append(DEC, '| 36 | 2026-12-09 | The research tables in both the market research mailbox and the research note (Audit D-04, D-09) | Cut the handoff sections to links | Handoff - Market research and brainstorm mailbox: Request 3 and Request 8 each a link to Payment and Track Laying Research (every line checked there first). The gap list in Feature Comparison and the handoff\'s section 3 compared: not a copy, both kept. Script d09_t10_patch.py |\n'
            '| 37 | 2026-12-09 | The Art Bible\'s "Characters" section, stock text or the player character (Audit T-10) | Keep it for now | No note changed |')

O = WR + 'Open Items/Vault organization - Open Items.md'
sub(O, ' **D-04 and D-09:** the research tables kept in both the handoff and the research note.', '')
sub(O, ' **T-10:** the Art Bible\'s "Characters" section.', '')

F = WR + 'Folder Guide.md'
sub(F, '`mirrors_removed_patch.py`,', '`mirrors_removed_patch.py`, `d09_t10_patch.py`,')

V = '06-Production/Version History/Version History.md'
append(V, '| 2026-12-09 | Handoff - Market research and brainstorm mailbox; Decisions (rows 36, 37), Audit, Vault organization – Open Items, Folder Guide | On the user\'s word: Audit D-04 and D-09, the handoff\'s Request 3 and Request 8 cut to links to Payment and Track Laying Research (every line checked there first); the gap list compared, not a copy, both kept. T-10: the Art Bible\'s "Characters" kept for now, no note changed. No design text changed. Snapshot 2026-12-09 1909 before D-09 links and T-10 |')
