"""Platform cranes, steam and pumps as decided 2026-12-02 (Railroad Game).
Reproduces the figures in the Pending Decisions Log. Run: python3 platform_cranes_final.py
"""
import math

# --- yardstick (decided 2026-12-02): train = 70% of the engine's 2% hauling-benchmark tonnage; goods = 62% of the train.
#     Strongest engine available at the level the tier arrives (benchmark table as it stood before the sourcing pass):
#     start: starters (Bell's Gap 77 t ... San Juan 134 t on 2%); level 3: C-19 229 t; level 12: Climax three-truck 317 t
#     (level 16: K-27 372 t); level 18: White Pass 69 454 t (level 28-30: K-36 520 t, K-37 535 t).
def goods_from_benchmark(two_pct_tonnes):
    return 0.62 * 0.70 * two_pct_tonnes
GOODS = {'starter (San Juan)': goods_from_benchmark(134), 'C-19': goods_from_benchmark(229),
         'Climax three-truck': goods_from_benchmark(317), 'White Pass 69': goods_from_benchmark(454),
         'K-27': goods_from_benchmark(372), 'K-37': goods_from_benchmark(535)}

# --- hand crane: 15 s at a 1 t unit, +3 s per tonne of UNIT weight over 1 t (single or double lift)
def hand_cycle(unit_t):
    return 15 + 3 * max(0.0, unit_t - 1)

# --- hoist curve (user's graph, tangent fit): speed % of nominal at a given % of the crane's rating
def curve_speed(load_pct):
    return (172.4 - 49.7 * math.tan(math.radians(0.973 * (load_pct - 39.5)))) / 100

# --- steam platform crane: 5 t rating, curve read at WHOLE-LIFT weight,
#     cycle = 7.78 s fixed + 9.84 s / curve speed, never quicker than 13.5 s
STEAM_RATING_T, STEAM_FIXED, STEAM_LOADED, STEAM_FLOOR = 5.0, 7.78, 9.84, 13.5
def steam_cycle(lift_t):
    return max(STEAM_FLOOR, STEAM_FIXED + STEAM_LOADED / curve_speed(100 * lift_t / STEAM_RATING_T))

# --- arrangement E: (tier, cranes, units per lift, arrives at level, industry points, engine class it matches)
TIERS = [('H1', 2, 1, 1, 0, 'starter (San Juan)'), ('H2', 2, 2, 3, 30, 'C-19'), ('H3', 3, 2, 12, 1000, 'Climax three-truck'), ('H4', 4, 2, 18, 2400, 'White Pass 69')]

# --- coal: a 10 t depot runs ONE crane 2 h and ONE pump 4 h; platform depot = 10 t per crane
CRANE_BURN = 10000 / 7200      # kg/s per working crane (1.39)
PUMP_BURN = 10000 / 14400      # kg/s while pumping (0.69)
WATER, CRUDE, KERO = 330, 105, 120          # gravity kg/s (per spout for oil)
STEAM_FLOW_GAIN = 1.20

if __name__ == '__main__':
    print('XP to reach level L = 170 x (L-1)^2:', {L: 170 * (L - 1) ** 2 for L in (2, 3, 5, 10, 13, 20, 28, 30)})
    print('\nTier  cranes x lift  t/min  level  points  matched train fill (hand -> steam, min)')
    for name, cranes, upl, level, pts, cls in TIERS:
        hand_tpm = cranes * upl * 60 / hand_cycle(1)
        line = f'{name:4} {cranes} x {upl}        {hand_tpm:5.1f}  {level:5}  {pts:6}  {cls} {GOODS[cls]:.0f} t: {GOODS[cls] / hand_tpm:.2f}'
        if upl == 2:
            line += f' -> {GOODS[cls] / (cranes * 2 * 60 / steam_cycle(2)):.2f}'
        print(line)
    print('\nUnit t  hand s  steam s (2 units)  hand t/min  steam t/min  per 10 t of coal: lifts, tonnes')
    for w in (0.75, 1, 1.5, 2, 2.25):
        h, s = hand_cycle(w), steam_cycle(2 * w)
        lifts = 7200 / s
        print(f'{w:5}  {h:6.2f}  {s:7.2f}            {2 * w * 60 / h:6.2f}      {2 * w * 60 / s:6.2f}       {lifts:4.0f}, {lifts * 2 * w:5.0f}')
    print(f'\nCrane burn {CRANE_BURN:.2f} kg/s ({CRANE_BURN * 3.6:.1f} t/h); pump burn {PUMP_BURN:.2f} kg/s ({PUMP_BURN * 3.6:.1f} t/h)')
    print('Pump per 10 t depot (4 h): water', round(WATER * STEAM_FLOW_GAIN * 14.4), 't;',
          'crude 2/3/4 spouts', [round(CRUDE * STEAM_FLOW_GAIN * n * 14.4) for n in (2, 3, 4)],
          'kerosene', [round(KERO * STEAM_FLOW_GAIN * n * 14.4) for n in (2, 3, 4)])
    print('Oil fills by gravity (min), spouts 2 / 3 / 4 / 4 for C-19, Climax, White Pass 69, K-37 trains:',
          'crude', [round(GOODS[c] / (CRUDE * n * 0.06), 1) for c, n in (('C-19', 2), ('Climax three-truck', 3), ('White Pass 69', 4), ('K-37', 4))],
          'kerosene', [round(GOODS[c] / (KERO * n * 0.06), 1) for c, n in (('C-19', 2), ('Climax three-truck', 3), ('White Pass 69', 4), ('K-37', 4))])
    print('Late trains on H4 (hand -> steam):', {c: (round(GOODS[c] / 32, 2), round(GOODS[c] / (4 * 2 * 60 / steam_cycle(2)), 2)) for c in ('K-27', 'White Pass 69', 'K-37')})
