import train_slack_sim as ts
print("== level start, regulator wide open, success = last car moved 2 ft within 40 s")
for name in ("Bell's Gap No. 1","C-19"):
    for pre in (0.0,):
        res={}
        for start in ('stretched','bunched'):
            lo,hi=1,80
            def ok(n):
                T=ts.train(name,True,ncars=n); r=ts.run(T,40,start=start,reg=lambda t:1.0,dt=8e-4,preload=pre); return r['last_moved']>2.0
            while lo<hi:
                mid=(lo+hi+1)//2
                if ok(mid): lo=mid
                else: hi=mid-1
            res[start]=lo
        print(f"  {name}, draft-gear preload {pre/1000:.0f}k lb: stretched {res['stretched']} cars, bunched {res['bunched']} cars  (engine starting pull {0.25*ts.ENG[name]['Wd']:,.0f} lb)")
