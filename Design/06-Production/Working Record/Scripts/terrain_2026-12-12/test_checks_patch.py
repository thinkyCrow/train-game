"""One-off edit, 2026-12-12 (Terrain and map generation): records the terrain test's confirmed checks,
curating in the in-game editor, the lookup's diagonal, the ground materials, the distance-field
correction and voxels set aside. Usage: python3 test_checks_patch.py <vault root>"""
import sys, os, re
V = sys.argv[1]
def edit(rel, pairs):
    p = os.path.join(V, rel); s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (rel, old[:60], s.count(old))
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8', newline='').write(s)

# --- Experiment note
E = '06-Production/Experiments/2026-12-12 Runtime terrain.md'
edit(E, [
 ('timebox: 5 working days in all, 2 of them for step 1 (suggested, for the user to confirm)',
  'timebox: 6 working days in all: step 1 2 days (a hard stop), step 2 1.5, step 3 1.5, step 4 1 (confirmed by the user 2026-12-12)'),
 ('**The checks and figures below are a draft by the chat, for the user to confirm before building.**',
  '**The checks, figures and time box were confirmed by the user on 2026-12-12,** with the capture conditions, the second route for 1a, the narrowed 3d and the editing step (step 4) added the same day.'),
 ('and (3) draw a whole 4 × 4 km map at a usable cost?',
  '(3) draw a whole 4 × 4 km map at a usable cost, and (4) follow brush edits fast enough to sculpt by hand?'),
 ('Step 1 comes first because the lighting plan rests on it. If step 1 fails, steps 2 and 3 still run, and the fallback in Terrain, "Lighting", applies.',
  'Step 1 comes first because the lighting plan rests on it, and it stops at the end of its two days whatever its state; what was found is recorded. If step 1 fails, steps 2 to 4 still run, and the fallback in Terrain, "Lighting", applies.\n\n'
  '**Lighting captures (1a to 1f).** The user judges by eye, under fixed conditions: fixed exposure (automatic exposure would even out the differences being judged); the same saved camera spots and sun position for the terrain and the Landscape; captures taken only after Lumen has settled; a short clip, not stills, for 1f. Captures come from a packaged Test build, which has no editor code, like Shipping, but keeps the console and the Global Distance Field view that shows whether the terrain is traced (Shipping has neither: [[05-Technical/Terrain|Terrain]], "Checked in the 5.9 source", row "Test and Shipping builds"); one look in Shipping then confirms the same picture.'),
 ('judged by the user against the same heights on a Landscape, side by side | |',
  'judged by the user against the same heights on a Landscape, side by side. First by handing Lumen the heights (the heightfield hook); if that fails, by a distance field built by our own code for the chunk (Terrain, "Lighting"). Which route worked is recorded | |'),
 ('| 1e. Packaged build | 1a to 1d hold in a packaged Shipping build, not only in the editor | |',
  '| 1e. Packaged build | 1a to 1d hold in a packaged build, not only in the editor: captured in a Test build and confirmed by one look in Shipping ("Lighting captures" above) | |'),
 ('(both must split each grid square the same way). Suggested figure: within 2 cm | |',
  '(both split each grid square on Chaos\'s diagonal: Terrain, "Terrain system", row "Between grid points"). Within 2 cm (the user, 2026-12-12); expected well under 1 cm. Sampled on steep ground, on both triangles of a square and across chunk borders; the worst is recorded | |'),
 ('| 3d. Which way of drawing | The candidates that build on 5.9 (RealtimeMeshComponent, Static Meshes built at runtime, Dynamic Mesh) compared on 3a to 3c; one is recommended | |',
  '| 3d. Which way of drawing | RealtimeMeshComponent (half a day at most to get it building on 5.9) and Static Meshes built at runtime, compared on 3a to 3c and on updating part of a chunk (for step 4); Dynamic Mesh only if both fail. One is recommended | |\n'
  '| 4a. A brush stroke | A raise brush dragged across a chunk border: the drawn ground follows every frame, with no cracks, on the way of drawing chosen in 3d | |\n'
  '| 4b. Collision during a stroke | Time for collision to follow, during the stroke and after it ends; recorded. In single player the local server and the client share one machine, so both costs land on it | |\n'
  '| 4c. Lighting during a stroke | Time for the lighting to follow; recorded as a clip | |\n'
  '| 4d. Undo | Undoing the stroke gives back exactly the heights from before it (checksums compared) | |'),
 ('The same heights imported into a Landscape beside it as the reference.',
  'The same heights imported into a Landscape beside it as the reference. If the heightfield hook fails, the same component hands Lumen a distance field built by our own code instead.'),
 ('- **A simple material**',
  '- **Step 4:** a raise brush and undo on the height array (a copy of each tile is kept before the stroke first touches it), with drawing, collision and the Lumen hand-over rebuilt for the region touched.\n- **A simple material**'),
 ('terrain materials beyond the simple blend, streaming,',
  'terrain materials beyond the simple blend, the paint layer and any paint brush, streaming,'),
])

# --- Prototype Log row
edit('06-Production/Prototype Log.md', [
 ('carry players and wreck bodies on a dedicated server, and draw a whole 4 × 4 km map?',
  'carry players and wreck bodies on a dedicated server, draw a whole 4 × 4 km map, and follow brush edits fast enough to sculpt by hand?'),
])

# --- Terrain design note
T = '05-Technical/Terrain.md'
edit(T, [
 ('| Curated maps | Generator output saved as finished files and edited by hand (decided with the row above). How the hand editing is done is open |',
  '| Curated maps | Generator output saved as finished files and edited by hand (decided with the row above). **The hand editing is done in the in-game map editor (decided 2026-12-12, the user, from the chat\'s suggestion),** not by taking maps through Unreal\'s Landscape editor and back: it cuts out the conversion work and the round trip. For curating, the editor needs exact tools: a height set to a number, a straight line graded at a set percentage, the grade shown (suggestion). Whether players get the editor, and where map editing is allowed against the pillars\' terraforming row, is Map and world design\'s |'),
 ('| Landscape as a stand-in |',
  '| Between grid points | **The height data\'s lookup splits each grid square into two triangles along the diagonal from point (x, y) to point (x + 1, y + 1), the one Chaos\'s heightfield always uses (decided 2026-12-12, the user, from the chat\'s suggestion),** so the ground-height function and the collision agree between grid points, not only at them. The drawn mesh splits its nearest detail level the same way. Checked by the terrain test (2c, 3b) |\n'
  '| Ground materials | **Slope and height decide most of the ground (the user\'s idea, 2026-12-12):** gentle ground stays grassy and steep ground turns to rock. **A paint layer adds the dressing the rules cannot know (decided 2026-12-12, the user),** such as roads, fields, town and industry yards and riverbanks, written by the generator. One material blends both. The ground cannot be vertical or overhang, so cliff faces come from rock models placed on steep slopes (suggestion). A paint brush in the editor is not decided |\n'
  '| Landscape as a stand-in |'),
 ('since such a mesh has no distance field',
  'since the engine gives such a mesh no distance field'),
 ('| If the hand-over fails the test | Machines on software tracing',
  '| If the hand-over fails the test | **First, a distance field built by our own code for each chunk is tried instead (the user, 2026-12-12),** in the terrain test: the engine builds distance fields only in the editor, but a component can hand Lumen one it builds itself ("Checked in the 5.9 source", row "Distance fields"). If that fails too, machines on software tracing'),
])
p = os.path.join(V, T); s = open(p, encoding='utf-8').read()
old = re.search(r'^\| Distance fields \|.*$', s, re.M).group(0)
s = s.replace(old,
 '| Distance fields | The engine\'s builder of a mesh\'s distance field is editor-only (the async queue\'s build and the generator it calls are inside `WITH_EDITOR`), so the engine gives no mesh made in a shipped game a distance field. **Corrected 2026-12-12:** the scene proxy\'s hook that hands Lumen a distance field (`GetDistanceFieldAtlasData`) and the class that holds the data (`FDistanceFieldVolumeData`) are outside `WITH_EDITOR`, so a component of our own can build the field with its own code and hand it over (the user saw Voxel Plugin 2 do this in a video). Read only; not built or run | `Source/Runtime/Engine/Private/DistanceFieldAtlas.cpp`; `Source/Runtime/Engine/Public/PrimitiveSceneProxy.h`; `Source/Runtime/Engine/Public/DistanceFieldAtlas.h` |\n'
 '| Heightfield triangles and precision | Chaos splits every grid square along the diagonal from point (x, y) to point (x + 1, y + 1) (`GetTransformedTriangle`, `VisitTriangles`). Built from 16-bit heights, it rescales each heightfield to its own lowest-to-highest range over 65,535 steps and rounds down, so it differs from our data by less than one such step: about 0.15 cm for a chunk with 100 m between its lowest and highest points | `Source/Runtime/Experimental/Chaos/Public/Chaos/HeightField.h`; `Source/Runtime/Experimental/Chaos/Private/Chaos/HeightField.cpp` (`BuildGeomData`) |\n'
 '| Landscape\'s height step | Landscape stores (value − 32,768) × 1/128 × its Z scale in centimetres: 0.78 cm a step and 512 m of range at the default scale of 100 | `Source/Runtime/Landscape/Public/LandscapeDataAccess.h` |\n'
 '| Test and Shipping builds | Neither has editor code. Shipping has no console unless `ALLOW_CONSOLE_IN_SHIPPING` is set, and the Global Distance Field view is fixed off in Shipping; Test keeps both | `Source/Runtime/Core/Public/Misc/Build.h`; `Source/Runtime/Engine/Public/ShowFlagsValues.inl` |\n'
 '| Floating-point math | Unreal\'s build tool compiles Windows game, client and server builds with `/fp:fast` by default (MSVC), and Editor and Program targets (the test program among them) with `/fp:precise`; Linux and Mac (Clang) default to precise math with `-ffp-contract=off`. A module can choose its own (`FPSemantics` in its build file). So the same engine-free code can give different results on a Windows client and the Linux server, and tests on Windows would not show it. Matters for anything that must come out the same on every machine, such as the generator | `Source/Programs/UnrealBuildTool/Platform/Windows/VCToolChain.cs`; `…/Platform/Clang/ClangToolChain.cs`; `…/Configuration/Rules/TargetRules.cs` |')
s = s.replace('In the engine. No distance field either ("Checked in the 5.9 source", row "Distance fields")',
              'In the engine. No distance field from the engine either ("Checked in the 5.9 source", row "Distance fields")', 1)
old = '| Voxel Plugin 2 | Yes | Yes | Digs freely | A beta for 5.6 and 5.7. Voxels allow overhangs, which the one-height ground does not. Out |'
assert s.count(old) == 1
s = s.replace(old, '| Voxel Plugin 2 | Yes | Yes | Digs freely | A beta for 5.6 and 5.7. Voxels allow overhangs, which the one-height ground does not. Out. **Full voxel terrain looked at again and not pursued (the user, 2026-12-12):** the user saw it build distance fields at runtime, but its releases target 5.6 and 5.7 and the project stays on 5.9; the older Voxel Plugin is not kept up for current engines; a voxel terrain of our own would be a lot of work |')
old = '- **Materials:** the generator also writes a paint texture, and one material blends it with slope and height.'
assert s.count(old) == 1
s = s.replace(old, '- **Materials:** decided ("Terrain system", row "Ground materials").\n'
 '- **Voxel patches, later, if wanted:** where blasting or a tunnel must leave a shape a height grid cannot hold (an overhang, a bored portal), that region could become a small voxel patch and be carved, while the rest of the map stays the height-grid terrain. Crash craters need no voxels: they are lower heights. A fit for tunnels after 1.0, still much work: meshing the patch, joining it to the ground around it, its own collision and distance field, saving and syncing it.')
open(p, 'w', encoding='utf-8', newline='').write(s)

# --- Open Items
O = '06-Production/Working Record/Open Items/Terrain and map generation - Open Items.md'
p = os.path.join(V, O); s = open(p, encoding='utf-8').read()
s = s.replace('Its checks and time box are a draft for the user to confirm.',
              'Its checks, figures and time box were confirmed by the user on 2026-12-12, with an editing step (step 4) added.', 1)
m = re.search(r"For this topic: what the terrain has to provide for it.*?measure the first of it\.", s)
assert m
s = s.replace(m.group(0), 'For this topic: brush edits to the height data, undo, and speed enough to sculpt by hand (step 4 of the terrain test measures it). Decided 2026-12-12: curated maps are hand-edited in this editor ([[05-Technical/Terrain|Terrain]], row "Curated maps"), so a developer version is needed even if players never get it; it needs exact tools for curating (suggestion).')
m = re.search(r'^- How a saved map is edited by hand.*\n', s, re.M); assert m
s = s.replace(m.group(0), '')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
