import train_slack_sim as ts
cases=[('EBT No. 12',75000,None),('White Pass No. 69',75000,None),('K-36',275000,40),('C-19',115000,20)]
for name,strg,n in cases:
    for loaded in (True,False):
        T=ts.train(name,loaded,ncars=n)
        out=[]
        for lbl,kw,dur in (('service',dict(start='stretched',v0=15,brake=(0,'service')),120),('emerg',dict(start='stretched',v0=25,brake=(0,'emergency'),c_prop=320),120),('snap start',dict(start='bunched',reg=lambda t:1.0),25)):
            r=ts.run(T,dur,strength=strg,dt=6e-4,**kw)
            out.append(f"{lbl}: {r['Fmax']/1000:4.0f}k{' SNAP x%d'%r['broke'] if r['broke'] else ''}")
        print(f"{name:18s} {T['n']:2d} {'loaded' if loaded else 'empty '} (strength {strg//1000}k, bottoms out 100k) | "+" | ".join(out))
