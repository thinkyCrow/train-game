"""Round 3 (2026-12-06, late): band changes agreed with the user, feeder rerun.
Cattle Ranch Slow, Cannery (Canned Meat) Very slow, Charcoal Kiln Fast, Grain Farm Medium,
Foundry Slow (Minecarts Slow still a proposal), Cheese capped at one car a season.
Prices are unchanged: Pig Iron is priced on its Charcoal path (Cordwood dropped from the recipe)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import v8
L15=v8.L15; W=v8.W; B=v8.BAND
MAIN=dict(v8.MAIN)
MAIN.update({'Cattle Ranch':('Cattle','Slow'),'Cannery':('Canned Meat','Very slow'),'Grain Farm':('Grain','Medium'),
             'Charcoal Kiln':('Charcoal','Fast'),'Foundry: Steel':('Steel Billet','Slow'),'Foundry: Minecarts':('Minecarts','Slow')})
P=v8.full_prices()
out={ind:(g,L15.get(g,12)*20*B[b]) for ind,(g,b) in MAIN.items()}
out['Dairy: Cheese']=('Cheese',13.5)
sup={}
for ind,(g,t) in out.items(): sup.setdefault(g,t)
sup['Cordwood']=800; sup['Hay Bales']=sup['Grain']; sup['Timber']=sup['Lumber']; sup['Steel Beams']=sup['Steel Billet']
if __name__=='__main__':
    for ind,(g,t) in out.items():
        r=v8.recipe_for(g)
        if not r: continue
        i,s,o=r
        per=sum(n*W.get(k,1) for k,n in o.items() if k in ('Steel Billet','Steel Beams')) if g=='Steel Billet' else o[g]*W.get(g,1)
        tt=t*2 if g=='Steel Billet' else t
        feeds={k:round(n*W.get(k,1)/per*tt/sup[k],2) for k,n in i.items() if k in sup and k!='Water'}
        flag=' <-- outside 1-2' if any(v>2.2 for v in feeds.values()) else ''
        print(f"{ind:26s} {round(tt):5d} t  ${P.get(g,0):5.0f}/t  {feeds}{flag}")
    for k in ('Cordwood','Coal','Charcoal'): print(k,'car load',L15.get(k),'price',round(P.get(k,0)), 'per car', round(L15.get(k,0)*P.get(k,0)))
