"""One-off edit, 2026-12-12 (Terrain and map generation): records scatter and PCG (option 2), changes kept as
current state, and returning players' cached tiles. Usage: python3 scatter_patch.py <vault root>"""
import sys, os, re
V = sys.argv[1]
def rw(rel, f):
    p = os.path.join(V, rel); s = open(p, encoding='utf-8').read(); s2 = f(s); assert s2 != s, rel
    open(p, 'w', encoding='utf-8', newline='').write(s2)

SC = '''## Scatter and PCG

Decided 2026-12-12 by the user, from the chat's suggestions, except where marked.

| Item | Decision |
|---|---|
| Things that matter | **Placed by our own generator:** anything with collision or an effect on play, such as trees that can fall or be felled, rocks in a track's path, overhang rocks, and anything that can be broken or cleared. Part of the map data, rebuilt from the seed under the rules for identical results ("Generator: where the heights are computed") and covered by the tile checksums. Numbered within their tile, so editing a tile renumbers only that tile's |
| Dressing | **PCG, at runtime on players' machines only,** for dressing with no collision (grass, flowers, pebbles, small bushes): never sent, never saved. The server's runtime generation is off (`pcg.RuntimeGeneration.Server.Mode` 0; "Checked in the 5.9 source", row "PCG"). PCG reads our height data and paint layer through a node of our own. This is where the user's preference for PCG over Landmass (2026-12-12) lands: PCG dresses the maps; our generator makes the heights. How the things that matter are drawn (instanced meshes, or PCG spawning them from our list) is open |
| Changes in a game | **Stored and sent as current state, never as a log:** one bit per tree or rock in each changed tile (gone or standing), and the changed tiles of the ground. Joining therefore never costs more than sending the whole map, however long the game has run (the user raised the concern) |
| Returning players | **Each machine keeps the tiles it received last time (the user's idea, 2026-12-12);** the server's tile checksums cover the current state, so a returning player downloads only the tiles that changed since. Nothing is needed beyond the checksums |
| To measure | Tree collision at full map scale on the server; a simple capsule for each tree, and collision only near track and players, are the ways to cut it. A check for the scatter work, not the terrain test |

'''
rw('05-Technical/Terrain.md', lambda s: s.replace('## Lighting\n', SC + '## Lighting\n', 1))

def chk(s):
    m = re.search(r'^\| Floating-point math \|.*$', s, re.M); assert m
    row = ('\n| PCG | On by default, not marked beta. A component generates when loaded, when asked, or at runtime around generation sources (`EPCGComponentGenerationTrigger`). '
           'On a listen or dedicated server, runtime generation runs around every player by default (`pcg.RuntimeGeneration.Server.Mode` = 2; 0 turns it off). '
           'Nothing about replication found in the PCG module\'s public headers, so each machine makes its own. A GPU module (`PCGCompute`) exists. '
           'PCG is compiled with the engine\'s default math (fast math on Windows) | `Plugins/PCG/PCG.uplugin`; `Plugins/PCG/Source/PCG/Public/PCGComponent.h`; `…/Private/RuntimeGen/PCGGenSourceManager.cpp` |')
    return s.replace(m.group(0), m.group(0) + row)
rw('05-Technical/Terrain.md', chk)

def oi(s):
    m = re.search(r'^- PCG for making maps.*$', s, re.M); assert m
    return s.replace(m.group(0), '- PCG and scatter are decided ([[05-Technical/Terrain|Terrain]], "Scatter and PCG"). Left: how the things that matter are drawn, and tree collision at full map scale (with the scatter work).')
rw('06-Production/Working Record/Open Items/Terrain and map generation - Open Items.md', oi)

def td(s):
    line = ('- 2026-12-12: follows this chat\'s line on joining (above). Also decided ([[05-Technical/Terrain|Terrain]], "Scatter and PCG"): the tile checksums cover the trees and rocks that matter as well as the heights; '
            'changes in a game are sent as current state (one bit per tree or rock in a changed tile, changed ground tiles), never as a log; each machine keeps the tiles it received last time, so a returning player downloads only the tiles that changed. '
            'Found by the Terrain and map generation chat.')
    m = re.search(r'(## Found by other chats\n.*?)(\n+)(## |\Z)', s, re.S); assert m
    return s[:m.start()] + m.group(1).rstrip() + '\n' + line + '\n\n' + m.group(3) + s[m.end():]
rw('06-Production/Working Record/Open Items/Technical design - Open Items.md', td)
print('ok')
