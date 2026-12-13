"""Move plan M-15 (Audit S-01, D-07): split 02-Design/Mechanics.md into system notes in 02-Design/Systems/, text unchanged.
Mechanics stays as the hub: its intro, the Terms, a table of section letter to system note, and "Open questions".
Checks that every line of every section lands in exactly one system note.
Usage: VAULT=<vault root> python3 m15_split_mechanics.py"""
import re, collections
from vo import *
M = '02-Design/Mechanics.md'
plan = [('Driving controls', ['A1']), ('Braking', ['A1b']), ('Train simulation, wheel slip and sanding', ['A1d', 'A1e', 'A1c']), ('Derailments and rerailing', ['A1f', 'C2', 'C3']),
        ('Firebox, steam and water', ['A2', 'A2b', 'A3', 'A5']), ('Fuel and water supply', ['A4']), ('On foot and god mode', ['B1']), ('Component maintenance', ['C1']),
        ('Weather', ['C1b']), ('Random events', ['C1c']), ('Track', ['D1']), ('Engine houses and buildings', ['D2', 'D2b']), ('Buying engines and rolling stock', ['D3']),
        ('Industries', ['E1']), ('Loading, unloading and payment', ['E2', 'E2b', 'E2c']), ('Cargo damage and loss', ['E3']), ('Passengers', ['E4'])]
L = rd(M).split('\n')
iA = L.index('## A. Running the engine'); iQ = L.index('## Open questions')
head, body, tail = L[:iA], L[iA:iQ], L[iQ:]
groups = []; secs = collections.OrderedDict(); cur = None; stray = []
for ln in body:
    if ln.startswith('## '): groups.append(ln[3:]); cur = None
    elif ln.startswith('### '):
        code = ln[4:].split('.')[0]; assert code not in secs; cur = code; secs[code] = {'title': ln[4:], 'group': groups[-1], 'lines': []}
    elif cur: secs[cur]['lines'].append(ln)
    else: stray.append(ln)
assert all(s.strip() in ('', '---') for s in stray), stray
for c, s in secs.items():
    while s['lines'] and s['lines'][-1].strip() in ('', '---'): s['lines'].pop()
used = [c for _, cs in plan for c in cs]; assert sorted(used) == sorted(secs), (set(secs) ^ set(used))
# the calendar leaves Weather (Audit S-01; the Calendar topic's Scope line covers the starting season and the calendar)
cal = [l for l in secs['C1b']['lines'] if l.startswith('- **Starting season (decided 2026-11-29):**') or l.startswith('- **In-game calendar (decided 2026-11-29; flavor):**')]
assert len(cal) == 2
k = secs['C1b']['lines'].index(cal[0]); assert secs['C1b']['lines'][k + 1] == cal[1]
secs['C1b']['lines'][k:k + 2] = ['- **Starting season and the in-game calendar:** moved to [[02-Design/Systems/Calendar|Calendar]] on 2026-12-09, text unchanged.']
FM = '---\ntype: system\nstatus: draft\nstage: prototype\nsolo-essential: true\ntags: [gdd/design, gdd/system, gdd/mechanics]\ncreated: 2026-12-09\n---\n\n'
def codes(cs): return cs[0] if len(cs) == 1 else ', '.join(cs[:-1]) + ' and ' + cs[-1]
out_lines = []
for name, cs in plan:
    s = FM + f'# {name}\n\nListed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section{"s" if len(cs) > 1 else ""} {codes(cs)}), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, {cs[0]}" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.\n'
    for c in cs:
        s += f'\n## {secs[c]["title"]}\n' + '\n'.join(secs[c]['lines']) + '\n'; out_lines += secs[c]['lines']
    wr(f'02-Design/Systems/{name}.md', s); print('wrote', name, cs, len(s))
wr('02-Design/Systems/Calendar.md', FM.replace('gdd/mechanics', 'gdd/mechanics, gdd/calendar') + '# Calendar\n\nListed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]], section C1b (Weather), on 2026-12-09, text unchanged: the calendar did not belong under Weather (Audit, S-01), and the [[06-Production/Working Record/Topics/Calendar|Calendar]] topic owns the starting season and the calendar. Sections marked **decided** are settled.\n\n## Starting season and in-game calendar (from Mechanics C1b)\n' + '\n'.join(cal) + '\n')
out_lines += cal
# every line of every section is in exactly one system note
orig = collections.Counter(l for l in body if l.strip() and l.strip() != '---' and not l.startswith('## ') and not l.startswith('### '))
new = collections.Counter(l for l in out_lines if l.strip() and not l.startswith('- **Starting season and the in-game calendar:** moved'))
assert orig == new, ((orig - new), (new - orig))
print('checked:', sum(orig.values()), 'lines moved, none lost or doubled')
# the hub
order = ['A1', 'A1b', 'A1c', 'A1d', 'A1e', 'A1f', 'A2', 'A2b', 'A3', 'A4', 'A5', 'B1', 'C1', 'C1b', 'C1c', 'C2', 'C3', 'D1', 'D2', 'D2b', 'D3', 'E1', 'E2', 'E2b', 'E2c', 'E3', 'E4']
assert sorted(order) == sorted(secs)
where = {c: n for n, cs in plan for c in cs}
hub = head[:]
i = next(k for k, l in enumerate(hub) if l.startswith('Rules the player can learn.'))
hub[i] += '\n\n**Split into system notes on 2026-12-09** (Audit, move plan M-15): every section below now lives, text unchanged, in a note in `02-Design/Systems/`, listed in the Systems Index. This note is the hub. A reference such as "Mechanics, E2b" means the section with that letter; the table says which note holds it.'
hub += ['## Sections and where they are now', '', '| Section | Title | System note |', '|---|---|---|']
g = None
for c in order:
    if secs[c]['group'] != g: g = secs[c]['group']; hub.append(f'| **{g}** | | |')
    extra = '; the starting season and the in-game calendar are in [[02-Design/Systems/Calendar\\|Calendar]]' if c == 'C1b' else ''
    hub.append(f'| {c} | {secs[c]["title"].split(". ", 1)[1]} | [[02-Design/Systems/{where[c]}\\|{where[c]}]]{extra} |')
hub += ['', '---', '']
# "Open questions": the two rows that only say "decided" leave (Audit S-01)
dec = [l for l in tail if l.rstrip().endswith('| decided |')]
assert len(dec) == 2, dec
tail = [l for l in tail if l not in dec]
wr(M, '\n'.join(hub + tail))
unsorted('Mechanics, "Open questions"', 'S-01: rows marked decided; the decisions are in section A1c and in Progression and Economy', '\n'.join(dec))
print('hub written:', len(hub) + len(tail), 'lines')
