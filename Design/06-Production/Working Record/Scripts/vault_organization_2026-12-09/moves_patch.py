"""Move plan section 2 and M-22 (Audit, "Move plan, 2026-12-09"): M-08 to M-12 and the handoff frontmatter.
Moves files, updates the links and paths that point at them. No other text changes.
Usage: VAULT=<vault root> python3 moves_patch.py"""
import os, re, glob
from vo import *
WR = '06-Production/Working Record/'
def mv(a, b):
    A, B = os.path.join(ROOT, a), os.path.join(ROOT, b)
    assert os.path.exists(A) and not os.path.exists(B), (a, b)
    os.makedirs(os.path.dirname(B), exist_ok=True); os.rename(A, B); print('moved', a, '->', b)
def live_notes():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT).replace(os.sep, '/')
        if rel == '.': dns[:] = [d for d in dns if d not in ('Sources', '.obsidian', '.copilot', 'copilot', '.claude', 'Archive', 'Scripts')]
        if rel in ('06-Production/Version History', WR + 'Archive', WR + 'Scripts', WR + 'Sources'): dns[:] = []; continue
        for f in fns:
            if f.endswith('.md') and (rel + '/' + f) != WR + 'Audit.md': out.append((rel + '/' + f).lstrip('./'))
    return out
def sub_all(old, new):
    n = 0
    for p in live_notes():
        s = rd(p)
        if old in s: wr(p, s.replace(old, new)); n += 1; print('   ', p, s.count(old))
    print(f'{old!r} -> {new!r}: {n} notes')

# M-08
mv('Templates/Decision.md', 'Archive/Templates/Decision.md')
mv('Templates/Level.md', 'Archive/Templates/Level.md')
sub('00-Index/Conventions.md', "`Templates/Decision` and `Templates/Level` are stock templates that do not fit this game. Do not start notes from them; the move plan retires them. Decisions go in the Decision Log's CSV files (Working Rules).",
    "The stock Decision and Level templates do not fit this game. They were retired to `Archive/Templates/` on 2026-12-09 (move plan, M-08); do not start notes from them. Decisions go in the Decision Log's CSV files (Working Rules).")
# M-09
for f in ('burnham_reefer_patch.py', 'car_eligibility_patch.py', 'passenger_cars_patch.py'):
    mv('Scripts/' + f, WR + 'Scripts/' + f)
# M-10
new = WR + 'Archive/Handoff Checklist - superseded 2026-12-02.md'
mv(WR + 'Handoff Checklist.md', new)
sub(new, 'type: working-record\nstatus: active\n', 'type: archive\nstatus: superseded\n')
sub(new, 'tags: [gdd/production, gdd/working-record]', 'tags: [gdd/production, gdd/working-record, gdd/archive]')
# M-11
for n in ('Recipe Rework Draft', 'Load Counts Draft', 'Sourcing Review Notes', 'Hauling Benchmarks - recalculated draft'):
    mv(WR + n + '.md', WR + 'Drafts/' + n + '.md')
    sub_all('Working Record/' + n, 'Working Record/Drafts/' + n)
sub('03-Content/Rolling Stock.md', 'Source log: `06-Production/Working Record/Pending Decisions Log.md` and `Load Counts Draft.md`;', 'Source log: `06-Production/Working Record/Pending Decisions Log.md` and `06-Production/Working Record/Drafts/Load Counts Draft.md`;')
# M-12 and M-22
H = WR + 'Handoffs/'
ren = [('Brainstorm Handoff - Updates for Existing Chats', 'Handoff - Brainstorm updates for existing chats'),
       ('Market Research - Brainstorm Handoff', 'Handoff - Market research and brainstorm mailbox'),
       ('Production and Prices Handoff - Updates for Other Chats', 'Handoff - Production and prices updates for other chats'),
       ('Technical Handoff - From Market Research', 'Handoff - Market research for Technical design')]
for a, b in ren:
    mv(H + a + '.md', H + b + '.md')
    sub_all(f'[[{H}{a}|{a}]]', f'[[{H}{b}|{b}]]')
    sub_all(f'[[{H}{a}\\|{a}]]', f'[[{H}{b}\\|{b}]]')
    sub_all(f'Handoffs/{a}', f'Handoffs/{b}')
ff = {'Handoff - Brainstorm updates for existing chats': ('Game design brainstorm', 'Operation and physics, Progression, Production and prices, Freight cars and loads, Roadmap, Market research, Legal'),
      'Handoff - Market research and brainstorm mailbox': ('Market research', 'Game design brainstorm'),
      'Handoff - Production and prices updates for other chats': ('Production and prices', 'Map and world design, Freight cars and loads, Economy and growth, Difficulty dial and settings, Passengers and mail, Loading equipment, Engines and tenders, Progression'),
      'Handoff - Market research for Technical design': ('Market research', 'Technical design'),
      'Handoff - Naming and Sumpter Valley dates': ('Legal', 'Engines and tenders, Tank cars and liquids, Freight cars and loads'),
      'Handoff - Technical design (prototype 1)': ('Roadmap', 'Technical design'),
      'Handoff - Unloading cranes': ('Freight cars and loads', 'Loading equipment'),
      'Handoff - Wear and Damage': ('Operation and physics', 'Wear and damage')}
assert sorted(ff) == sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(ROOT, H, '*.md')))
for n, (fr, to) in ff.items():
    sub(H + n + '.md', 'solo-essential: true\ntags:', f'solo-essential: true\nfrom: {fr}\nfor: {to}\ntags:')
