# Patch Car Prototypes, Rolling Stock and two source transcriptions (2026-12-05, car geometry)
import re,sys
BASE=sys.argv[1]
def F(f,i=0): return f+i/12
def fmt(x):
    f=int(x+1e-9); i=round((x-f)*12)
    if i==12: f+=1; i=0
    return f"{f}' {i}\""
def rr(w,ax): return 1.3+29/(w/2000/ax)
def derived(name,ax,tc,w,tons,cog):
    load=tons*2000
    ale=w/ax/2204.6; all_=(w+load)/ax/2204.6
    e=rr(w,ax); l=rr(w+load,ax)
    tcs=f"{tc:.1f} ft" if tc else '–'
    return f"| {name} | {ax} | {tcs} | {ale:.1f} t | {all_:.1f} t | {e:.1f} lb/ton ({e*w/2000:.0f} lb) | {l:.1f} lb/ton ({l*(w+load)/2000:.0f} lb) | {('~%.1f ft'%cog) if cog else '–'} |"
def cog_body(floor,top): return 0.35*1.0+0.65*(floor+(top-floor)/3)
def cog_flat(deck): return 0.35*1.0+0.65*(deck-0.25)
DECK=F(2,8)
E='(est., 2026-12-05 rule)'
# ---------- main-table updates: name -> {col: value}; cols 3 L,4 W,5 H,6 weight,8 total wb,9 rigid wb,11 flags(append)
M={}; D={}; OC={}
def sv_cov(name,t,tons,li,wi,hi,wold,wnew,yr):
    rb_add={'box':F(3,9),'stock':F(3,10),'reefer':F(4,4)}[t]
    l_add={'box':F(0,6),'stock':F(0,6),'reefer':F(6,6)}[t]
    w_add={'box':F(1,3),'stock':F(1,3),'reefer':F(1,7)}[t]
    ov_add=F(1,9) if t=='reefer' else F(1,11)
    L=li+l_add; W=wi+w_add; RB=hi+rb_add; OV=RB+ov_add
    tot=L-6; rig=F(4,8); tc=tot-rig
    M[name]={3:f"{fmt(L)} outside {E}",4:f"{fmt(W)} at eaves {E}",5:f"{fmt(RB)} running board, {fmt(OV)} overall {E}",
             6:f"{wnew:,} lb (formula, outside length)",8:f"{fmt(tot)} {E}",9:f"{fmt(rig)} {E}",
             11:f"inside {fmt(li)} × {fmt(wi)} × {fmt(hi)} (1917 register)"}
    D[name]=derived(name,4,tc,wnew,tons,cog_body(3.3,RB)); OC[name]=fmt(L+2.5)+" (est.)"
sv_cov('SV box 10 (23 ft 8 in)','box',10,F(23,8),F(6,9),F(5,10),11350,11400,1890)
sv_cov('SV box 10 (12 t)','box',12,F(23,9),F(6,8),F(5,10),12700,12750,1890)
sv_cov('SV box 15 (23 ft 7 in, 14 t)','box',14,F(23,7),F(6,9),F(5,10),14000,14050,1890)
sv_cov('SV box 15 (26 ft 7 in)','box',15,F(26,7),F(7,0),F(5,10),15000,15100,1896)
sv_cov('SV box 15 (29 ft 7 in)','box',15,F(29,7),F(7,6),F(6,6),15350,15450,1906)
sv_cov('SV reefer 15','reefer',15,F(22,10),F(6,9),F(5,9),17950,18900,1890)
sv_cov('SV stock 10','stock',10,F(26,5),F(6,10),F(6,4),11650,11750,1896)
sv_cov('SV stock 10 (12 t)','stock',12,F(26,4),F(6,10),F(6,2),13000,13050,1896)
sv_cov('SV stock 15 (14 t)','stock',14,F(26,4),F(6,10),F(6,2),14300,14400,1896)
M['SV box 15 (29 ft 7 in)'][11]+="; about 30 ft 1 in outside, accepted (2026-12-05)"
# SV gondola
L=F(28,6); M['SV gondola 20']={3:f"{fmt(L)} outside {E}",4:f"8' 7\" over sides {E}",5:f"3' 0\" sides (6' 1\" top; floor 3' 1\") {E}",6:"16,300 lb (formula, outside length)",8:f"22' 6\" {E}",9:f"4' 8\" {E}",11:"inside 27' 6\" × 7' 3\" × 3' 0\" (1917 register)"}
D['SV gondola 20']=derived('SV gondola 20',4,22.5-F(4,8),16300,20,cog_body(F(3,1),F(6,1))); OC['SV gondola 20']="31' 0\" (est.)"
# SV flats
svf=[('SV log 10 (22 ft, 12 t)',12,22,9300),('SV log 15 (22 ft, 14 t)',14,22,10300),('SV log 15 (22 ft, 15 t)',15,22,10750),
 ('SV log 10 (26 ft, 12 t)',12,26,9650),('SV log 15 (26 ft, 14 t)',14,26,10600),('SV log 15 (26 ft, 15 t)',15,26,11100),
 ('SV log 10 (26 ft 9 in, 12 t)',12,F(26,9),9700),('SV log 15 (26 ft 9 in, 14 t)',14,F(26,9),10700),
 ('SV lumber 27 ft 12 t',12,27,9700),('SV lumber 27 ft 15 t',15,27,11200),('SV wood flat (30 ft)',14,30,10950),
 ('SV lumber 30 ft 14 t',14,30,10950),('SV lumber 30 ft 15 t',15,30,11450),('SV lumber 30 ft 20 t',20,30,13950)]
for n,tons,L,w in svf:
    tot=L-6; M[n]={5:f"2' 8\" deck {E}",8:f"{fmt(tot)} {E}",9:f"4' 8\" {E}"}
    D[n]=derived(n,4,tot-F(4,8),w,tons,cog_flat(DECK)); OC[n]=fmt(L+2.5)+" (est.)"
# D&RG and others
M['Box 10']={3:"24' 1½\" (1917 register)",4:"7' 11\" at eaves (1917 register)",5:"9' 4\" running board, 11' 3\" overall (1917 register)",8:f"18' 2\" {E}",9:f"4' 4\" {E}"}
D['Box 10']=derived('Box 10',4,F(18,2)-F(4,4),11400,10,cog_body(3.3,F(9,4))); OC['Box 10']="26' 8\" (est.)"
for n,tons,w in (('Flat 10',10,8700),('Flat 15',15,11200)):
    M[n]={5:f"2' 8\" deck {E}",8:f"20' 9\" {E}",9:f"4' 4\" {E}"}
    D[n]=derived(n,4,F(20,9)-F(4,4),w,tons,cog_flat(DECK)); OC[n]="29' 3\" (est.)"
M['Stock 10 (DSP&P)']={4:f"8' 1\" at eaves {E}",5:f"10' 0\" running board, 11' 11\" overall {E}",8:f"20' 0\" {E}",9:f"4' 4\" {E}"}
D['Stock 10 (DSP&P)']=derived('Stock 10 (DSP&P)',4,20-F(4,4),11600,10,cog_body(3.3,10)); OC['Stock 10 (DSP&P)']="28' 6\" (est.)"
M['Gondola low 10']={8:f"16' 0\" {E}",9:f"4' 4\" {E}"}
D['Gondola low 10']=derived('Gondola low 10',4,16-F(4,4),8550,10,cog_body(3.0,F(4,4))); OC['Gondola low 10']="24' 6\" (est.)"
for n,w,tons,top in (('East Broad Top high gondola 7',7700,7,F(6,4)),('East Broad Top drop-bottom 7.5',7300,7.5,F(6,6))):
    M[n]={8:"6' 8\" (est., as the D&RG 14 ft 4-wheel car)",9:"6' 8\" (est.)"}
    D[n]=derived(n,2,None,w,tons,cog_body(3.0,top)); OC[n]="16' 6\" (est.)"
M['Gondola high 15']={4:"8' 0\" outside (6' 10\" inside; 1917 register)",5:"3' 0\" sides (floor 2' 8\", 1917 register)",8:f"21' 0\" {E}",9:f"4' 4\" {E}"}
D['Gondola high 15']=derived('Gondola high 15',4,21-F(4,4),13300,15,cog_body(F(2,8),F(5,8)))
# register heights and widths for series printed in the 1917 register
M['Box 20']={2:"D&RG 30-ft 20-ton box (Ohio Falls 1895–96, D&RG/ACF 1902), Nos. 4100–4549 and 4900–4999 (corrected 2026-12-05: Nos. 4000–4099 were 27 ft 6 in cars, 1917 register)",
  4:"8' 2\" at eaves (1917 register)",5:"9' 4\" running board, 11' 3\" overall (1917 register)"}
D['Box 20']=derived('Box 20',4,19.3333,17500,20,cog_body(3.3,F(9,4)))
M['Box 25 (AC&F)']={4:"8' 4¼\" at eaves (1917 register)",5:"10' 1¾\" running board, 12' 0¾\" overall (1917 register)"}
D['Box 25 (AC&F)']=derived('Box 25 (AC&F)',4,F(24,6)-F(4,8),21800,25,cog_body(3.3,F(10,1.75)))
M['Stock 25']={4:"8' 10\" at eaves (1917 register)",5:"10' 0¾\" running board, 12' 0¾\" overall (1917 register)"}
D['Stock 25']=derived('Stock 25',4,F(24,6)-F(4,8),21700,25,cog_body(3.3,F(10,0.75)))
for n in ('Box 8','Box 10 (St. Charles)'):
    M[n]={5:"9' 4\" running board, 11' 3\" overall (est., as the register's 24 ft D&RG cars)"}
D['Box 8']=derived('Box 8',4,13.6667,10000,8,cog_body(3.3,F(9,4)))
D['Box 10 (St. Charles)']=derived('Box 10 (St. Charles)',4,F(18,6)-F(4,4),11400,10,cog_body(3.3,F(9,4)))
M['Reefer 10']={5:f"9' 10\" running board, 11' 7\" overall {E}"}
M['Reefer 20']={5:"10' 8\" running board, 12' 5\" overall (est.)",11:"inside 23' 10\" × 6' 10\" × 6' 4\" (1917 register; ice bunkers take the rest of the length)"}
M['Flat 20']={4:"7' 5½\" (1917 register)",5:"2' 8\" deck (1917 register; was a chosen 3' 3\")"}
D['Flat 20']=derived('Flat 20',4,19.3333,13950,20,cog_flat(DECK))
M['Gondola medium 20']={4:"8' 0\" outside (1917 register)",5:"2' 6\" sides (floor 2' 8\", 1917 register)"}
D['Gondola medium 20']=derived('Gondola medium 20',4,19.3333,16050,20,cog_body(F(2,8),F(5,2)))
for n in ('Gondola high 25','Drop-bottom 25'):
    M[n]={4:"8' 3\" outside (1917 register)",5:"6' 9\" top of sides, 7' 3\" overall (floor 3' 5\", 1917 register)"}
    D[n]=derived(n,4,F(26,0)-F(4,8),20700,25,cog_body(F(3,5),F(6,9)))
M['Drop-bottom 25 with racks']={4:"8' 4\" outside (1917 register)"}
# tanks: wheelbases from their flats
for n in ('Oil tank 2,000 gal','Water tank 2,000 gal','Coffin tank 3,000 gal (oil)','Water tank 3,000 gal'):
    M[n]={8:f"20' 9\" {E}",9:f"4' 4\" {E}"}
for n in ('Oil tank 6,000 gal (steel frame)','Water tank 6,000 gal (steel frame)'):
    M[n]={8:f"21' 0\" {E}",9:f"4' 8\" {E}"}
TC={'Oil tank 2,000 gal':'16.4 ft','Water tank 2,000 gal':'16.4 ft','Coffin tank 3,000 gal (oil)':'16.4 ft','Water tank 3,000 gal':'16.4 ft',
    'Oil tank 6,000 gal (steel frame)':'16.3 ft','Water tank 6,000 gal (steel frame)':'16.3 ft','Carter log 8 CoG':'~2.0 ft'}
# ---------- apply to Car Prototypes
p=BASE+'/03-Content/Car Prototypes.md'; t=open(p,encoding='utf-8').read()
lines=t.split('\n'); seenM=set(); seenD=set(); sec=None
for i,ln in enumerate(lines):
    if ln.startswith('## '): sec=ln
    if not ln.startswith('| '): continue
    cells=[c.strip() for c in ln.strip().strip('|').split('|')]
    name=cells[0]
    if sec is None and name in M and len(cells)==12:
        for k,v in M[name].items():
            if k==11: cells[11]=(cells[11]+'; ' if cells[11] else '')+v
            else: cells[k]=v
        lines[i]='| '+' | '.join(cells)+' |'; seenM.add(name)
    elif sec and sec.startswith('## Derived') and len(cells)==8:
        if name in D: lines[i]=D[name]; seenD.add(name)
        elif name in TC: cells[2]=TC[name]; lines[i]='| '+' | '.join(cells)+' |'; seenD.add(name)
        elif name=='Carter log 8': cells[7]='~2.0 ft'; lines[i]='| '+' | '.join(cells)+' |'; seenD.add(name)
print('main missing:',set(M)-seenM); print('derived missing:',(set(D)|set(TC)-{'Carter log 8 CoG'})-seenD)
t='\n'.join(lines)
# over-couplers: replace note and append rows before Box 5? append at end of table (before blank line after Crane, heavy row)
old_note="*Old names replaced 2026-12-03. Cars added on 2026-12-02 (the Sumpter Valley cars, Flat 10 and 15, Box 10, Gondola low 10, Stock 10) have no over-coupler length yet; add about 2 ft 6 in to the body length as a working figure.*"
assert old_note in t
t=t.replace(old_note,"*Old names replaced 2026-12-03. Cars added on 2026-12-02 filled in 2026-12-05: length over sills + 2 ft 6 in (the margin on the D&RG cars above), with outside lengths from the rules under \"Outside sizes and wheelbases\" (estimates).*")
anchor='| Crane, heavy (Derrick OZ) | 30\' 8" (car body; boom overhangs) |'
assert anchor in t
add='\n'.join(f"| {n} | {v} |" for n,v in OC.items())
t=t.replace(anchor,anchor+'\n'+add)
# derived-values note
old_d="*Axle loads and rolling resistance recalculated 2026-12-03 from the current weights and ratings; truck centers and centers of gravity are the earlier figures (none yet for the cars added on 2026-12-02).*"
assert old_d in t
t=t.replace(old_d,"*Axle loads and rolling resistance recalculated 2026-12-03 from the current weights and ratings. 2026-12-05: truck centers and centers of gravity added for the cars added on 2026-12-02 and the tank cars, and recalculated where the 1917 register changed a height (body height = running board; floors and decks from the register); the two East Broad Top cars corrected to 2 axles (4-wheel cars). Centre of gravity keeps the rule above: body from the floor (about 3.3 ft for covered cars, the register's floor for gondolas) to the running board or top of sides.*")
# new section with rules, before "## Derived values"
rules="""## Outside sizes and wheelbases (2026-12-05)

The 1917 Official Railway Equipment Register prints inside and outside sizes for the D&RG and Colorado & Southern narrow-gauge cars (23 measured pairs; transcriptions in `06-Production/Working Record/Sources/orer_1917_tables.md` and `car_outside_dimensions.md`). The differences are steady by car type, so outside sizes for cars whose records give inside sizes only (the Sumpter Valley cars) are worked out from them. **These are estimates**; a car's own printed figures always win.

| Type | Outside length (over end sills) | Width | Height | Pairs |
|---|---|---|---|---|
| Box, stock | inside + 6 in | at eaves: inside + 1 ft 3 in | running board: inside + 3 ft 9 in (box), 3 ft 10 in (stock); overall: running board + 1 ft 11 in | 12 |
| Reefer | inside + 6 ft 6 in (ice bunkers at each end; inside length is measured between them) | inside + 1 ft 7 in | running board: inside + 4 ft 4 in; overall: running board + 1 ft 9 in | 3 |
| Gondola | inside + 1 ft (+2 ft on some) | over sides: inside + 1 ft 4 in | floor about 3 ft 1 in (register 2 ft 8 in – 3 ft 5 in) | 14 |
| Flat, log, lumber | register length is the deck | register width | deck 2 ft 8 in (D&RG 6000 series) | – |
| Wheelbase, 8-wheel cars | total = length over sills − 6 ft (the D&RG cars above: −5 ft 6 in to −6 ft) | trucks 4 ft 4 in before 1887, 4 ft 8 in from 1887 | truck centers = total − truck wheelbase; over couplers = over sills + 2 ft 6 in | 19 |

**Heights (decided 2026-12-05):** a car's height in this note is its **body height**: the running board for covered cars (top of the body), top of sides for gondolas, deck for flats. **Overall height** (top of the brake staff) is recorded beside it for clearances. Register values replaced the earlier rounded heights of Box 20, Box 25 and Stock 25 and the chosen 3 ft 3 in deck of Flat 20.

"""
anchor2='## Derived values (calculated)'
assert anchor2 in t
t=t.replace(anchor2,rules+anchor2,1)
open(p,'w',encoding='utf-8').write(t); print('Car Prototypes written')
# ---------- Rolling Stock
p=BASE+'/03-Content/Rolling Stock.md'; t=open(p,encoding='utf-8').read()
reps=[("| 11,350 / 12,700 F |","| 11,400 / 12,750 F |"),
("| SV box 15 (23 ft 7 in, 14 t) | 10 | 1890–95 | 14,000 F |","| SV box 15 (23 ft 7 in, 14 t) | 10 | 1890–95 | 14,050 F |"),
("| SV box 15 (26 ft 7 in) | 12 | 1896–1900 | 15,000 F |","| SV box 15 (26 ft 7 in) | 12 | 1896–1900 | 15,100 F |"),
("| SV box 15 (29 ft 7 in) | 20 | 1906–10 | 15,350 F | volume is an estimate; placed one year later than its range |","| SV box 15 (29 ft 7 in) | 20 | 1906–10 | 15,450 F | volume is an estimate (the register prints none); placed one year later than its range; about 30 ft 1 in outside, accepted |"),
("| SV reefer 15 | 9 | 1890–95 | 17,950 F | 22 ft 10 in, 886 cu ft |","| SV reefer 15 | 9 | 1890–95 | 18,900 F | 22 ft 10 in inside (about 29 ft 4 in outside, with ice bunkers), 886 cu ft |"),
("| 11,650 / 13,000 F | 26 ft 5 in / 26 ft 4 in |","| 11,750 / 13,050 F | 26 ft 5 in / 26 ft 4 in inside |"),
("| SV stock 15 (14 t) | 12 | 1896–1900 | 14,300 F | 26 ft 4 in |","| SV stock 15 (14 t) | 12 | 1896–1900 | 14,400 F | 26 ft 4 in inside |"),
("| SV gondola 20 | 13 | 1896–1900 | 16,200 F | 27 ft 6 in |","| SV gondola 20 | 13 | 1896–1900 | 16,300 F | 27 ft 6 in inside |"),
("| Reefer 20 | 18 | 1908 | 24,400 R | D&RGW 28 ft 10 in, 1,031 cu ft |","| Reefer 20 | 18 | 1908 | 24,400 R | D&RGW 30 ft (23 ft 10 in inside), 1,031 cu ft |"),
("The formula never changes a recorded weight; formula weights are estimates.","The formula never changes a recorded weight; formula weights are estimates. **Length in the formula is the outside length** (over end sills); for the Sumpter Valley cars, whose register entries give inside sizes only, it comes from the rules in [[Game Projects/Railroad Game/03-Content/Car Prototypes|Car Prototypes]] (2026-12-05).")]
for a,b in reps:
    n=t.count(a); assert n==1,(a,n); t=t.replace(a,b)
open(p,'w',encoding='utf-8').write(t); print('Rolling Stock written')
# ---------- source transcriptions
p=BASE+'/06-Production/Working Record/Sources/orer_1917_tables.md'; t=open(p,encoding='utf-8').read()
a="Refrigerator 32-81 | 28'10\" x 6'10\" x 6'4\" | – | 1,031 | 40,000 lb | 50"
assert t.count(a)==1; t=t.replace(a,"Refrigerator 32-81 | 23'10\" x 6'10\" x 6'4\" | – | 1,031 | 40,000 lb | 50 (corrected 2026-12-05 from 28'10\": both 1917 scans and the 1923 roster read 23'10\"; 1,031 cu ft only fits 23'10\")")
open(p,'w',encoding='utf-8').write(t)
p=BASE+'/06-Production/Working Record/Sources/drgw_1923_roster.md'; t=open(p,encoding='utf-8').read()
a="Refrigerator 32-81 | 50 | 40,000 | 24,400 | 28'10½\" x 6'9½\" x 6'3½\" (length printed unclear in text layer; register gives 28'10\")"
assert t.count(a)==1; t=t.replace(a,"Refrigerator 32-81 | 50 | 40,000 | 24,400 | 23'10⅛\" x 6'9⅞\" x 6'3 15/16\" (checked on the page picture 2026-12-05; the register also gives 23'10\")")
open(p,'w',encoding='utf-8').write(t); print('sources fixed')
