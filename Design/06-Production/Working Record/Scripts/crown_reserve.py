"""Crown-sheet reserve: boiler water above the crown sheet (Wear and damage chat, 2026-12-06). ESTIMATE.
Sourced levels: lowest glass reading >= 3 in above the crown (49 CFR 230.51); safe working level
about 6 in over the crown (Baker, Locomotive Firing, sec. 74); gauge cocks about 2 in apart (sec. 79).
Geometry (estimate): boiler water (1.4 gal/sq ft HS, Engine Data) treated as a barrel of length
1.5 x tube length (tubes + firebox) holding 0.43 D^2 of water per foot (segment to 3/4 D less tubes);
water surface width 0.87 D at crown height. gal per inch = surface area / 12 x 7.48.
Full-steam evaporation (rough Cole): firebox 55 lb/sq ft/h, tubes 9 lb/sq ft/h, firebox share fitted.
"""
# 2026-12-09: T-12, DSP&P Cooke and K-37 use firebox + tubes (861, 700, 2,102), not the Engine dimensions totals.
import math, sys
sys.path.insert(0, ".")
from boiler_surge import ROSTER, FIT
HS = {"Porter 0-4-0ST, 6-ton":132,"Bell's Gap No. 1":341,"Eureka":479,"Bully Boy":580,"San Juan":580,
"Glenbrook":475,"Mountaineer (two barrels)":830,"DSP&P No. 51":797,"Candelaria":630,"Watauga":640,"C-19":927,
"Brooks U&N 2-6-0":660,"C-16":852,"Unaka":699,"Dunkirk 7-ton":153,"T-12":861,"Shay A 10-ton":215,
"Shay A 18-ton":428,"Belleville":630,"DSP&P Cooke 2-6-0":700,"BRB&L No. 5":676,"General Vallejo":477,
"SV Baldwin 10-26-E":889,"Gilbert A 12-ton":236,"Gilbert A 15-ton":295,"Maine Forney":315,"C-18":1020,
"Climax C 50-ton three-truck":946,"Brooks B-4F":1289,"RGS 20":985,"K-27":2133,"White Pass No. 69":1676,
"Heisler 36-ton":680,"Heisler 42-ton":795,"Heisler 50-ton":899,"Porter 0-4-2T":233,"EBT No. 12":1686,
"Shay A 13-ton":268,"Shay B 36-ton":748,"Shay B 42-ton":844,"B&SR No. 7":571,"SV No. 18":1894,
"Tweetsie No. 12":1303,"SV No. 19":1620,"Shay B 50-ton":1008,"K-28":1600,"Climax A 18-ton":354,
"Climax A 22-ton":429,"Climax B 35-ton":665,"Climax B 40-ton":770,"Climax B 45-ton":865,"K-36":2118,
"Lima Shay 70-3":1496,"Uintah 50/51":2100,"K-37":2102}
NORMAL_IN, GLASS_IN = 6, 3
def calc(name, L, hs):
    L = FIT(hs) if L is None else L
    if name.startswith("Mountaineer"): L = L*2   # two barrels end to end in effect
    V = math.floor(round(1.4*hs, 6)/10+0.5)*10/7.48   # cu ft; exact halves round up (decided 2026-12-09)
    Leff = 1.5*L
    D = math.sqrt(V/(0.43*Leff))                # ft
    A = 0.87*D*Leff                             # sq ft at crown height
    gpi = A/12*7.48
    fb = 0.257-0.0246*math.log(hs)
    evap = (hs*fb*55 + hs*(1-fb)*9)/8.34/60     # gal/min at full steam
    return dict(D=D*12, gpi=gpi, res=gpi*NORMAL_IN, glass=gpi*(NORMAL_IN-GLASS_IN), evap=evap, V=V*7.48)
if __name__=="__main__":
    for n,P,L,hs in ROSTER:
        h = HS[n]; c = calc(n,L,h)
        print(f"| {n} | {c['V']:,.0f} | {c['D']:.0f} | {c['gpi']:.0f} | {c['res']:,.0f} | {c['evap']:.0f} | {c['glass']/c['evap']:.1f} | {c['res']/c['evap']:.1f} |")
