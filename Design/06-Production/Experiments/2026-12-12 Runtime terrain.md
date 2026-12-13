---
type: experiment
status: planned
stage: prototype
solo-essential: true
build: not built yet (Unreal Engine 5.9.0 from source; its own plugin and test level, apart from Prototype 1's files)
timebox: 6 working days in all: step 1 2 days (a hard stop), step 2 1.5, step 3 1.5, step 4 1 (confirmed by the user 2026-12-12)
tags: [gdd/production, gdd/prototype]
created: 2026-12-12
---

# Runtime terrain

Planned 2026-12-12 by the Terrain and map generation chat; not built. It is not needed for Prototype 1, whose test terrain stays on Landscape, so it waits until the Unreal project is free (the user, 2026-12-12: plan first). What it tests and why: [[05-Technical/Terrain|Terrain]], "Lighting" and "Runtime options looked at". Its row is in the [[06-Production/Prototype Log|Prototype Log]].

**The checks, figures and time box were confirmed by the user on 2026-12-12,** with the capture conditions, the second route for 1a, the narrowed 3d and the editing step (step 4) added the same day. Where a figure waits on the minimum spec (open, with Technical design), the result is recorded without a pass mark.

## Question

Can a terrain mesh of our own, built in a shipped game from the map's height data, (1) be lit by Lumen without hardware ray tracing, (2) carry walking players and wreck bodies on a dedicated server, (3) draw a whole 4 × 4 km map at a usable cost, and (4) follow brush edits fast enough to sculpt by hand?

## Passes when

Step 1 comes first because the lighting plan rests on it, and it stops at the end of its two days whatever its state; what was found is recorded. If step 1 fails, steps 2 to 4 still run, and the fallback in Terrain, "Lighting", applies.

**Lighting captures (1a to 1f).** The user judges by eye, under fixed conditions: fixed exposure (automatic exposure would even out the differences being judged); the same saved camera spots and sun position for the terrain and the Landscape; captures taken only after Lumen has settled; a short clip, not stills, for 1f. Captures come from a packaged Test build, which has no editor code, like Shipping, but keeps the console and the Global Distance Field view that shows whether the terrain is traced (Shipping has neither: [[05-Technical/Terrain|Terrain]], "Checked in the 5.9 source", row "Test and Shipping builds"); one look in Shipping then confirms the same picture.

| Check | Passes when | Result |
|---|---|---|
| 1a. Software tracing sees the terrain | With Lumen on software tracing, a hill shades the valley behind it from the sky and sunlit ground bounces light onto a white wall, judged by the user against the same heights on a Landscape, side by side. First by handing Lumen the heights (the heightfield hook); if that fails, by a distance field built by our own code for the chunk (Terrain, "Lighting"). Which route worked is recorded | |
| 1b. Lumen Lite | The same view on the medium setting (Lumen Lite) holds up against the Landscape | |
| 1c. Hardware ray tracing | The terrain is in the ray tracing scene and the view matches the Landscape | |
| 1d. Lumen off | The same view is acceptable as the floor (the user judges) | |
| 1e. Packaged build | 1a to 1d hold in a packaged build, not only in the editor: captured in a Test build and confirmed by one look in Shipping ("Lighting captures" above) | |
| 1f. A change in the ground | After a region's heights change (a 3 m cut across a slope), the lighting follows; the delay is recorded | |
| 2a. Walking | On a packaged dedicated server with one client, a character walks and runs across chunk borders and steep ground without snagging or falling through | |
| 2b. A wreck body | A body the size and weight of a loaded car, dropped and thrown at speed, comes to rest on the ground and never passes through it, chunk borders included | |
| 2c. Collision agrees with ground height | The collision surface and the ground-height function give the same height everywhere, between grid points too (both split each grid square on Chaos's diagonal: Terrain, "Terrain system", row "Between grid points"). Within 2 cm (the user, 2026-12-12); expected well under 1 cm. Sampled on steep ground, on both triangles of a square and across chunk borders; the worst is recorded | |
| 2d. A hole | A tunnel-portal hole lets a character and a body through, and the ground around it stays solid | |
| 2e. A change in the ground | After a 0.3 m grading edit under a length of track, collision follows; the time is recorded | |
| 2f. Cost on the server | Time and memory to build collision for every chunk of the map; recorded | |
| 3a. The whole table | The whole map draws from a god-mode height with no cracks at chunk borders and no visible popping between detail levels at walking and flying speed | |
| 3b. Drawing agrees with collision | At the nearest detail level feet neither float nor sink | |
| 3c. Cost on a client | Time to build the map's chunks, memory, and frame rate on the development PC (and a Steam Deck if one is to hand); recorded, with pass marks once the minimum spec is set | |
| 3d. Which way of drawing | RealtimeMeshComponent (half a day at most to get it building on 5.9) and Static Meshes built at runtime, compared on 3a to 3c and on updating part of a chunk (for step 4); Dynamic Mesh only if both fail. One is recommended | |
| 3e. Slope-aware detail levels | Tried on a small area: steep chunks keep their full detail longer than flat ones at the same distance. Recorded: whether it saves triangles without visible popping, and whether it is worth building (the user, 2026-12-12: a small test, to see if it is viable) | |
| 4a. A brush stroke | A raise brush dragged across a chunk border: the drawn ground follows every frame, with no cracks, on the way of drawing chosen in 3d | |
| 4b. Collision during a stroke | Time for collision to follow, during the stroke and after it ends; recorded. In single player the local server and the client share one machine, so both costs land on it | |
| 4c. Lighting during a stroke | Time for the lighting to follow; recorded as a clip | |
| 4d. Undo | Undoing the stroke gives back exactly the heights from before it (checksums compared) | |

## Build plan

The smallest build that answers the question:

- **Heights:** one 16-bit height array for a 4 × 4 km map at a 1 m grid, from a noise function or an imported heightmap. No generator.
- **Step 1:** one chunk drawn as a plain mesh, with a component of our own that offers Lumen the heights as a texture (the heightfield hook) and sets the top-down Lumen card flag. The same heights imported into a Landscape beside it as the reference. If the heightfield hook fails, the same component hands Lumen a distance field built by our own code instead.
- **Step 2:** a Chaos heightfield for each chunk, built from the same array, with one hole and one runtime edit. The stock third-person character and one rigid body.
- **Step 3:** chunked drawing with three or four detail levels over the whole map, once for each candidate that builds.
- **Step 4:** a raise brush and undo on the height array (a copy of each tile is kept before the stroke first touches it), with drawing, collision and the Lumen hand-over rebuilt for the region touched.
- **A simple material** blending two textures by slope, so lighting can be judged.

Left out: the generator, PCG and scatter, water, terrain materials beyond the simple blend, the paint layer and any paint brush, streaming, sending edits over the network, saving, the Mac build, Nanite ground.

Where: its own plugin and test level in the Unreal project. Nothing of Prototype 1's is touched.

Time box: see the frontmatter.

## Results

Not run yet.

## Where the docs and the build disagreed

Not run yet.

## Conclusion

Not run yet.

## Follow-ups
- Decisions: a row each in the [[06-Production/Decision Log|Decision Log]].
- Risks: the [[06-Production/Risk Register|Risk Register]].
- Result and decision: this experiment's row in the [[06-Production/Prototype Log|Prototype Log]].
