"""Audit H-01 to H-07 (2026-12-09, agreed by the user): each topic that shares ground with others links to them in its Scope line,
and the eight topics that lacked a boundary sentence get one. Passengers and mail's Scope line is brought up to date on fares (H-02).
Only the Scope line of each topic note changes.
Usage: VAULT=<vault root> python3 h_boundaries_patch.py"""
from vo import *
def T(n): return f'[[06-Production/Working Record/Topics/{n}|{n}]]'
def join(ns): ls = [T(n) for n in ns]; return ls[0] if len(ls) == 1 else ', '.join(ls[:-1]) + ' and ' + ls[-1]
groups = [(['Loading equipment', 'Cargo Mini Game', 'Freight cars and loads'], 'loading rules, unloading, and which goods ride in which cars'),
          (['Economy and growth', 'Production and prices', 'Progression', 'Passengers and mail'], 'delivery XP, machinery and slot counts, passenger slots and fares, repair prices'),
          (['Map and world design', 'Industries', 'Buildings'], 'where industries sit against their layouts, reserved growth spots, depots and offices'),
          (['Presentation and customization', 'Art direction and asset pipeline', 'Audio'], 'parts swaps, weathering, whistles'),
          (['Accessibility, UI and controls', 'Difficulty dial and settings'], 'HUD presets, assists, the wear warnings'),
          (['Legal', 'Business and launch'], 'the Legal and Licensing note, the age rating'),
          (['Technical design', 'Multiplayer', 'Track building and terrain'], 'sync rules, the track data model')]
bound = {
 'Buildings': 'This topic owns the buildings themselves and their prices. Where they sit on the map is with Map and world design; industry buildings and platforms are with Industries; what a depot needs to grow is with Economy and growth.',
 'Presentation and customization': 'This topic owns what players can change and see, whistle choice included. How the assets are built for it is with Art direction and asset pipeline; how the whistle sounds is with Audio.',
 'Art direction and asset pipeline': 'Which options players get (presets, which parts swap, weathering as a feature) is with Presentation and customization.',
 'Audio': 'Which whistle a player may pick is with Presentation and customization.',
 'Difficulty dial and settings': 'This topic sets the preset values and which assists each preset turns on. What each slider means stays with the topic that decided it; how assists and HUD presets are shown is with Accessibility, UI and controls.',
 'Legal': 'The Legal and Licensing note is with this topic; the age rating is with Business and launch.',
 'Business and launch': 'The age rating is with this topic; which real names may appear, and the Legal and Licensing note, are with Legal.',
 'Track building and terrain': 'This topic decides how track is laid and which shapes are allowed. How track is stored and synced (the track data model) is with Technical design.'}
n = 0
for names, subject in groups:
    for name in names:
        p = f'06-Production/Working Record/Topics/{name}.md'
        L = rd(p).split('\n'); idx = [i for i, l in enumerate(L) if l.startswith('**Scope:**')]; assert len(idx) == 1, name
        i = idx[0]; assert 'Shares ground with' not in L[i]
        if name == 'Passengers and mail':
            old = 'The passenger cars themselves, seats and fare tiers were set in Freight cars and loads;'
            assert L[i].count(old) == 1
            L[i] = L[i].replace(old, 'The passenger cars themselves and their seats were set in Freight cars and loads; fare values are in Cargo Values, with Production and prices (since 2026-12-07);')
        add = ''
        if name in bound: add += ' ' + bound[name] + ' (Boundary agreed 2026-12-09.)'
        others = [x for x in names if x != name]
        add += f' Shares ground with {join(others)}: {subject}.'
        L[i] = L[i].rstrip() + add; wr(p, '\n'.join(L)); n += 1; print('ok', name, '+boundary' if name in bound else '')
print(n, 'topic notes')
DEC = '06-Production/Working Record/Decisions.md'
s = rd(DEC).rstrip('\n')
s += "\n| 32 | 2026-12-09 | Topics that share ground (H-01 to H-07) | The user's idea: each such topic links to the others in its Scope line, naming what is shared. With it, the boundary sentences the Vault organization chat suggested, accepted as written, on the eight topics that lacked one; Passengers and mail's line brought up to date on fares | Scope lines of 20 topic notes (links); boundary sentences on Buildings, Presentation and customization, Art direction and asset pipeline, Audio, Difficulty dial and settings, Legal, Business and launch, Track building and terrain; Passengers and mail (fare values are in Cargo Values). Script h_boundaries_patch.py. Settles H-02 to H-07 |\n| 33 | 2026-12-09 | Removing the empty folders and compiled caches (move plan M-09) | Yes, delete them | The empty root Scripts folder, the empty Working Record/Sources/_to_delete and three __pycache__ folders removed. Settles M-09 and S-08 |\n| 34 | 2026-12-09 | The Pending log rows that say decided but still hold a leftover (W-01) | The relevant chats address them | 21 dated lines under \"Found by other chats\" in nine topics' Open Items files; the Pending log unchanged |\n"
wr(DEC, s)
O = '06-Production/Working Record/Open Items/Vault organization - Open Items.md'
sub(O, "- **H-02 to H-07:** the boundary sentences on eight topics. Each one decides which topic owns shared ground.\n", "")
sub('06-Production/Working Record/Folder Guide.md', '`w01_route_leftovers_patch.py`, `structure_d_s_patch.py`', '`w01_route_leftovers_patch.py`, `h_boundaries_patch.py`, `structure_d_s_patch.py`')
V = '06-Production/Version History/Version History.md'
s = rd(V).rstrip('\n')
s += '\n| 2026-12-09 | 20 topic notes (the Scope line only); Decisions (rows 32 to 34), Audit, Vault organization – Open Items, Folder Guide | Audit H-02 to H-07, agreed by the user: each topic that shares ground with others links to them in its Scope line and names what is shared; eight topics gained a boundary sentence; Passengers and mail now says fare values are in Cargo Values. No design note changed. Snapshot 2026-12-09 1640 before topic boundary sentences and links |\n'
wr(V, s)
