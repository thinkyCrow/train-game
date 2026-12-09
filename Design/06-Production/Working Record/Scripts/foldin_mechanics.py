# Fold-in of the decisions of 2026-12-01 to 2026-12-03 into 02-Design/Mechanics.md.
# Run on the device from the Railroad Game folder.
import sys
P = '02-Design/Mechanics.md'
s = open(P, encoding='utf-8').read(); L = s.split('\n')
def find(prefix, start=0):
    for i in range(start, len(L)):
        if L[i].startswith(prefix): return i
    raise SystemExit('not found: '+prefix)
def sub(i, a, b):
    assert a in L[i], (a, L[i][:160]); L[i] = L[i].replace(a, b)

# --- pace model: economy factor ---
i = find('- **Typical pace (decided 2026-11-29')
L[i] += ' **Economy factor (decided 2026-12-02):** fuel and water drawn = pace × Cole maximum × an economy factor, 1.00 for every simple engine; the K-27 (a Vauclain compound as built) uses Baldwin\'s printed road-test figures, **fuel × 0.78 and water × 0.87** (sliders). Performance is not affected.'

# --- speeds ---
i = find('- **Practical and integrity speeds (decided):**')
L[i] = ('- **Practical and integrity speeds (decided; one rule for every engine since 2026-12-03):** **practical top speed** = speed at **1,100 ft/min** piston speed (Baldwin\'s economical figure), or lower where the engine\'s power gives out; **integrity speed** = **1,600 ft/min** (Baldwin\'s maximum), an absolute limit. '
        '**Geared engines use the same rule** (piston speed counts the gear ratio); the published class speed caps and the "cap × 1.45" rule are dropped and kept only as a reference of working speeds in [[Game Projects/Railroad Game/03-Content/Engine Data|Engine Data]]. '
        'Between practical and integrity: rising risk of damage and sudden catastrophic failure the closer the engine gets to the limit; beyond integrity: failure. These are mechanical limits, the same light or loaded; with a train on a grade an engine runs out of power well before it reaches them. Per-engine figures: [[Game Projects/Railroad Game/03-Content/Hauling Benchmarks|Hauling Benchmarks]].')

# --- fuel and water carried ---
i = find('  - **Fuel carried (decided 2026-11-29, sliders):**')
sub(i, 'and **water carried uses the same share**', 'and **water has its own share on tender engines** (decided 2026-12-02; onboard engines still use one share for both)')
i = find('    - **Tender engines** (rod tender engines')
sub(i, '**35% coal, 32% wood**. Rod tender engines: coal **5.3–9.2 h** (median 7.3), water 1.7–2.9 h; wood **3.5–4.8 h** (median 3.9), water 2.0–2.7 h.',
    '**fuel 35% coal, 40% wood; water 45% on coal engines, 36% on wood engines** (decided 2026-12-02; wood was 32% and water followed the fuel share). Rod tender engines on their as-built tenders: coal **5.3–10.4 h**, water 1.7–3.6 h; wood **3.0–5.6 h**, water 1.9–2.9 h.')
sub(i, 'Three-truck geared: coal 4.4–4.6 h, wood 2.1–2.3 h', 'Three-truck geared (figures from before the roster change, to be refigured for the Climax C 50-ton and the Lima Shay 70-3): coal 4.4–4.6 h, wood 2.1–2.3 h')
i = find('    - **Mountaineer** is the exception:')
L[i] = ('    - **Mountaineer:** its onboard tank is now the sourced figure of about **960 US gal** (was 550), which gives about 0.75 h of water on coal and 1.4 h on wood (scaled from the earlier 0.43 / 0.8 h); **with its auxiliary tender** (650 gal more) about 1.25 h on coal and 2.3 h on wood. It is no longer the short-range exception (decided 2026-12-02); its Short range tag should be rechecked.')

# --- top-up rhythm ---
i = find('- **Top-up rhythm (decided):**')
sub(i, 'every **5–7.2 min (wood)** or **7.6–16.7 min (coal)**', 'every **4.9–7.3 min (wood)** or **8.4–15.9 min (coal)**')

# --- auto-load ---
i = find('- **Auto-load:**')
L[i] += ' **From the cab, holding a button works the hand-operated chutes and valves** (decided 2026-12-01), a more casual way to play. **One game setting disables all auto-loading from the driver\'s seat:** chutes, valves and cranes.'

# --- rerailing ---
i = find('  - **Rerailer tool:** puts **one car at a time**')
sub(i, 'puts **one car at a time** back on the track', 'puts **one engine or car at a time** back on the track')
i = find('  - **Wrecking crew:**')
L[i] += ' **If the player rerails the engine by hand first, the cars that were coupled to it are placed behind it in their coupled order** (decided 2026-12-01). The third way, the **wrecking cranes**, is the manual experience, like a hard or challenge mode.'
i = find('  - A **placement tool** that places a train, engine or car back on a track:')
j = find('- The placement tool can also **move trains between tracks**.', i)
L[i:j+1] = ['  - *(Replaced 2026-12-01: the earlier placement tool for whole trains is superseded by the three rerailing ways in A1f: rerailer tool, wrecking crew, wrecking cranes.)*']

# --- starter text ---
i = find('- Engines and rolling stock **cost money**')
sub(i, 'The player starts with a free engine (Porter 8-ton or Bell\'s Gap No. 1) and $2,000 starter cash; no free cars.', 'The player starts with a free engine (a choice of four starters: Bell\'s Gap No. 1, *Eureka*, *Bully Boy* or *San Juan*; decided 2026-12-02) and $2,000 starter cash; no free cars.')

# --- platform cranes ---
a = find('**Platform (site) cranes**'); b = find('**Train cranes (purchasable)**', a)
PLAT = '''**Platform (site) cranes (revised 2026-12-02; written 2026-12-03)**
- A loading platform starts with **2 hand cranes** and **never has more than four** (decided 2026-12-02; real railway goods yards had one crane, sometimes two). **Each crane loads its own car**, so a train loads in rounds of as many cars as there are cranes.
- **Hand crane cycle, 15 s at a 1 t unit** (kept as is: it looks smooth and steady, and no speed-up that looks hurried is wanted): empty down 1, hook on 1, loaded up 2.5, loaded turn 4, loaded down 1.5, release 1, empty up 1, turn back 3. Platform cranes turn **180°**. Hoist travel **8 ft** from a 4 ft platform (carry height ~12 ft above the rail). Basis: real hand crane at its fast end (**5 t rating**, 1.5 rpm), hoist boosted to 87–348 ft/min. With the weight rule (+3 s per tonne of unit weight over 1 t): 1 t 15 s, 1.5 t 16.5 s, 2 t 18 s, 2.25 t 18.75 s.
- **Steam platform crane (decided 2026-12-02):** **5 t rating**; the hoist curve is read at the **whole-lift weight**; a double lift of 1 t units takes **13.5 s** and **no steam lift is quicker than 13.5 s**. Cycle = 7.78 s + 9.84 s ÷ curve speed (curve speed as a fraction, from the hoist curve above). Looks different: a stack and boiler instead of a crank. Replaces the earlier 15 t crane at 4× real speed (14.25 s at 1 t).

  | Unit weight | Hand, s per lift | Steam, s per double lift | Hand, t/min per crane (2 per lift) | Steam, t/min per crane |
  |---|---|---|---|---|
  | 0.75 t | 15 | 13.5 | 6.0 | 6.7 |
  | 1 t | 15 | 13.5 | 8.0 | 8.9 |
  | 1.5 t | 16.5 | 14.15 | 10.9 | 12.7 |
  | 2 t | 18 | 15.26 | 13.3 | 15.7 |
  | 2.25 t | 18.75 | 16.34 | 14.4 | 16.5 |

- **Upgrades are global** (decided 2026-11-30; clarified 2026-12-01): one **industry level** shared by **every industry on the map**, earned with **industry points: 1 point per unit delivered to any industry**. When it rises, every industry moves up a tier at once (e.g. all from H1 to H2), so an industry first reached late in the game already has the current tier. **Multiplayer:** 1 industry point per N individual points, N = players in the game; when a player joins or leaves, the remainder is lost and the count restarts.

  **Arrangement E (decided 2026-12-02):** tiers follow the strongest engine available at each level, not the engine size classes.

  | Tier | Cranes | Units per lift | Throughput (1 t units) | Industry points | Expected level |
  |---|---|---|---|---|---|
  | H1 | 2 hand | 1 | 8 t/min | start | L1 |
  | H2 | 2 hand | 2 | 16 t/min | 30 | ~L3 |
  | H3 | 3 hand | 2 | 24 t/min | 1,000 | ~L12 |
  | H4 | 4 hand | 2 | 32 t/min | 2,400 | ~L18 |

  **Steam is one optional upgrade, unlocked when the first unit of Coal is produced** (decided 2026-12-02; by any player, global in multiplayer; expected around levels 8–10). From then on any platform holding Fuel Coal runs its cranes on steam at the tier in force; without coal it works by hand. There is no three-units-per-lift step and no second steam tier (S2 and S3 dropped). **Upgrades take effect only when equipment is idle, except platform cranes** (decided 2026-12-01): they can change mid-work, e.g. turning steam when Fuel Coal arrives. Hand-to-steam and steam-to-hand swaps (when the coal runs out) take a short **~5 s build animation**, possibly hidden by a crate around the crane; **loading pauses** so nothing changes mid-lift. Coal delivered before a hand-swap starts cancels it; coal delivered mid-build brings the crane out as steam. Extra cranes appear with a short build animation too.
- **Fill times use the tonnage yardstick (decided 2026-12-02):** yardstick train = 70% of an engine's 2% hauling benchmark; goods = 62% of that; fill time = goods ÷ throughput. Targets: about **6 min** for a matched train, **7–8 min** for a struggle; smooth early, with the struggle at the very end. By hand for the strongest engine available: levels 3–11 5.9–6.2 min, 12–17 7.3, 18–27 6.3, 28 7.3, 29–30 8.7 (steam about 10% less). Table: [[Game Projects/Railroad Game/02-Design/Progression and Economy|Progression and Economy]]. Replaces the 10-car reference trains, the 3–7.5 min band and the one-season rule.
- **Steam supply (decided 2026-12-01; coal use retuned 2026-12-02):** **water is on site**; **Fuel Coal is the only requirement**. The platform's coal depot accepts **only Fuel Coal** (like a coaling station), **can't dispense it** (once delivered it's used there), and delivery **pays the coaling-station rate**. **The depot holds 10 t per crane** (20 t with two cranes, 30 t with three, 40 t with four). **Coal use is tuned directly: 10 t runs one crane for 2 hours of constant work** (1.39 kg/s while working; idle cranes burn nothing), so a full platform depot always lasts 2 hours of constant loading. Per 10 t and per crane that is about 1,070 t of 1 t goods or about 1,890 t of 2 t units. The earlier engine sizes (8×10 at 100 psi) and the ×50 real rate are dropped; they existed only to tune consumption.
- **Research on file (no values changed):** a real hand crane took about 3.3–5 minutes per 1 t lift (the game's 15 s is about 13–20 times faster) and a steam crane about 63–94 s (Towne 1883, Böttcher 1908, Britannica 1911). *Idea, not decided:* an options slider for longer, more realistic loading times.
'''.rstrip('\n').split('\n') + ['']
L[a:b] = PLAT
i = find('**Train cranes (purchasable)**')
L.insert(i+1, '')
L.insert(i+2, '> **Train cranes are on pause (decided 2026-12-02).** This section is the 2026-12-01 state: its levels belong to the old 27-level list and its per-car times use the old M and L car sizes. The Gold Mine may get a loading platform instead of needing a train crane; to be revisited in its own chat. The Model C needs a 30 ft flat as its host ($7,800; decided 2026-12-02). The AH&D Model E, if it returns, is a car-top loader, not a pass-through.')

# --- chutes table ---
t = find('| Good | Equipment | Rate per outlet | Per car (S / M / L / L+)')
e = t
while L[e].startswith('|'): e += 1
TAB = '''| Good | Equipment | Rate per outlet | Per car | Yardstick train, loading only (C-19 95 t / White Pass No. 69 201 t / Uintah 279 t of goods) |
|---|---|---|---|---|
| Coal, Fuel Coal | **Coal Mine tipple over two loading tracks** (track 1 Coal, track 2 Fuel Coal; the player picks the product by the track), **two chutes per track** spaced so an 8-wheel car sits under both; the short 4-wheel cars reach one | 500 kg/s per chute (2× real) | load ÷ 1.0 t/s under two chutes (÷ 0.5 under one): Gondola low 5 (3 t) 6 s; Gondola high 15 and Drop-bottom 20 (11 t) 11 s; Drop-bottom 25 (14 t) 14 s, 17 s with racks | 1.6 / 3.4 / 4.7 min |
| Iron Ore, Copper Ore | Tipple, one track, two chutes (same rule) | 660 kg/s per chute (2× real) | load ÷ 1.32 t/s under two chutes | 1.2 / 2.5 / 3.5 min |
| Gold Ore | Crane (the Gold Mine has no platform; train cranes are on pause and the mine may get a platform instead) | – | – | – |
| Grain | One chute through the box car door (the elevator is visual only) | 1,000 kg/s | load ÷ 1.0 t/s | 1.6 / 3.4 / 4.7 min |
| Water | **Pumping Station: one water column** fed from its tower, opened by a valve | gravity 330 kg/s; **steam pump 396 kg/s** (+20%) | load ÷ 0.33 t/s (gravity) or ÷ 0.396 t/s (steam) | gravity 4.8 / 10.2 / 14.1 min; steam 4.0 / 8.5 / 11.7 min |
| Kerosene | **Refinery loading rack:** a valve per spout plus a master shut-off | ~120 kg/s per spout; steam pump ~144 | load ÷ (0.12 t/s × spouts) | 2 spouts 6.6; 4 spouts 7.0 / 9.7 min; steam 5.5; 5.8 / 8.1 min |
| Crude Oil | **Oil Field loading rack** (same) | ~105 kg/s per spout; steam pump ~126 | load ÷ (0.105 t/s × spouts) | 2 spouts 7.5; 4 spouts 8.0 / 11.1 min; steam 6.3; 6.6 / 9.2 min |

The rates are fixed all game and were always per second; only the worked examples were in the old S / M / L car sizes. The train column is the tonnage yardstick (calculated 2026-12-03) with the whole goods tonnage taken as that one good. **The tank-car figures (water, kerosene, crude) will be restated with the tank-car redesign.** The 3-spout tier (H3) falls between: a Climax C three-truck train (175 t) takes 8.1 min of kerosene or 9.3 min of crude by gravity. Which East Broad Top 7 and 7.5-ton cars reach both chutes is open.'''.split('\n')
L[t:e] = TAB
i = find('- **Two-chute tipples** halve the time for M and larger cars')
sub(i, 'halve the time for M and larger cars', 'halve the time for cars long enough to sit under both')
i = find('- **Oil racks:**')
L[i] = ('- **Oil racks:** **spout counts follow the crane tiers: 2 at H1, 2 at H2, 3 at H3, 4 at H4** (decided 2026-12-02; global industry level; in multiplayer a group may reach oil before all four spouts are unlocked). Oil rates assume a rack pipe about half a water column\'s area (~8–9 in), at 2× real. Late crude trains run over the 7–8 minute struggle mark by gravity (Uintah train about 11 min); accepted for now and to be rechecked with the tank-car redesign.')
i = find('- **Pumping Station steam pump:**')
L[i] = ('- **Steam pumps (decided 2026-12-02):** the Pumping Station, the Oil Field rack and the Oil Refinery rack each have **one pump and one 10 t Fuel Coal depot**. They unlock with the same milestone as the steam cranes, **the first unit of Coal produced** (global), run while the site holds Fuel Coal and fall back to gravity when it runs out. **A steam pump raises the flow by 20%:** water 330 → 396 kg/s; crude 105 → 126 kg/s per spout; kerosene 120 → 144 kg/s per spout (pumps are tuned on water; oil and kerosene take what that gives). **Coal use: 10 t runs one pump for 4 hours** of constant pumping (0.69 kg/s; nothing when idle). One pump serves the whole rack. Water columns can also fill tenders. Replaces "unlocks with S1", the doubled flow (660 kg/s) and the 6×8 pump engine at ×50 real. *Idea, not decided:* coal burn in proportion to the spouts open.')

out = '\n'.join(L)
import re
for pat in (r'\bS1\b', r'\bS2\b', r'third tier', r'Porter 8-ton', r'reference train', r'3–7\.5'):
    for j, line in enumerate(out.split('\n')):
        if re.search(pat, line): print('CHECK', pat, j+1, line[:150])
if '--dry' not in sys.argv: open(P, 'w', encoding='utf-8').write(out)
print('chars', len(s), '->', len(out))
