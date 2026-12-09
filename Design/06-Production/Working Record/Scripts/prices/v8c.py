import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import v8
L15=v8.L15; W=v8.W; B=v8.BAND
MAIN=dict(v8.MAIN)
MAIN.update({'Cattle Ranch':('Cattle','Medium'),'Cannery':('Canned Meat','Seasonal'),'Grain Farm':('Grain','Medium'),
             'Foundry: Steel':('Steel Billet','Slow'),'Foundry: Minecarts':('Minecarts','Slow')})
P=v8.full_prices()
out={}; 
for ind,(g,b) in MAIN.items(): out[ind]=(g,L15.get(g,12)*20*B[b])
out['Dairy: Cheese']=('Cheese',13.5)               # capped: one car a season, drawn from the Dairy's own milk
sup={}
for ind,(g,t) in out.items(): sup.setdefault(g,t)
sup['Cordwood']=800; sup['Hay Bales']=sup['Grain']; sup['Timber']=sup['Lumber']; sup['Steel Beams']=sup['Steel Billet']
rows=[]
for ind,(g,t) in out.items():
    r=v8.recipe_for(g)
    if not r: continue
    i,s,o=r; per=sum(n*W.get(k,1) for k,n in o.items() if k in ('Steel Billet','Steel Beams')) if g=='Steel Billet' else o[g]*W.get(g,1)
    tt=t*2 if g=='Steel Billet' else t
    dem={k:n*W.get(k,1)/per*tt for k,n in i.items()}
    rows.append((ind,g,tt,dem))
import json
res=[]
for ind,g,t,dem in rows:
    feeds={k:round(v/sup[k],2) for k,v in dem.items() if k in sup and k not in ('Water',)}
    res.append((ind,g,round(t),round(t/L15.get(g,12),1),round(P.get(g,0)),feeds))
    print(f"{ind:26s} {round(t):5d} t ({t/L15.get(g,12):5.1f} cars)  ${P.get(g,0):5.0f}/t  suppliers needed: {feeds}")
json.dump(res,open('v8c_rows.json','w'))
