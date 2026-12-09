import io, contextlib, re
src=open('/home/claude/crane/topup.py').read()
# keep only table, rate, ft and E definitions
end=src.index(']', src.index('E=['))
i=src.index('E=[')
depth=0
for j in range(i+2,len(src)):
    if src[j]=='[': depth+=1
    elif src[j]==']':
        depth-=1
        if depth==0: end=j; break
ns={}
exec(src[:end+1],ns)
E={e[0]:e for e in ns['E']}; rate=ns['rate']
def cole(n):
    _,fuel,grate,fb,tubes,d,L=E[n]
    return fb*55+tubes*rate(d,L)   # lb steam per hour
# name in E, fuel now, water before, water now, coal t before, coal t now
rows=[
("Bell's Gap No. 1","C",1000,1000,1.8,1.8),
("Glenbrook","W",1200,1200,None,None),
("Eureka","W",1600,1200,None,None),
("General Vallejo","W",1300,1200,None,None),
("Brooks U&N 2-6-0","C",1800,1358,None,2.7),
("Watauga","W",1800,1500,None,None),
("Unaka","W",2200,1500,None,None),
("Candelaria","W",1600,1600,None,None),
("DSP&P 51","C",2000,1600,4.5,4.5),
("DSP&P Cooke","C",2400,1600,4.5,5.4),
("C-16","C",2600,1600,5.0,4.5),
("T-12","C",2500,1600,4.5,4.5),
("C-19","C",3000,1800,5.4,5.0),
("SV 10-26-E","W",2800,1800,None,None),
("C-18","C",3000,2500,5.4,5.4),
("RGS 20","C",3600,2500,6.4,4.5),
("Brooks B-4F","C",3500,3100,6.4,6.35),
("K-27","C",4100,3500,7.71,7.71),
("EBT No. 12","C",3200,3000,6.4,5.4),
("Tweetsie 12","C",3400,3000,5.9,5.4),
("White Pass 69","C",4000,4000,7.26,7.5),
("K-28","C",5000,5000,7.26,7.26),
("K-36","C",5000,5000,8.16,8.16),
("K-37","C",6000,6000,8.16,8.16),
]
print("engine | Cole max gal/h | pace gal/h | water h before -> now | coal h before -> now | fills per coal load now")
for n,f,wb,wn,cb,cn in rows:
    mx=cole(n); pace=0.25 if f=="C" else 0.20
    gph=mx*pace/8.33
    line=f"{n:18s} | {mx/8.33:6.0f} | {gph:5.0f} | {wb/gph:4.1f} -> {wn/gph:4.1f}"
    if f=="C" and cn:
        coal_lbh=mx*pace/6.75
        hb=(cb*2204.6/coal_lbh) if cb else float('nan'); hn=cn*2204.6/coal_lbh
        line+=f" | {hb:4.1f} -> {hn:4.1f} | {hn/(wn/gph):3.1f}"
    print(line)
