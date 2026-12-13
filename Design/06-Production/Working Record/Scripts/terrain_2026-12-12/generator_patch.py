"""One-off edit, 2026-12-12 (Terrain and map generation): records where the generator computes its heights
(option C and the rules for identical results) and the slope-aware detail check in the terrain test.
Usage: python3 generator_patch.py <vault root>"""
import sys, os, re
V = sys.argv[1]
def rw(rel, f):
    p = os.path.join(V, rel); s = open(p, encoding='utf-8').read(); s2 = f(s); assert s2 != s, rel
    open(p, 'w', encoding='utf-8', newline='').write(s2)

GEN = '''## Generator: where the heights are computed

Decided 2026-12-12 by the user, from the chat's suggestions. The generator's rules (what goes on a map and where) are Map and world design's.

| Item | Decision |
|---|---|
| Same map on every machine | **Each machine rebuilds a generated map from its seed and settings, and the server checks the result.** The server sends a checksum for each tile (about 32 KB for 3,969 tiles); a client downloads only the tiles whose checksums differ, so a slip in one platform's math is caught and repaired. A map changed in the editor travels as its seed plus the tiles that differ from what the seed generates. Each machine keeps a copy on disk, matched by checksum, so a second visit generates nothing. Curated maps ship with the game; Workshop maps come from Steam's servers, not the host. Why: the host's upload is the limit, and a map sent to a joining player adds to the traffic for players already connected (the user). Rejected: every machine generating with no check (a mismatch would go unnoticed); the server sending whole maps |
| Rules for identical results | (1) Precise math for the generator's module (`FPSemantics` in its build file; "Checked in the 5.9 source", row "Floating-point math"). (2) No maths library functions such as sine or exponent: noise and random numbers come from integer hashing, and curves are written with plain arithmetic. (3) A fixed split of work across threads, and nothing on the graphics card. (4) A seed always travels with the generator's version. (5) A checksum test in the real game build on Windows, Linux and Mac, not only in the test program, whose math settings differ. Also: a separate random stream for each step of the generator (terrain, rivers, towns, scatter), so changing one step's rules does not reshuffle the others. The rebuilt layers ("Height data", row "Layers") follow the same rules |
| Where the code runs | **Engine-free code, like the solver,** with the generic machinery (noise, erosion, rivers, pad grading, placement) as a library of its own and this game's rules as data in the base pack where possible. The module's name and place, and sending tiles to joining players, are Technical design's. Generation time on the slowest target (the Steam Deck) is a figure to measure once the generator exists |
| Prototype 1 | Not needed: its map is a Landscape stand-in (the user, 2026-12-12) |

'''
rw('05-Technical/Terrain.md', lambda s: s.replace('## Lighting\n', GEN + '## Lighting\n', 1))

def oi(s):
    m = re.search(r'^- Where the generator computes its heights.*$', s, re.M); assert m
    return s.replace(m.group(0), '- Where the generator computes its heights is decided ([[05-Technical/Terrain|Terrain]], "Generator: where the heights are computed"). The generator\'s rules are Map and world design\'s; its module, and sending tiles to joining players, are Technical design\'s.')
rw('06-Production/Working Record/Open Items/Terrain and map generation - Open Items.md', oi)

def ex(s):
    m = re.search(r'^\| 4a\. ', s, re.M); assert m
    row = ('| 3e. Slope-aware detail levels | Tried on a small area: steep chunks keep their full detail longer than flat ones at the same distance. Recorded: '
           'whether it saves triangles without visible popping, and whether it is worth building (the user, 2026-12-12: a small test, to see if it is viable) | |\n')
    return s[:m.start()] + row + s[m.start():]
rw('06-Production/Experiments/2026-12-12 Runtime terrain.md', ex)

def td(s):
    line = ('- 2026-12-12: [[05-Technical/Networking|Networking]], "Sessions and matchmaking" (joining), and Technical Design Document, "Major modules". '
            'Decided in Terrain and map generation ([[05-Technical/Terrain|Terrain]], "Generator: where the heights are computed"): each machine rebuilds a generated map from its seed, '
            'the server sends a checksum for each terrain tile and a joining client downloads only the tiles that differ; edited maps travel as seed plus changed tiles. '
            'Joining needs that step, and the generator needs a module (engine-free, precise math). Found by the Terrain and map generation chat.')
    m = re.search(r'(## Found by other chats\n.*?)(\n+)(## |\Z)', s, re.S); assert m
    return s[:m.start()] + m.group(1).rstrip() + '\n' + line + '\n\n' + m.group(3) + s[m.end():]
rw('06-Production/Working Record/Open Items/Technical design - Open Items.md', td)
print('ok')
