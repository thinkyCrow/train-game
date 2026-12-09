"""Writes the 75% geared rating (decided 2026-12-05) into Engine Data, Hauling Benchmarks and Purchase Prices.
Values come from geared75.py (same data set as new.py; benchmarks by b2.bench at full Cole output)."""
import sys, os, re
sys.dont_write_bytecode = True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from new import E
from b2 import bench
V=os.path.abspath(os.path.join(HERE,'..','..','..'))
K=0.75/0.85
G={}
for L,n,typ,old,e in E:
    if typ!='geared': continue
    e2=dict(e); e2['TE']=round(e['TE']*K)
    b,lim,_=bench(e2,k=1.0)
    G[n]=dict(old=e['TE'],te=e2['TE'],W=e['W'],Wd=e['Wd'],b=b)
def key(name):
    s=name.replace(',','')
    if 'three-truck' in s: return 'Climax three-truck 50-ton'
    if '70-3' in s: return 'West Side Lumber Shay 70-3'
    s=s.replace('Heisler 2-truck','Heisler')
    m=re.match(r'(Dunkirk|Gilbert|Shay A|Shay B|Climax A|Climax B|Heisler) (\d+-ton)',s)
    return f"{m.group(1)} {m.group(2)}" if m else None
fmt=lambda x:f"{x:,}"
# ---- Engine Data main table
p=os.path.join(V,'03-Content','Engine Data.md'); T=open(p).read().split('\n'); n=0
for i,l in enumerate(T):
    if not l.startswith('| ') or l.count('|')<15: continue
    c=l.split(' | ')
    k=key(c[0][2:])
    if k not in G or c[6]=='–': continue
    g=G[k]; assert c[7].startswith(fmt(g['old'])), (k,c[7])
    c[7]=f"{fmt(g['te'])} lbf ({round(g['te']*0.0044482)} kN)"
    c[10]=f"{g['Wd']/g['te']:.2f}"
    T[i]=' | '.join(c); n+=1
print('Engine Data rows',n); open(p,'w').write('\n'.join(T))
# ---- Hauling Benchmarks
p=os.path.join(V,'03-Content','Hauling Benchmarks.md'); T=open(p).read().split('\n'); n=0
for i,l in enumerate(T):
    c=l.split(' | ')
    if len(c)<10 or c[2]!='Geared': continue
    g=G[key(c[0][2:])]; b=g['b']
    c[3],c[4],c[5],c[6],c[7]=str(b[0]),str(b[1]),str(b[2]),str(b[3]),fmt(b[4])
    T[i]=' | '.join(c); n+=1
print('Benchmark rows',n); open(p,'w').write('\n'.join(T))
# ---- Purchase Prices engine table
p=os.path.join(V,'03-Content','Purchase Prices.md'); T=open(p).read().split('\n')
CM={'S':300,'M':500,'L':800,'XL':1200}; order={'S':0,'M':1,'L':2,'XL':3}
r50=lambda x:int(round(x/50.0))*50
money=lambda x:('−$' if x<0 else '+$')+f'{abs(x):,}'
h=[i for i,l in enumerate(T) if l.startswith('| Size | Engine | Rated TE')][0]
s=h+2; e_=s
while T[e_].startswith('| '): e_+=1
rows=[]; n=0
num=lambda x:int(x.replace('$','').replace(',',''))
for l in T[s:e_]:
    c=l.strip('|').split('|'); c=[x.strip() for x in c]
    sz,name=c[0],c[1]
    nm={'Dunkirk / Gilbert':'Dunkirk'}; k=key(name.replace('Dunkirk / Gilbert','Dunkirk').replace('Climax C 50-ton three-truck','three-truck').replace('Lima Shay 70-3 (West Side Lumber)','70-3'))
    if k in G:
        g=G[k]; us=min(g['te'],0.25*g['Wd']); base=0.15*g['W']; mod=0.25*(us-0.206*g['W'])
        wood=r50(base+mod) if c[7]!='–' else None; coal=r50(base+mod+CM[sz]) if c[8]!='–' else None
        c[2]=fmt(g['te']); c[3]=fmt(round(us)); c[5]=money(r50(mod))
        c[7]=f"${wood:,}" if wood else '–'; c[8]=f"${coal:,}" if coal else '–'; n+=1
    k2=num(c[7]) if c[7]!='–' else num(c[8])-CM[sz]
    rows.append((order[sz],k2,'| '+' | '.join(c)+' |'))
rows.sort(key=lambda r:(r[0],r[1]))
T[s:e_]=[r[2] for r in rows]
print('Price rows',n); open(p,'w').write('\n'.join(T))
