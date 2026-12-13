"""Audit STRUCTURE items D-01, D-02, D-03 (part), D-06, S-02 and S-03: one home for each fact, the others link to it.
Every replaced passage was first checked to be in the home note; the two sentences only Purchase Prices held move to the home note.
Usage: VAULT=<vault root> python3 structure_d_s_patch.py"""
from vo import *
PE, MECH, MULTI = '02-Design/Progression and Economy.md', '02-Design/Mechanics.md', '02-Design/Multiplayer and Social Design.md'
PP, UNL, GP, HB = '03-Content/Purchase Prices.md', '03-Content/Unlocks by Level.md', '03-Content/Goods and Production.md', '03-Content/Hauling Benchmarks.md'
PEL = '[[02-Design/Progression and Economy|Progression and Economy]]'
# ---- D-01 starting kit: home is Progression and Economy, "Starting kit"
tail = " If engine prices change, recheck the band edges (Bell's Gap is $12 inside; *Bully Boy* and *San Juan* sit on the median). Replaces the two-starter choice of 2026-11-28 (Porter 8-ton or Bell's Gap No. 1)."
kit = "the player starts with a **free engine and $2,000 starter cash**, and **no free cars** (decided 2026-11-29), so they pick their own path. **Starter choice (decided 2026-12-02):** any level 1 engine priced from 25% below the level 1 median up to the median ($4,988–6,650): **Bell's Gap No. 1** ($5,000, coal), ***Eureka*** ($5,250, wood), ***Bully Boy*** ($6,650, wood) or ***San Juan*** ($6,650, coal). The Porter 0-4-0ST, *Glenbrook* and *Mountaineer* are buyable from level 1; *Mountaineer* is the premium model of the period."
home = kit.replace('the player', 'The player', 1).replace(' ($5,000, coal)', ' (coal)').replace(' ($5,250, wood)', ' (wood)').replace(' ($6,650, wood)', ' (wood)').replace(' ($6,650, coal)', ' (coal)')
assert home in rd(PE), 'home text differs'
sub(PP, '- **Starting kit:** ' + kit + tail,
    '- **Starting kit:** what the player starts with and the starter choice are in ' + PEL + ", \"Starting kit\". The four starters' prices: **Bell's Gap No. 1** $5,000, ***Eureka*** $5,250, ***Bully Boy*** $6,650, ***San Juan*** $6,650.")
sub(PE, home + ' Prices are in', home + tail + ' Prices are in')
sub(MECH, "The player starts with a free engine (a choice of four starters: Bell's Gap No. 1, *Eureka*, *Bully Boy* or *San Juan*; decided 2026-12-02) and $2,000 starter cash; no free cars.",
    'What the player starts with: ' + PEL + ', "Starting kit".')
sub(MULTI, 'get the same start as a new game: **a free starter engine (pick one of the four) and $2,000** (see Progression and Economy).',
    'get the same start as a new game (' + PEL + ', "Starting kit").')
sub(UNL, '**Starter (free, pick one):**', '**Starter (free, pick one; the rule is in [[02-Design/Progression and Economy\\|Progression and Economy]], "Starting kit"):**')
# ---- D-02 Freight House pricing: home is Goods and Production, "Freight House pricing"
g = rd(GP); assert 'The Freight House accepts **any goods**.' in g and 'sell for **full value**' in g and 'sells for **10% less** than delivering it to that industry' in g
GPL = '[[03-Content/Goods and Production|Goods and Production]], "Freight House pricing"'
sub(MECH, '- Goods can be sold at a **Freight House**. It accepts any goods: end-of-chain products sell at full value; goods another industry uses as inputs sell for 10% less than delivering them to that industry.',
    '- Goods can be sold at a **Freight House**. What it accepts and what it pays: ' + GPL + '.')
sub(PE, '- **Freight House:** accepts any goods. End-of-chain products sell at full value; goods that another industry uses as inputs sell for 10% less than delivering them to that industry.',
    '- **Freight House:** what it accepts and what it pays is in ' + GPL + '.')
# ---- D-06 stage names: home is Scope and Roadmap, "Release plan"
assert 'Prototype 1 → Prototype 2 → Vertical slice → Demo → Early Access → 1.0. "MVP", "tech prototype", "first playtest", Alpha and Beta are retired' in rd('06-Production/Scope and Roadmap.md')
old = '**Stage names (decided 2026-12-09):** Prototype 1 → Prototype 2 → Vertical slice → Demo → Early Access → 1.0 ([[06-Production/Scope and Roadmap|Scope and Roadmap]]); "MVP", "tech prototype", "first playtest", Alpha and Beta are retired.'
for p in ('01-Concept/One-Pager.md', '02-Design/Core Loop.md', '06-Production/Road to Playtest.md'):
    sub(p, old, '**Stage names:** [[06-Production/Scope and Roadmap|Scope and Roadmap]], "Release plan".')
# ---- D-03 crane tiers and the loading yardstick: home is Progression and Economy, "Industry loading upgrades"
pe = rd(PE); HOME = PEL + ', "Industry loading upgrades"'
for must in ['industry points: 1 point per unit delivered to any industry', 'goods supplied from off the map never earn industry points, decided 2026-12-06',
             '1 industry point is earned per N individual points (N = players in the game); when a player joins or leaves, the progress toward the next point is scaled, keeping the same fraction (3 of 4 with four players becomes 2.25 of 3 with three; decided 2026-12-09, Your idea ✓)',
             '| H1 | 2 hand cranes, up to 1 t per lift | 8.7 / 10.0 t/min | 0 | start |', '| H2 | 2 cranes, 2 t | 16.7 / 19.2 t/min | 30 | level 3 |', '| H3 | 3 cranes, 2 t | 25.0 / 28.9 t/min | 1,000 | level 12 |',
             '| H4 | 4 cranes, 2 t | 33.3 / 38.5 t/min | 2,400 | level 18 |', '| H5 | 4 cranes, 3 t | 47.7 / 55.0 t/min | ~6,500 | level 29 |',
             "an engine's yardstick train is **70% of its 2% hauling benchmark**; goods are 62% of that; fill time = goods ÷ crane throughput", 'about **6 minutes** for a matched train, **7–8 minutes** for a struggle; a smooth early game, with the struggle at the very end',
             '3.5–6.5 min', '8.3–8.5 min', '5.7–6.0 min', '| H3 | 6.4 min', '| H4 | 6.0 min', '| H4 | 6.8 min', '| H5 | 5.8 min', 'the 3–7.5 minute band',
             'Tiers are placed by the **strongest engine available at each level**', 'unlocked when the first unit of Coal is produced** (by any player; global). From then on, Coal delivered to any industry speeds up its cranes or its pump']:
    assert must in pe, must
sub(MECH, "one **industry level** shared by **every industry on the map**, earned with **industry points: 1 point per unit delivered to any industry** (player deliveries only; off-map supply never earns them, decided 2026-12-06). When it rises, every industry moves up a tier at once (e.g. all from H1 to H2), so an industry first reached late in the game already has the current tier. **Multiplayer:** 1 industry point per N individual points, N = players in the game; when a player joins or leaves, the progress toward the next point is scaled, keeping the same fraction (3 of 4 with four players becomes 2.25 of 3 with three; decided 2026-12-09, Your idea ✓).",
    "the shared industry level, how industry points are earned and the multiplayer rule are in " + HOME + ". When the industry level rises, every industry moves up a tier at once (e.g. all from H1 to H2), so an industry first reached late in the game already has the current tier.")
sub(MECH, '''  | Tier | Cranes | Max lift | Throughput, hand / steam | Industry points | Expected level |
  |---|---|---|---|---|---|
  | H1 | 2 | 1 t | 8.7 / 10.0 t/min | start | L1 |
  | H2 | 2 | 2 t | 16.7 / 19.2 t/min | 30 | ~L3 |
  | H3 | 3 | 2 t | 25.0 / 28.9 t/min | 1,000 | ~L12 |
  | H4 | 4 | 2 t | 33.3 / 38.5 t/min | 2,400 | ~L18 |
  | H5 | 4 | 3 t | 47.7 / 55.0 t/min | ~6,500 | ~L29 |
''', "  The tier table (H1 to H5: cranes, maximum lift, throughput by hand and on steam, industry points and the level each arrives at) is in " + HOME + ".\n")
sub(MECH, "yardstick train = 70% of an engine's 2% hauling benchmark; goods = 62% of that; fill time = goods ÷ throughput. Targets: about **6 min** for a matched train, **7–8 min** for a struggle; smooth early, with the struggle at the very end. By hand for the strongest engine available (five tiers, 2026-12-05): level 1 starters 3.5–6.5 min (the level 1–2 premium engines 8.3–8.5), levels 3–11 5.7–6.0, 12–17 6.4, 18–27 6.0, 28 6.8, 29–30 5.8 (H5); steam about 13% less. Table: [[02-Design/Progression and Economy|Progression and Economy]]. Replaces the 10-car reference trains, the 3–7.5 min band and the one-season rule.",
    "the yardstick rule, the targets and the table of fill times by level (five tiers, 2026-12-05) are in " + HOME + ", \"Loading yardstick\". Steam fills are about 13% less than fills by hand. Replaces the 10-car reference trains, the 3–7.5 min band and the one-season rule.")
sub(HB, "- **Loading yardstick (decided 2026-12-02):** an engine's yardstick train is **70% of its 2% figure**, and its goods are 62% of that. Crane tiers are placed against the strongest engine available at each level.",
    "- **Loading yardstick (decided 2026-12-02):** built on the 2% figure in this table. The rule and the crane tiers placed against it are in " + HOME + ".")
m = rd(MECH); assert '**spout counts follow the crane tiers: 2 at H1, 2 at H2, 3 at H3, 4 at H4** (decided 2026-12-02; global industry level; in multiplayer a group may reach oil before all four spouts are unlocked)' in m
assert 'Steam unlocks when the first unit of Coal is produced' in rd(GP)
sub(MULTI, '''Decided in [[02-Design/Mechanics|Mechanics]] (E2b) and [[02-Design/Progression and Economy|Progression and Economy]]; repeated here because it is shared by everyone in a session:
- **Platform crane tiers are global:** one industry level for every industry on the map, earned with industry points (1 per unit delivered). In multiplayer, 1 industry point is earned per N individual points (N = players in the game); when a player joins or leaves, the progress toward the next point is scaled, keeping the same fraction (3 of 4 with four players becomes 2.25 of 3 with three; decided 2026-12-09, Your idea ✓).
- **Steam is unlocked for everyone** when the first unit of Coal is produced by any player (decided 2026-12-02). After that, Coal delivered to any industry speeds up its cranes or its pump.
- **Oil-rack spouts follow the crane tiers** (2 / 2 / 3 / 4), so a group can reach oil before all four spouts are open.''',
'''Shared by everyone in a session, and decided elsewhere; linked here, not repeated:
- **Platform crane tiers are global,** with the multiplayer rule for industry points: ''' + HOME + '''.
- **Steam is unlocked for everyone** by the first unit of Coal: the same section.
- **Oil-rack spouts follow the crane tiers:** [[02-Design/Mechanics|Mechanics]], E2b ("Oil racks").''')
# ---- S-02 sections below the "Related:" footer: the footer moves to the end of the note
for p, foot in ((PE, 'Related: [[03-Content/Content Lists|Content Lists]], [[02-Design/Mechanics|Mechanics]], [[02-Design/Core Loop|Core Loop]]'),
                (MULTI, 'Related: [[02-Design/Progression and Economy|Progression and Economy]], [[05-Technical/Networking|Networking]]')):
    s = rd(p); assert s.count(foot + '\n\n') == 1, p
    s = s.replace(foot + '\n\n', '').rstrip('\n') + '\n\n' + foot + '\n'; wr(p, s); print('ok footer moved to the end', p)
# ---- S-03 Rolling Stock, "Still to do in the Freight cars chat"
RS = '03-Content/Rolling Stock.md'
s = rd(RS); a = s.index('### Still to do in the Freight cars chat'); b = s.index('## Car rules carried over')
block = s[a:b].rstrip('\n'); assert block.count('\n') == 4, block.count('\n')
wr(RS, s[:a] + s[b:]); unsorted('Rolling Stock, "Cars by ton class"', "S-03: a chat's status list inside a design note; every item is settled", block)
