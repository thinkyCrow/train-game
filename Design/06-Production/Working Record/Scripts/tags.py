"""Performance tags on the 55 as-built engines (Engines and tenders chat, 2026-12-05).
Rules (Engine Data, 'Size classes and tags'): tag the engines beyond one standard deviation (population SD)
of the spread; rod vs rod, geared vs geared; geared engines count once per model family (members averaged,
the tag then applies to every member); normalized measures across the roster; Tractive within size class;
Fast / Slow: rod engines, within S and M; Stable / Tippy within S, M and L (XL excluded).
Measures:
  Powerful      hp per tonne of engine: Cole's maximum evaporation / 27 lb per hp-hour, / engine weight (high)
  Tractive      rated tractive effort, Engine Data (high, within class)
  Grippy/Slippery factor of adhesion, Engine Data (high = Grippy, low = Slippery)
  Efficient     fuel burned per hour at typical pace / the engine's yardstick train (kg per hour per tonne; low),
                compared within fuel type (coal with coal, wood with wood) as well as rod / geared; typical pace =
                25% (coal) / 20% (wood) of Cole's maximum evaporation, fuel = steam / 6.75 or / 3, K-27 x 0.78
  (The K-27 gets no steamer tag: as a compound, heating surface / all cylinders understates its steaming.)
  Strong-/Shy-steamer heating surface / cylinder volume, Engine Data derived values (high / low)
  Fast/Slow     speed holding the engine's yardstick train (70% of its 2% benchmark) on 1%, with air drag
                (airdrag.py model, full Cole output); capped at practical speed, which no engine reaches
Also: a tag needs the engine at least 5% from its group's mean as well as beyond 1 SD (MINDIFF).
  Nimble        practicable curve radius, Engine Data 'Curve limits' (low)
  Short range   hours between stops at typical pace = min(water, fuel) with the carried shares (low)
  Stable/Tippy  half gauge (18 in) / centre-of-gravity height (high / low)"""
import sys, os, re, statistics as st
sys.dont_write_bytecode=True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import endurance, airdrag
from b2 import bench
AREAS=airdrag.engine_areas()
from b2 import evap
from new import E as E0
from dunkirk_gilbert import NEW
NEWD={**{x[1]:x[4] for x in E0}, **{n:dict(v) for n,v in NEW.items()}}
ED=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','03-Content','Engine Data.md')
PP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','03-Content','Purchase Prices.md')
# key, Engine Data main-table prefix, new.py name, family (geared), CG in, practicable radius ft, tender store-name key
R=[("Porter 0-4-0ST","Porter 0-4-0ST","Porter starter (1874)",None,41,17,None),
("Bell's Gap No. 1","Bell's Gap","Bell's Gap No. 1",None,46,90,"Bell's Gap No. 1"),
("Eureka","*Eureka*","Eureka",None,48,28,"*Eureka*"),
("Bully Boy","NPC *Bully Boy*","Bully Boy",None,47,53,None),
("San Juan","Mason Bogie 2-6-6T","San Juan",None,51,26,None),
("Glenbrook","Baldwin 8-20 D","Glenbrook",None,49,97,"*Glenbrook*"),
("Mountaineer","D&RG *Mountaineer*","Mountaineer",None,44,18,None),
("DSP&P No. 51","DSP&P No. 51","DSP&P No. 51",None,50,70,"DSP&P No. 51"),
("Candelaria","C&C *Candelaria*","Candelaria",None,48,28,"C&C *Candelaria*"),
("Watauga","ET&WNC *Watauga*","Watauga",None,48,72,"ET&WNC *Watauga*"),
("C-19","D&RG C-19","C-19",None,55,72,"D&RG C-19"),
("Brooks U&N 2-6-0","Brooks 2-6-0","Brooks U&N",None,50,79,"Brooks U&N 2-6-0"),
("C-16","D&RG C-16","C-16",None,52,70,"D&RG C-16"),
("Unaka","ET&WNC *Unaka*","Unaka",None,51,70,"ET&WNC *Unaka*"),
("Dunkirk 7-ton","Dunkirk, 7-ton","Dunkirk 7-ton","Dunkirk",41,17,None),
("T-12","D&RG T-12","T-12",None,54,66,"D&RG T-12"),
("Shay A 10-ton","Shay A, 10-ton","Shay A 10-ton","Shay A",40,20,None),
("Shay A 18-ton","Shay A, 18-ton","Shay A 18-ton","Shay A",45,33,None),
("Belleville","C&C *Belleville*","Belleville",None,49,28,"C&C *Belleville*"),
("DSP&P Cooke 2-6-0","DSP&P Cooke","Cooke 2-6-0",None,51,81,"DSP&P Cooke 2-6-0"),
("BRB&L No. 5","Mason Bogie 2-4-4T","BRB&L No. 5",None,50,25,None),
("General Vallejo","*General Vallejo*","General Vallejo",None,49,27,"*General Vallejo*"),
("SV 10-26-E","Baldwin 10-26-E","SV 10-26-E",None,53,72,"SV Baldwin 10-26-E"),
("Gilbert 12-ton","Gilbert Class A, 12-ton","Gilbert Class A 12-ton","Gilbert",43,33,None),
("Gilbert 15-ton","Gilbert Class A, 15-ton","Gilbert Class A 15-ton","Gilbert",43,33,None),
("Maine Forney","Maine 2-ft Forney","Maine Forney",None,38,19,None),
("C-18","D&RG C-18","C-18",None,54,70,"D&RG C-18"),
("Climax C 50-ton","Climax C, 50-ton","Climax three-truck 50-ton","Climax C",55,73,None),
("Brooks B-4F","Brooks B-4F","Brooks B-4F",None,54,72,"Brooks B-4F"),
("RGS 20","RGS 20","RGS 20",None,57,68,"RGS 20"),
("K-27","D&RG K-27","K-27 (compound, as built)",None,61,69,"D&RG K-27"),
("White Pass No. 69","White Pass No. 69","White Pass No. 69",None,59,74,"White Pass No. 69"),
("Heisler 36-ton","Heisler 2-truck, 36-ton","Heisler 36-ton","Heisler",48,43,None),
("Heisler 42-ton","Heisler 2-truck, 42-ton","Heisler 42-ton","Heisler",50,45,None),
("Heisler 50-ton","Heisler 2-truck, 50-ton","Heisler 50-ton","Heisler",52,48,None),
("Porter 0-4-2T","H.K. Porter 0-4-2T","Porter 0-4-2T (1908)",None,42,50,None),
("EBT No. 12","EBT Mikado No. 12","EBT No. 12",None,56,61,"EBT No. 12"),
("Shay A 13-ton","Shay A, 13-ton","Shay A 13-ton","Shay A",43,33,None),
("Shay B 36-ton","Shay B, 36-ton","Shay B 36-ton","Shay B",50,50,None),
("Shay B 42-ton","Shay B, 42-ton","Shay B 42-ton","Shay B",52,50,None),
("B&SR No. 7","Bridgton & Saco","B&SR No. 7",None,40,21,None),
("SV No. 18","Sumpter Valley No. 18","SV No. 18",None,61,70,"SV No. 18"),
("Tweetsie No. 12","Tweetsie No. 12","Tweetsie No. 12",None,56,72,"Tweetsie No. 12"),
("SV No. 19","Sumpter Valley No. 19","SV No. 19",None,62,153,"SV No. 19"),
("Shay B 50-ton","Shay B, 50-ton","Shay B 50-ton","Shay B",54,50,None),
("K-28","D&RGW K-28","K-28",None,62,167,"D&RGW K-28"),
("Climax A 18-ton","Climax A, 18-ton","Climax A 18-ton","Climax A",43,34,None),
("Climax A 22-ton","Climax A, 22-ton","Climax A 22-ton","Climax A",45,35,None),
("Climax B 35-ton","Climax B, 35-ton","Climax B 35-ton","Climax B",49,41,None),
("Climax B 40-ton","Climax B, 40-ton","Climax B 40-ton","Climax B",51,43,None),
("Climax B 45-ton","Climax B, 45-ton","Climax B 45-ton","Climax B",53,47,None),
("K-36","D&RGW K-36","K-36",None,66,167,"D&RGW K-36"),
("Shay 70-3","Lima Shay 70-3","West Side Lumber Shay 70-3","Shay 70-3",65,67,None),
("Uintah Nos. 50/51","Uintah Nos. 50/51","Uintah Nos. 50/51",None,65,43,None),
("K-37","D&RGW K-37","K-37",None,67,167,"D&RGW K-37")]
txt=open(ED,encoding='utf-8').read().splitlines()
def rows(start_hdr):
    i=next(k for k,l in enumerate(txt) if l.startswith(start_hdr)); out=[]
    for l in txt[i+2:]:
        if not l.startswith('|'): break
        out.append([c.strip() for c in l.strip('|').split(' | ')])
    return out
main=rows('| Engine | Level (year) | Size |'); der=rows('| Engine | Axles (total / driving)')
num=lambda s: float(re.sub(r'[^\d.]','',s.split('(')[0].replace(',','')) or 'nan')
def find(tab,pfx):
    m=[r for r in tab if r[0].startswith(pfx)]; assert len(m)==1,(pfx,len(m)); return m[0]
pp=open(PP,encoding='utf-8').read()
def tender(key):
    m=re.search(r'^\| '+re.escape(key)+r' \| [^\n]*?\(([\d.]+) t / ([\d,]+) gal\)',pp,re.M); assert m,key
    return float(m.group(1)), float(m.group(2).replace(',',''))
END={x[1]:min(x[5],x[6]) for x in endurance.run()}
D=[]
for key,mp,nn,fam,cg,rad,tk in R:
    r=find(main,mp); d=find(der,mp); e=NEWD[nn]
    geared=r[6]!='–'; P=num(r[5]); TE=num(r[7]); W=num(r[8]); foa=num(r[10]); size=r[2]
    ev=evap(e['boiler']); hp=ev/27; f=e['fuel']
    comp=0.78 if key=='K-27' else 1.0
    ee=dict(e); ee['TE']=TE
    yard=0.7*bench(ee,k=1.0)[0][1]
    effic=ev*0.4536*(0.25 if f=='C' else 0.20)/(6.75 if f=='C' else 3.0)*comp/yard
    hscyl=None if key=='K-27' else num(d[7])
    if tk:
        ft,gal=tender(tk); stm=ev*0.4536*(0.25 if f=='C' else 0.20)
        ws=0.45 if f=='C' else 0.36; fs=0.35 if f=='C' else 0.40
        hours=min(gal*3.785*ws/stm, ft*1000*fs/(stm/(6.75 if f=='C' else 3.0)))
    else: hours=END[nn]
    fast=None
    if not geared and size in ('S','M'):
        fast=min(airdrag.vmax(ee, yard, 1, AREAS[airdrag.area_key(nn)]), float(r[12].split('/')[0]))   # with air drag; capped at practical (never reached)
    D.append(dict(key=key,fam=fam,geared=geared,size=size,hp_t=hp/(W/2204.6),TE=TE,foa=foa,effic=effic,
                  hscyl=hscyl,fast=fast,rad=rad,hours=hours,stab=18/cg,fuel=f))
def entries(pool,stat):
    """collapse geared families to one averaged entry; returns list of (label, members, value)"""
    out={}; 
    for d in pool:
        if d[stat] is None: continue
        k=d['fam'] or d['key']; out.setdefault(k,[]).append(d)
    return [(k,[m['key'] for m in v],st.mean(m[stat] for m in v)) for k,v in out.items()]
TAGS={}
MINDIFF=0.05   # an engine must also differ from its group's mean by at least 5%
def tag(pool,stat,hi,lo,label=''):
    en=entries(pool,stat)
    if len(en)<3: return
    vals=[v for _,_,v in en]; mu=st.mean(vals); sd=st.pstdev(vals)
    for k,mem,v in en:
        far=abs(v-mu)>=MINDIFF*mu
        t=hi if (hi and v>=mu+sd and far) else lo if (lo and v<=mu-sd and far) else None
        if t:
            for m in mem: TAGS.setdefault(m,[]).append(t)
for grp in (False,True):
    pool=[d for d in D if d['geared']==grp]
    tag(pool,'hp_t','Powerful',None)
    tag(pool,'foa','Grippy','Slippery')
    for fu in ('C','W'): tag([d for d in pool if d['fuel']==fu],'effic',None,'Efficient')
    tag(pool,'hscyl','Strong-steamer','Shy-steamer')
    tag(pool,'rad',None,'Nimble')
    tag(pool,'hours',None,'Short range')
    for sz in ('S','M','L','XL'):
        sp=[d for d in pool if d['size']==sz]
        tag(sp,'TE','Tractive',None)
        if sz!='XL': tag(sp,'stab','Stable','Tippy')
        if not grp and sz in ('S','M'): tag(sp,'fast','Fast','Slow')
if __name__=='__main__':
    for d in D:
        print(f"{d['key']:20s} {'G' if d['geared'] else 'R'} {d['size']:2s} hp/t {d['hp_t']:5.1f} TE {d['TE']:6.0f} FoA {d['foa']:4.2f} fuel/t {d['effic']:.2f} HS/cyl {d['hscyl'] or 0:5.0f} "
              f"fast {d['fast'] if d['fast'] is None else round(d['fast'],1)} rad {d['rad']:3d} hrs {d['hours']:4.2f} stab {d['stab']:.3f} | {', '.join(TAGS.get(d['key'],[]))}")

    print()
    order=['Powerful','Tractive','Grippy','Slippery','Efficient','Strong-steamer','Shy-steamer','Fast','Slow','Nimble','Short range','Stable','Tippy']
    for t in order: print(f"{t:15s}", ', '.join(k for k in [d['key'] for d in D] if t in TAGS.get(k,[])) or '–')
    print('no tag:', ', '.join(d['key'] for d in D if d['key'] not in TAGS))
