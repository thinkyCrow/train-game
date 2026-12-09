import train_slack_sim as ts
print("== slider 1x (real 1909 spring gear, solid at 25k lb per gear)")
for name,strg in (('C-19',115000),('K-36',275000)):
    for loaded in (True,False):
        T=ts.train(name,loaded)
        for lbl,kw in (('service stop 15 mph, bunched',dict(start='bunched',v0=15,brake=(0,'service'))),('emergency 25 mph, quick action',dict(start='stretched',v0=25,brake=(0,'emergency'),c_prop=320)),('gentle start, stretched',dict(start='stretched',reg=lambda t:min(0.6,t/6*0.6)))):
            r=ts.run(T,120 if 'brake' in kw else 25,slider=1.0,strength=strg,**kw)
            print(f"  {name} {'loaded' if loaded else 'empty'} {lbl:32s} closing {r['vclose']:4.1f} mph max force {r['Fmax']/1000:5.0f}k slams {r['nslam']} damage {r['ndam']} over-strength {r['broke']}")
