"""Factory trades and later goods (2026-12-06, night; best-shot draft, not agreed).
Vehicles (Stagecoach, Automobile) keep their fixed historic prices; their recipes set input demand only."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import v9
v8=v9.v8; v7=v8.v7; v4=v8.v4; L15=v8.L15; W=v8.W
S=v7.setR
# Cooperage: oak staves and heads + iron hoops; a 31-gal barrel ~ 50-90 lb
S('Barrels',({'Lumber':5},{'Pig Iron':0.4},{'Barrels':4},{}))   # hoops about a tenth of the barrel's weight: minor ingredient
# Furniture Works: hardwood with offcut losses; hardware as a minor ingredient
S('Furniture',({'Lumber':3},{'Pig Iron':0.1},{'Furniture':2},{}))
# Implement Works: steel shares and moldboards, wood beams and handles
S('Farm Implements',({'Steel Billet':2,'Lumber':1},{},{'Farm Implements':2},{}))   # steel shares and moldboards, wood beams and handles; forging and offcut losses
# Brass Works: about 70/30 copper/zinc; zinc ore stands in for spelter, so the works smelts it
S('Brass Goods',({'Copper Ingots':7,'Zinc':6,'Coal':1},{},{'Brass Goods':7},{}))   # fittings, valves, lamps: zinc ore about half metal, melting losses
v4.GROUND['Zinc']={'Timber':1}
# Sheep Ranch (later): Hay + Water -> Wool (fast) + Sheep (slow)
S('Wool',({'Hay Bales':6,'Water':2},{},{'Wool':1,'Sheep':2},{'Wool':1,'Sheep':0.5}))
# Cotton Farm (later): like the Grain Farm
S('Cotton',({'Seeds':1,'Water':4},{},{'Cotton':1},{}))   # lint yield per acre about a quarter of grain's
# Textile Mill: greasy wool scours to about half; cotton loses about a tenth
S('Cloth',({'Wool':2,'Coal':1},{},{'Cloth':1},{}))
v4.G.update({'Barrels':'Manufactures','Furniture':'Manufactures','Farm Implements':'Manufactures','Brass Goods':'Manufactures',
             'Zinc':'Mines','Wool':'Animals','Sheep':'Animals','Cotton':'Agriculture','Cloth':'Manufactures'})
L15.update({'Barrels':9,'Furniture':4,'Farm Implements':9,'Brass Goods':12,'Zinc':13,'Wool':9,'Sheep':5,'Cotton':10,'Cloth':8})
FIXED={'Stagecoach':(1200,1.13),'Automobile':(2800,1.13)}   # $ each, t each
if __name__=='__main__':
    P=v8.full_prices()
    for g in ['Barrels','Furniture','Farm Implements','Brass Goods','Zinc','Wool','Sheep','Cotton','Cloth','Lumber','Pig Iron','Steel Billet','Copper Ingots']:
        print(f"{g:16s} ${P[g]:6.0f}/t ${P[g]*L15.get(g,0):7.0f}/car")
    for n,r,s,c,t in v4.checks(P):
        if any(k in n for k in ['Barrels','Furniture','Implements','Brass','Wool','Cotton','Cloth']):
            fl=('' if 0.8<=r<=2.0 else ' REC')+('' if 1.25<=s<=2.5 else ' STEP')+('' if (c is None or c>1) else ' CAR')
            print(f"{n:22s} rec {r:4.2f} step {s:5.2f} car {c and round(c,2)} t-in/t-out {t:4.2f}{fl}")
    # cotton path for cloth at a swap amount matching wool's path value
    wool_path=2*P['Wool']; print('cotton path at 2 t per cloth',round(2*P['Cotton'])); print('wool path per cloth',round(wool_path),'cotton t for same value',round(wool_path/P['Cotton'],2))
    for v,(p,t) in FIXED.items():
        print(v, f"${p} each, ${p/t:.0f}/t, ${p*2} per flat (2 a car)")
    # input value per vehicle
    print('coach inputs per coach $', round((3*P['Lumber']+1*P['Timber']+1*P['Pig Iron'])/4), ' auto inputs per auto $', round((3*P['Steel Beams']+2*P['Pig Iron']+0.2*P['Copper Sheets'])/5))

# --- 2026-12-07: vehicles through the model with a craft factor x10 (user), replacing FIXED ---
S('Stagecoach',({'Lumber':3,'Timber':1,'Pig Iron':1},{},{'Stagecoach':4},{}))
S('Automobile',({'Steel Beams':3,'Pig Iron':2},{'Copper Sheets':0.2},{'Automobile':5},{}))
v4.G.update({'Stagecoach':'Manufactures','Automobile':'Manufactures'})
L15.update({'Stagecoach':2.26,'Automobile':2.26})      # 2 a flat at about 1.13 t each
CRAFT={'Stagecoach':10,'Automobile':10}
def final_prices():
    P=v8.full_prices()
    for g,x in CRAFT.items(): P[g]*=x
    return P
BANDS={**{k:b for k,(g,b) in v9.MAIN.items()},'Cooperage':'Seasonal','Furniture Works':'Slow','Implement Works':'Slow','Brass Works':'Slow',
       'Coach Works':'Slow','Automobile Works':'Slow','Sheep Ranch':'Very slow','Cotton Farm':'Seasonal','Textile Mill':'Very slow','Dairy: Cheese':'capped, about 1 car a season','Soap Works':'capped, about 1 car a season'}

# --- 2026-12-07: Produce Farm (later goods settled) ---
S('Produce',({'Seeds':1,'Water':1},{},{'Produce':1},{}))
v4.G['Produce']='Agriculture'; L15['Produce']=13
OFFMAP={'Explosives':150}   # transfer stations only; set by hand

# --- 2026-12-07 evening: hogs (Freight cars handoff) ---
L15['Hogs']=4.3                                   # single deck, about 42 hogs in an SV stock car (15-ton class)
S('Hogs',({'Grain':3,'Water':1},{},{'Hogs':1},{}))  # starting weight counted, as for cattle

# --- 2026-12-07 evening: Textile Mill, Sheep Ranch, Fibre class (Cotton or Flax) ---
S('Wool',({'Hay Bales':6,'Water':1},{},{'Wool':1,'Sheep':1},{'Wool':2,'Sheep':1}))  # value split 2:1 toward wool
S('Cotton',({'Seeds':2,'Water':8},{},{'Cotton':1},{}))   # 'Cotton' here is the Fibre class (Cotton or Flax)
# Cloth stays priced on its Wool path (2 Wool + 1 Coal = 2 Heat); Fibre path 1.5 Fibre + 2 Heat is about 10% cheaper
BANDS.update({'Sheep Ranch':'Seasonal','Cotton Farm':'Seasonal','Textile Mill':'Seasonal'})
