# Car geometry for cars lacking it (rules derived from the 1917 ORER D&RG and C&S narrow-gauge pages
# and the vault's sourced D&RG wheelbases). All results are estimates unless marked S.
import math
FT=lambda f,i=0: f+i/12
def fmt(x):
    if x is None: return '–'
    f=int(x+1e-9); i=round((x-f)*12)
    if i==12: f+=1; i=0
    return f"{f}' {i}\""
# rules
RB_ADD={'box':FT(3,9),'stock':FT(3,10),'reefer':FT(4,4)}
W_ADD={'box':FT(1,3),'stock':FT(1,3),'reefer':FT(1,7),'gondola':FT(1,4)}
L_ADD={'box':FT(0,6),'stock':FT(0,6),'reefer':FT(6,6),'gondola':FT(1,0)}
FLOOR={'box':3.3,'stock':3.3,'reefer':3.3,'gondola':3.1}
DECK=FT(2,8)          # D&RG 6000-series flat, ORER 1917
FACTOR={'gondola':1.0,'flat':0.87,'box':1.17,'stock':1.17,'reefer':1.44}
LOAD_H=1.2/0.3048     # flats/log cars loaded profile
def wformula(t,tons,L,sides_in=None):
    w=FACTOR[t]*(1630+570*tons+100*L)
    if sides_in is not None: w+=70*(min(sides_in,40)-30)
    return int(round(w/50.0)*50)
def rr(w_lb,axles):
    st=w_lb/2000/axles; return 1.3+29/st
cars=[]
def add(**k): cars.append(k)
# --- Sumpter Valley (ORER 1917 inside dims; rating; year range start)
sv=[('SV box 10 (23 ft 8 in)','box',10,FT(23,8),FT(6,9),FT(5,10),1890,11350),
    ('SV box 10 (12 t)','box',12,FT(23,9),FT(6,8),FT(5,10),1890,12700),
    ('SV box 15 (23 ft 7 in, 14 t)','box',14,FT(23,7),FT(6,9),FT(5,10),1890,14000),
    ('SV box 15 (26 ft 7 in)','box',15,FT(26,7),FT(7,0),FT(5,10),1896,15000),
    ('SV box 15 (29 ft 7 in)','box',15,FT(29,7),FT(7,6),FT(6,6),1906,15350),
    ('SV reefer 15','reefer',15,FT(22,10),FT(6,9),FT(5,9),1890,17950),
    ('SV stock 10','stock',10,FT(26,5),FT(6,10),FT(6,4),1896,11650),
    ('SV stock 10 (12 t)','stock',12,FT(26,4),FT(6,10),FT(6,2),1896,13000),
    ('SV stock 15 (14 t)','stock',14,FT(26,4),FT(6,10),FT(6,2),1896,14300),
    ('SV gondola 20','gondola',20,FT(27,6),FT(7,3),FT(3,0),1896,16200)]
for n,t,tons,li,wi,hi,yr,wold in sv:
    L=li+L_ADD[t]; W=wi+W_ADD[t]
    if t=='gondola': top=FLOOR[t]+hi; sides=hi*12
    else: top=hi+RB_ADD[t]; sides=None
    wn=wformula(t,tons,L,sides)
    add(name=n,t=t,tons=tons,L=L,W=W,H=top,yr=yr,axles=4,w=wn,wold=wold,floor=FLOOR[t],src='rule')
# SV flats (register length = deck = over sills)
svf=[('SV log 10 (22 ft, 12 t)',12,22,FT(6,9),1890,9300),('SV log 15 (22 ft, 14 t)',14,22,FT(6,9),1890,10300),
     ('SV log 15 (22 ft, 15 t)',15,22,FT(6,9),1890,10750),('SV log 10 (26 ft, 12 t)',12,26,FT(6,9),1896,9650),
     ('SV log 15 (26 ft, 14 t)',14,26,FT(6,9),1896,10600),('SV log 15 (26 ft, 15 t)',15,26,FT(6,9),1896,11100),
     ('SV log 10 (26 ft 9 in, 12 t)',12,FT(26,9),FT(6,9),1901,9700),('SV log 15 (26 ft 9 in, 14 t)',14,FT(26,9),FT(6,9),1901,10700),
     ('SV lumber 27 ft 12 t',12,27,FT(6,9),1896,9700),('SV lumber 27 ft 15 t',15,27,FT(7,0),1896,11200),
     ('SV wood flat (30 ft)',14,30,FT(6,9),1906,10950),('SV lumber 30 ft 14 t',14,30,FT(7,0),1906,10950),
     ('SV lumber 30 ft 15 t',15,30,FT(7,0),1906,11450),('SV lumber 30 ft 20 t',20,30,FT(7,6),1906,13950)]
for n,tons,L,W,yr,wold in svf:
    add(name=n,t='flat',tons=tons,L=L,W=W,H=DECK,yr=yr,axles=4,w=wold,wold=wold,src='S (register length)')
# D&RG and others
add(name='Box 10',t='box',tons=10,L=FT(24,1.5),W=FT(7,11),H=FT(9,4),yr=1878,axles=4,w=11400,wold=11400,floor=3.3,src='S (ORER 1917, surviving 24 ft cars)',overall=FT(11,3))
add(name='Flat 10',t='flat',tons=10,L=FT(26,9),W=FT(7,5.5),H=DECK,yr=1878,axles=4,w=8700,wold=8700,src='S length/width; deck from 6000 series')
add(name='Flat 15',t='flat',tons=15,L=FT(26,9),W=FT(7,5.5),H=DECK,yr=1881,axles=4,w=11200,wold=11200,src='S length/width; deck from 6000 series')
add(name='Stock 10 (DSP&P)',t='stock',tons=10,L=26,W=FT(8,1),H=FT(6,2)+RB_ADD['stock'],yr=1881,axles=4,w=11600,wold=11600,floor=3.3,src='est. (width/height as SV stock)')
add(name='Gondola low 10',t='gondola',tons=10,L=22,W=FT(7,0),H=FT(3,0)+FT(1,4),yr=1880,axles=4,w=8550,wold=8550,floor=3.0,src='est. (floor as Gondola low 8)')
add(name='East Broad Top high gondola 7',t='gondola',tons=7,L=14,W=FT(6,10),H=FT(6,4),yr=1873,axles=2,w=7700,wold=7700,floor=3.0,src='S size; 4-wheel wheelbase est.',wb=FT(6,8))
add(name='East Broad Top drop-bottom 7.5',t='gondola',tons=7.5,L=14,W=FT(6,10),H=FT(6,6),yr=1874,axles=2,w=7300,wold=7300,floor=3.0,src='S size; 4-wheel wheelbase est.',wb=FT(6,8))
add(name='Gondola high 15',t='gondola',tons=15,L=27,W=FT(6,10)+W_ADD['gondola'],H=FT(2,8)+3,yr=1881,axles=4,w=13300,wold=13300,floor=FT(2,8),src='S (ORER: 27 ft over sills, floor 2 ft 8 in)')
add(name='Carter log 8',t='flat',tons=8,L=24,W=FT(7,6),H=FT(2,10),yr=1885,axles=4,w=7450,wold=7450,src='CoG only (deck 2 ft 10 in est.)',wbfixed=(FT(19,4),FT(4,4)))
add(name='Oil tank 6,000 gal (steel frame) frame',t='flat',tons=25,L=27,W=FT(6,5),H=FT(3,6),yr=1918,axles=4,w=24150,wold=24150,src='wheelbase only',nocog=True)
rows=[]
for c in cars:
    L=c['L']; ax=c['axles']
    if ax==2:
        tot=c['wb']; rig=c['wb']; tc=None
    elif 'wbfixed' in c:
        tot,rig=c['wbfixed']; tc=tot-rig
    else:
        tot=L-6; rig=FT(4,4) if c['yr']<1887 else FT(4,8); tc=tot-rig
    oc=L+2.5
    w=c['w']; load=c['tons']*2000
    ale=w/ax/2204.6; all_=(w+load)/ax/2204.6
    rre=rr(w,ax); rrl=rr(w+load,ax)
    # CoG empty
    if c.get('nocog'): cog=None
    elif c['t']=='flat': x=c['H']-0.25; cog=0.35*1.0+0.65*x
    else:
        b=c['floor']; x=b+(c['H']-b)/3; cog=0.35*1.0+0.65*x
    fa_e=c['H']*c['W']; fa_l=(c['H']+LOAD_H)*c['W'] if c['t']=='flat' else fa_e
    rows.append((c['name'],fmt(L),fmt(c['W']),fmt(c['H']),fmt(oc),fmt(tot),fmt(rig),
      f"{tc:.1f} ft" if tc else '–',ax,f"{ale:.1f} t",f"{all_:.1f} t",
      f"{rre:.1f} lb/ton ({rre*w/2000:.0f} lb)",f"{rrl:.1f} lb/ton ({rrl*(w+load)/2000:.0f} lb)",
      f"~{cog:.1f} ft" if cog else '–',f"{fa_e:.0f}",f"{fa_l:.0f}",
      (f"{c['wold']:,} → {w:,}" if w!=c['wold'] else f"{w:,}"),c['src']))
hdr=['Car','Length over sills','Width','Body height','Over couplers','Total wheelbase','Rigid wheelbase','Truck centers','Axles','Axle load, empty','Axle load, loaded','Rolling resistance, empty','Rolling resistance, loaded','CoG, empty','Frontal area empty (sq ft)','Frontal area loaded','Empty weight (lb)','Basis']
import json; json.dump({'hdr':hdr,'rows':rows},open('/home/claude/geom/rows.json','w'))
print('| '+' | '.join(hdr)+' |'); print('|'+'---|'*len(hdr))
for r in rows: print('| '+' | '.join(map(str,r))+' |')
