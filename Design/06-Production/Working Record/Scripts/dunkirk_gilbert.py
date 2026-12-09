"""Dunkirk / Gilbert / Climax A roster change (decided 2026-12-05, Engines and tenders chat).
Removed: Dunkirk 15/20/25-ton (1882) and Gilbert 15/20/25-ton (1890) (identical estimate rows; Dunkirk built no
two-truck engine before 1890), and the Climax A 15-ton (1924; its figures move to the Gilbert 15-ton).
Added: Dunkirk 7-ton four-wheel (1882, level 4; single gear), Gilbert Class A 12-ton and 15-ton (1890, level 9;
two-speed 7.5:1 / 3.125:1 like the Climax A (Climax 1926 archive specs; 9:1 / 4.5:1 until later on 2026-12-05), same Gilbert patents). Gilbert 12-ton = Climax catalogue (1924) 12-ton
Class A figures; Gilbert 15-ton = the Climax A 15-ton row. Dunkirk 7-ton: weight, gauge, layout sourced
(gearedsteam.com; sidestreet.info); the rest estimated. Prints rating, benchmarks, price, endurance, descent."""
import sys, os, io, contextlib
sys.dont_write_bytecode=True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    from b2 import bench, evap
    import descent_test as d
r50=lambda x:int(round(x/50.0))*50
def te75(P,bore,stroke,D,ratio): return 0.75*P*bore**2*stroke/D*ratio
NEW={
 'Dunkirk 7-ton':     dict(L=4, W=14000,Wd=14000,stroke=8,D=24,P=120,bore=6,  fuel='C',boiler=(20.5,133,1.75,6.0), gal=250, coal=0.32, cord=0.14),
 'Gilbert Class A 12-ton': dict(L=9, W=24000,Wd=24000,stroke=7,D=26,P=160,bore=6.5,fuel='C',boiler=(28,208,1.75,7.67), gal=450, coal=0.68, cord=0.5, ratio=7.5),
 'Gilbert Class A 15-ton': dict(L=9, W=30000,Wd=30000,stroke=7,D=26,P=160,bore=7.0,fuel='C',boiler=(35,260,1.75,7.67), gal=450, coal=0.91, cord=0.75, ratio=7.5),
}
# Dunkirk gear ratio by the grip rule (rated pull = 25% of weight), as for the Heislers
dk=NEW['Dunkirk 7-ton']; dk['ratio']=round(0.25*dk['W']/te75(dk['P'],dk['bore'],dk['stroke'],dk['D'],1.0),2)
def rows():
    out={}
    for n,e in NEW.items():
        e=dict(e); e['TE']=round(te75(e['P'],e['bore'],e['stroke'],e['D'],e['ratio']))
        b,lim,_=bench(e,k=1.0)
        us=min(e['TE'],0.25*e['Wd']); base=0.15*e['W']; mod=0.25*(us-0.206*e['W'])
        wood=r50(base+mod); coal=wood+300
        ev=evap(e['boiler'])*0.4536
        end={}
        for f,pace,fs,ratio,fuelkg in (('C',0.25,0.31,6.75,e['coal']*1000),('W',0.20,0.46,3.0,e['cord']*1360)):
            steam=ev*pace; end[f]=(e['gal']*3.785*fs/steam, fuelkg*fs/(steam/ratio))
        high=None
        if 'Gilbert' in n:
            h=dict(e); h['ratio']=3.125; h['TE']=round(e['TE']*3.125/7.5); hb,hl,_=bench(h,k=1.0); high=(h['TE'],hb,hl)
        if 'Dunkirk' in n: v=283*e['D']*3.14159/12*60/5280/e['ratio']
        else: v=6.0
        out[n]=dict(e=e,b=b,lim=lim,us=round(us),base=r50(base),mod=r50(mod),wood=wood,coal=coal,end=end,high=high,v=v)
    return out
if __name__=='__main__':
    R=rows()
    for n,r in R.items():
        e=r['e']
        print(f"{n}: ratio {e['ratio']} TE {e['TE']:,} FoA {e['Wd']/e['TE']:.2f} bench {r['b']} ({r['lim']}) speed {r['v']:.1f}/{r['v']*1.45:.1f} price wood ${r['wood']:,} coal ${r['coal']:,} base {r['base']} mod {r['mod']:+} usable {r['us']}")
        print('   endurance coal water/fuel %.2f/%.2f h; wood %.2f/%.2f h'%(*r['end']['C'],*r['end']['W']))
        if r['high']: print('   high gear',r['high'])
        res=[]
        for g,Lm in ((6,6400),(7.5,5333)):
            z=d.run(e,n,g,Lm,'air+ret'); res.append(f"{g}%: {'stall' if z['stall'] else ('ok' if z['ok'] else 'X@%.1fkm'%(z['x']/1000))}")
        print('   descent air+ret',res)
