"""Hauling and speed benchmarks (Railroad Game), method reverse-checked against the vault table of 2026-11-29.
Moving figure: tonnes behind the engine kept moving at 5 mph on a grade.
  pull = min(rated TE x Cole speed factor at 5 mph, 25% of weight on drivers)        [dry, unsanded rail]
  drawbar = pull - 25 lb per short ton of weight on drivers (machine friction, Cole)
                 - Davis rolling resistance of the engine's undriven wheels and the loaded tender
                 - 20 lb per short ton per 1% of grade on engine + loaded tender
  tonnage = drawbar / (20 x grade% + r), r = Davis resistance of the cars, lb per short ton
Start figure (flat, hidden): (min(TE, 25% of weight on drivers) - 20 lb/st x engine and tender) / 20 lb/st.
"""
import math
ST=2000.0; T_PER_ST=0.90718
SF=[(250,1.0),(275,.976),(300,.954),(325,.932),(350,.908),(375,.886),(400,.863),(425,.840),(450,.817),(475,.795),(500,.772),(525,.750),(550,.727),(575,.704),(600,.680),(625,.660),(650,.636),(675,.614),(700,.590),(725,.570),(750,.550),(775,.530),(800,.517),(850,.487),(900,.460),(950,.435),(1000,.412),(1100,.372),(1200,.337),(1300,.307),(1400,.283),(1500,.261),(1600,.241)]   # ALCo 1917 Table 14, saturated, from the clean copy (2026-12-03)
def speed_factor(ps):
    if ps<=250: return 1.0
    for (a,fa),(b,fb) in zip(SF,SF[1:]):
        if a<=ps<=b: return fa+(fb-fa)*(ps-a)/(b-a)
    return SF[-1][1]
def piston_speed(mph,stroke,D,ratio=1.0): return 56.02*mph*stroke*ratio/D     # ft/min
def davis(st,axles,mph=5.0):
    return 0.0 if st<=0 or axles<=0 else (1.3+29.0/(st/axles)+0.045*mph)*st
R_CAR_OLD=1.3+29.0/((14.3/T_PER_ST)/4)+0.045*5      # the vault's "average 14.3 t car" on four axles = 8.89 lb/st
def bench(e,r_car=R_CAR_OLD):
    W,Wd,TE=e['W'],e['Wd'],e['TE']; tend=e.get('tender',0)
    Wst=(W+tend)/ST; Wdst=Wd/ST
    pull=min(TE*speed_factor(piston_speed(5,e['stroke'],e['D'],e.get('ratio',1.0))),0.25*Wd)
    fixed=25*Wdst+davis((W-Wd)/ST,e.get('idle_axles',0))+davis(tend/ST,e.get('tender_axles',4) if tend else 0)
    out=[]
    for g in (1,2,4,6):
        out.append(max(0,(pull-fixed-20*g*Wst)/(20*g+r_car))*T_PER_ST)
    start=(min(TE,0.25*Wd)-20*Wst)/20*T_PER_ST
    return [round(x) for x in out]+[round(start)]
def speeds(e):
    if e.get('ratio'): return None
    k=e['D']/(56.02*e['stroke']); return round(1100*k,1),round(1600*k,1)

if __name__=='__main__':
    old=[  # name, data as in the vault before the sourcing pass, vault row
    ('Porter 8-ton',dict(W=15000,Wd=15000,TE=2916,stroke=12,D=24),(81,45,22,13,125)),
    ("Bell's Gap",dict(W=30000,Wd=30000,TE=5714,stroke=16,D=36,tender=10500+8340+3968),(146,77,31,14,235)),
    ('C-19',dict(W=74260,Wd=64260,TE=19077,stroke=20,D=36.5,idle_axles=1,tender=24000+25020+11905),(429,229,98,49,667)),
    ('Watauga',dict(W=52000,Wd=45000,TE=10259,stroke=18,D=38,idle_axles=1,tender=15500+15012+6615),(271,144,61,30,425)),
    ('K-36',dict(W=187100,Wd=143800,TE=36164,stroke=24,D=44,idle_axles=2,tender=100000),(971,520,227,116,1500)),
    ('K-27 (simple)',dict(W=136850,Wd=104255,TE=27022,stroke=22,D=40,idle_axles=2,tender=84000),(698,372,159,79,1082)),
    ('Uintah',dict(W=246000,Wd=194000,TE=42075,stroke=22,D=42,idle_axles=2),(916,496,223,119,1797)),
    ('Mountaineer',dict(W=62000,Wd=62000,TE=10985,stroke=18,D=39),(300,166,79,46,470)),
    ('Shay A 10',dict(W=20000,Wd=20000,TE=3430,stroke=8,D=20,ratio=2.69),(88,48,23,13,146)),
    ('Shay B 36',dict(W=72000,Wd=72000,TE=16223,stroke=10,D=29,ratio=2.05),(342,189,89,51,703)),
    ('Climax C 55',dict(W=110000,Wd=110000,TE=21031,stroke=14,D=33,ratio=2.25),(570,317,152,89,904)),
    ('Heisler 2T 36',dict(W=72000,Wd=72000,TE=15311,stroke=12,D=33,ratio=2.15),(338,187,88,51,662)),
    ('White Pass 69',dict(W=134360,Wd=124000,TE=31416,stroke=22,D=42,idle_axles=1,tender=32000+33360+16005),(835,454,206,112,1308)),
    ('Bully Boy',dict(W=46000,Wd=39000,TE=8386,stroke=16,D=37,idle_axles=3),(230,127,61,35,359)),
    ]
    print('VALIDATION against the vault table (mine | vault)')
    for n,e,v in old: print(f"{n:16}",bench(e),'|',list(v))
