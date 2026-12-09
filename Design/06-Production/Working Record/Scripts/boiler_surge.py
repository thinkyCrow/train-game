"""Boiler burst thresholds from water surge (Wear and damage chat, 2026-12-06).
surge pressure = water density x deceleration x water length (tube length)
bursts when working pressure + surge >= margin x working pressure; margin = 1 + 3k, k = DU/75 (max 1)
peak deceleration = kp x dv^2 / (2 d); kp calibrated so a Crash at Crush 4-4-0
(140 psi, 10.5 ft tubes, 40 DU, margin 2.6) bursts at 45 mph with 3 ft of crush.
"""
import re, math, sys
RHO = 880.0; D_FT = 3.0
def needed_a(P, L_ft, margin): return (margin-1)*P*6894.76/(RHO*L_ft*0.3048)
a_cal = needed_a(140, 10.5, 1+3*40/75)
dv_cal = 45*0.44704
KP = a_cal/(dv_cal**2/(2*D_FT*0.3048))
def dv_mph(P, L_ft, margin, d_ft=D_FT):
    a = needed_a(P, L_ft, margin)
    return math.sqrt(2*d_ft*0.3048*a/KP)/0.44704
def ftin(x):
    m = re.search(r"(\d+)'\s*([\d½¼¾⅛⅜⅝⅞]*)", x)
    if not m: return None
    ft = int(m.group(1)); inch = m.group(2)
    fr = {"½":.5,"¼":.25,"¾":.75,"⅛":.125,"⅜":.375,"⅝":.625,"⅞":.875}
    v = 0.0; num = re.match(r"\d+", inch)
    if num: v += int(num.group()); inch = inch[len(num.group()):]
    for c in inch: v += fr.get(c,0)
    return ft + v/12
FIT = lambda hs: 6.31 + 0.0046*hs   # Engine Data's decided fitted tube length
# (engine, boiler psi, tube length ft or None, total heating surface for the fitted rule, source of length)
ROSTER = [
("Porter 0-4-0ST, 6-ton",120,None,132),("Bell's Gap No. 1",125,None,341),("Eureka",120,None,479),
("Bully Boy",135,9.0,None),("San Juan",140,9+10/12,None),("Glenbrook",130,8+10.5/12,None),
("Mountaineer (two barrels)",140,8.25,None),("DSP&P No. 51",130,None,797),("Candelaria",135,None,630),
("Watauga",130,8+6.25/12,None),("C-19",145,10+7/12,None),("Brooks U&N 2-6-0",140,9+6.5/12,None),
("C-16",130,9+9.5/12,None),("Unaka",150,None,699),("Dunkirk 7-ton",120,None,153),
("T-12",140,10+10/12,None),("Shay A 10-ton",150,7+4/12,None),("Shay A 18-ton",160,None,428),
("Belleville",135,None,630),("DSP&P Cooke 2-6-0",145,9.5,None),("BRB&L No. 5",140,9+10/12,None),
("General Vallejo",125,None,477),("SV Baldwin 10-26-E",150,None,889),("Gilbert A 12-ton",160,None,236),
("Gilbert A 15-ton",160,7+8/12,None),("Maine Forney",140,7+4/12,None),("C-18",145,11.0,None),
("Climax C 50-ton three-truck",200,None,946),("Brooks B-4F",180,10+1.125/12,None),("RGS 20",180,10+10/12,None),
("K-27",200,14+5.5/12,None),("White Pass No. 69",160,13+5/12,None),("Heisler 36-ton",160,9+5/12,None),
("Heisler 42-ton",160,10.0,None),("Heisler 50-ton",160,9.0,None),("Porter 0-4-2T",160,None,233),
("EBT No. 12",180,15+4/12,None),("Shay A 13-ton",160,None,268),("Shay B 36-ton",180,None,748),
("Shay B 42-ton",180,None,844),("B&SR No. 7",180,8+8/12,None),("SV No. 18",180,16.0,None),
("Tweetsie No. 12",180,12+1.5/12,None),("SV No. 19",170,13+9/12,None),("Shay B 50-ton",200,None,1008),
("K-28",200,14.5,None),("Climax A 18-ton",160,None,354),("Climax A 22-ton",160,None,429),
("Climax B 35-ton",200,9+4/12,None),("Climax B 40-ton",200,9+10/12,None),("Climax B 45-ton",200,10.25,None),
("K-36",195,16.0,None),("Lima Shay 70-3",200,None,1496),("Uintah 50/51",210,18.0,None),("K-37",200,15.0,None),
]
def run():
    rows=[]
    for n,P,L,hs in ROSTER:
        fitted = L is None
        L = FIT(hs) if fitted else L
        r = [dv_mph(P,L,m) for m in (4,3,2.6,2)]
        rows.append((n,P,L,fitted,*r))
    return rows

if __name__ == "__main__":
    for n,P,L,f,a,c,x,d in run():
        print(f"| {n} | {P} | {L:.1f}{' (fitted)' if f else ''} | {a:.0f} | {c:.0f} | {x:.0f} | {d:.0f} |")
