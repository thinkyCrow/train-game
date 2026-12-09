import train_slack_sim as ts
TR=[("Bell's Gap No. 1",115000),('C-19',115000),('K-36',275000)]
def show(lbl,r,T):
    print(f"  {lbl:44s} worst closing {r['vclose']:4.1f} mph | max force {r['Fmax']/1000:6.0f}k lb (coupling {r['where']}) | slams {r['nslam']} damage {r['ndam']} over-strength {r['broke']}"+(f" | stop {r['stop_ft']:.0f} ft in {r['t']:.0f} s" if r.get('stop_ft') and r['t']<119 else ''))
for name,strg in TR:
    for loaded in (True,False):
        T=ts.train(name,loaded)
        print(f"\n== {name}, {T['n']} {'loaded' if loaded else 'empty'} cars ({T['m'].sum()/2000:.0f} st incl. engine), solid at {ts.END_CAP*4/1000:.0f}k lb per gear")
        show('service stop from 15 mph (stretched)',ts.run(T,120,start='stretched',v0=15,brake=(0,'service'),strength=strg),T)
        show('service stop from 15 mph (bunched)',ts.run(T,120,start='bunched',v0=15,brake=(0,'service'),strength=strg),T)
        show('emergency from 25 mph, quick action 320 ft/s',ts.run(T,120,start='stretched',v0=25,brake=(0,'emergency'),c_prop=320,strength=strg),T)
        show('emergency from 25 mph, pre-1887 95 ft/s',ts.run(T,120,start='stretched',v0=25,brake=(0,'emergency'),c_prop=95,strength=strg),T)
        gentle=lambda t: min(0.6,t/6*0.6); snap=lambda t:1.0
        r=ts.run(T,25,start='bunched',reg=gentle,strength=strg); show('gentle start, bunched (reg to 60% over 6 s)',r,T); print(f"     moving at {r['v_end']:.1f} mph after 25 s")
        r=ts.run(T,25,start='stretched',reg=gentle,strength=strg); show('gentle start, stretched',r,T); print(f"     moving at {r['v_end']:.1f} mph after 25 s")
        r=ts.run(T,25,start='bunched',reg=snap,strength=strg); show('snap start, bunched (reg 100% at once)',r,T); print(f"     moving at {r['v_end']:.1f} mph after 25 s")
    T=ts.train(name,True)
    for spd in (3,6,9,12,15):
        r=ts.run(T,6,hit=(spd,1),strength=strg); show(f'engine backs into loaded cut at {spd} mph',r,T)
