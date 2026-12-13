"""One-off edit, 2026-12-12 (Terrain and map generation): records the height data in Terrain, trims the
topic's Open Items, and adds "Found by other chats" lines for Map and world design and Technical design.
Usage: python3 height_data_patch.py <vault root>"""
import sys, os, re
V = sys.argv[1]
def rw(rel, f):
    p = os.path.join(V, rel); s = open(p, encoding='utf-8').read(); s2 = f(s); assert s2 != s, rel
    open(p, 'w', encoding='utf-8', newline='').write(s2)

HD = '''## Height data

The map's own height data, behind the ground-height function ([[05-Technical/Technical Design Document|Technical Design Document]], "Track data model", row "Ground height"). Decided 2026-12-12 by the user, from the chat's suggestions ("to start"), except where marked.

| Item | Decision |
|---|---|
| Grid spacing | **1 m.** 0.5 m would quadruple the data; 2 m is too coarse for the 0.3 m grading allowance ([[02-Design/Systems/Track\\|Track]], D1) and for editing |
| Size | **A whole number of 64 m chunks, plus one point, a side,** so each detail level halves cleanly (64, 32, 16, 8 points across a chunk). For a map of about 4 km that is 4,033 points a side (4.032 km; 16.26 km², above the 16 km² minimum), which is also a standard Landscape size, so a stand-in test map takes the heights without resampling. The map's size is Map and world design's |
| Height values | **16-bit, in whole centimetres above a base height set for each map:** 655.35 m from the lowest point to the highest, about 32 MB for 4,033 points a side. 32-bit would double the memory for nothing, since Chaos's heightfield works in 16-bit anyway ("Checked in the 5.9 source", row "Heightfield triangles and precision"). A Landscape at a Z scale of 128 matches it step for step (row "Landscape's height step") |
| File | **A file of our own split into tiles, one chunk each, each compressed, with a format version; and a small text file describing the map:** size, spacing, base height, the generator's version and seed, checksums. Edits, saves and network updates touch only the tiles that changed. The compression library is open: third-party code needs a permissive licence and enters through one library (Technical Design Document, "Major modules", the habits and the dependency rules) |
| Layers | **Three kinds.** (1) The base map, generator output with its graded pads or a curated map, never changes in play. (2) Layers rebuilt from game data when a game loads, in a fixed order, and not saved: the track's grading, and later track-made cuts, fills and tunnel-portal holes; removing a track piece rebuilds the tiles it touched. (3) Saved layers, only for changes that cannot be rebuilt (later, crash craters), stored as sparse tiles. Rebuilt layers must come out the same on every machine ("Checked in the 5.9 source", row "Floating-point math"; the generator item in Open Items) |
| Paint layer | In the same file, one value per grid point ("Terrain system", row "Ground materials") |
| Which module | *Suggestion, for Technical design, which owns the module list:* `CrowTerrainCore` (the grid, the files, the layers, brushes, undo and the lookup behind the ground-height declaration in `CrowCore`) and `CrowTerrain` (drawing, heightfield collision, the Lumen hand-over, and the Landscape stand-in moved from the Track plugin part). Terrain and Track do not name each other; the game module turns track pieces into terrain edits |

'''
rw('05-Technical/Terrain.md', lambda s: s.replace('## Lighting\n', HD + '## Lighting\n', 1))

def trim(s):
    old = '- The height data: file format, grid spacing and size (waits on map size, Map and world design), the edit layers, and which module holds it (with Technical design).'
    assert s.count(old) == 1
    return s.replace(old, '- The height data is decided ([[05-Technical/Terrain|Terrain]], "Height data"). Left: which module holds it (suggested `CrowTerrainCore` and `CrowTerrain`; Technical design\'s), and the compression library for its tiles.')
rw('06-Production/Working Record/Open Items/Terrain and map generation - Open Items.md', trim)

def add_found(line):
    def f(s):
        m = re.search(r'(## Found by other chats\n.*?)(\n+)(## |\Z)', s, re.S); assert m
        body = m.group(1).rstrip()
        if body.endswith('\n-'): body = body[:-1] + line[2:]   # replace an empty "- " placeholder
        else: body += '\n' + line
        return s[:m.start()] + body + '\n\n' + m.group(3) + s[m.end():]
    return f

MW = ('- 2026-12-12: the in-game map editor (the line above of the same date). The terrain side needs these answered: '
      '(1) where map editing is allowed (a separate editor, sandbox saves only, never in a game where money is at stake?); '
      '(2) solo only, or with others on a server (shared editing means each stroke is sent to the other machines); '
      '(3) what can be edited beyond heights and paint (water, trees, towns, industries); '
      '(4) whether a map that already has track or industries on it can be edited, or only an empty one; '
      '(5) whether the exact curating tools (a height set to a number, a straight line graded at a set percentage) are in the players\' editor or for developers only. '
      'Decided 2026-12-12 in Terrain and map generation: curated maps are hand-edited in this editor ([[05-Technical/Terrain|Terrain]], "Terrain system", row "Curated maps"), so a developer version is needed either way. '
      'Found by the Terrain and map generation chat.')
rw('06-Production/Working Record/Open Items/Map and world design - Open Items.md', add_found(MW))

TD1 = ('- 2026-12-12: Technical Design Document, "Architecture overview" (each engine-free library builds two ways from the same files). '
       'In 5.9 Unreal\'s build tool compiles Windows game, client and server builds with `/fp:fast` by default, and Editor and Program targets (the test program among them) with `/fp:precise`; Linux and Mac use precise math. '
       'So a Core library can give different results on a Windows client and the Linux server, and the test program on Windows would not show it. A module can set its own (`FPSemantics` in its build file). '
       'Suggested, not decided: every Core module sets precise math. Read in the source, not built: [[05-Technical/Terrain|Terrain]], "Checked in the 5.9 source", row "Floating-point math". '
       'Found by the Terrain and map generation chat.')
TD2 = ('- 2026-12-12: Technical Design Document, "Major modules" (follows this chat\'s earlier line on the map\'s height data). '
       'The height data is decided ([[05-Technical/Terrain|Terrain]], "Height data"): a 1 m grid of 16-bit heights in a tiled file of our own, a base map plus layers rebuilt from the track layout and a few saved layers, the paint layer in the same file. '
       'Suggested, not decided: `CrowTerrainCore` (the grid, files, layers, brushes, undo and the lookup behind the ground-height declaration in `CrowCore`) and `CrowTerrain` (drawing, heightfield collision, the Lumen hand-over, and the Landscape stand-in moved from the Track plugin part); Terrain and Track do not name each other, and the game module turns track pieces into terrain edits. '
       'A compression library for the tiles would be third-party code entering through `CrowTerrainCore`. '
       'Found by the Terrain and map generation chat.')
rw('06-Production/Working Record/Open Items/Technical design - Open Items.md', add_found(TD1))
rw('06-Production/Working Record/Open Items/Technical design - Open Items.md', add_found(TD2))
print('ok')
