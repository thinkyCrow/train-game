src=open('/home/claude/crane/topup.py').read()
i=src.index('E=['); depth=0
for j in range(i+2,len(src)):
    if src[j]=='[': depth+=1
    elif src[j]==']':
        depth-=1
        if depth==0: end=j; break
ns={}; exec(src[:end+1],ns); rate=ns['rate']
def r50(x): return int(round(x/50.0))*50
CM={'S':300,'M':500,'L':800,'XL':1200}
def price(size,W,Wd,te,fuels):
    us=min(te,0.25*Wd); base=0.15*W; mod=0.25*(us-0.206*W)
    wood=r50(base+mod) if 'W' in fuels else None
    coal=r50(base+mod+CM[size]) if 'C' in fuels else None
    return round(us),r50(base),r50(mod),wood,coal
# name,size,W,Wd,TE,fuels,old wood,old coal
R=[
("Porter starter (1874)","S",12000,12000,2499,"W",2200,None),
("Porter 0-4-2T (1908)","S",21500,16500,3332,"W",2450,None),
("Shay A 10-ton","S",20000,20000,3927,"WC",2850,3150),
("Shay A 13-ton (was 15)","S",28200,28200,6854,"WC",4350,4650),
("Shay A 18-ton (was 20)","S",41300,41300,9442,"WC",6450,6750),
("Climax A 15-ton","S",30000,30000,5383,"W",4850,None),
("Climax A 18-ton (new)","S",36000,36000,5560,"W",None,None),
("Climax A 22-ton (was 20)","S",44000,44000,5950,"W",6450,None),
("Bell's Gap No. 1","S",33000,33000,5714,"C",None,4700),
("General Vallejo","S",39000,26000,5829,"WC",5150,5450),
("Candelaria / Belleville","S",48000,32000,9639,"W",5550,None),
("Eureka","S",39000,26000,5595,"W",6100,None),
("San Juan","S",43850,37200,8064,"C",None,6800),
("Brooks U&N (coal)","S",45800,38500,10240,"C",6900,None),
("Glenbrook","S",52000,42000,7288,"W",7000,None),
("Watauga","S",50000,42000,10259,"W",7700,None),
("T-12","S",53000,40000,10366,"C",None,8650),
("Unaka","S",52000,44000,12157,"W",8750,None),
("Cooke 2-6-0","S",58300,50500,10871,"C",None,8950),
("DSP&P 51","S",56000,48000,12095,"C",None,9400),
("C-16","S",60000,52000,13439,"C",None,9450),
("Climax B 35-ton","M",70000,70000,19171,"W",10300,None),
("SV 10-26-E","M",68000,60000,17643,"W",10700,None),
("Heisler 36-ton","M",72000,72000,15064,"W",10950,None),
("Shay B 36-ton","M",78000,78000,16223,"W",11150,None),
("C-18","M",72000,64000,17055,"C",None,11550),
("C-19","M",68000,60000,17055,"C",None,11850),
("Climax B 40-ton","M",80000,80000,21874,"W",11950,None),
("Heisler 42-ton","M",84000,84000,17822,"W",12850,None),
("Shay B 42-ton","M",87000,87000,19138,"W",13300,None),
("Climax B 45-ton","M",90000,90000,23367,"W",13450,None),
("Heisler 50-ton (was 48)","M",100000,100000,22258,"W",15000,None),
("Shay B 50-ton (was 48)","M",105200,105200,25571,"W",15200,None),
("Climax 3-truck 50-ton (was C 55)","L",100000,100000,26991,"C",16100,16900),
("K-27 as built","L",125500,100000,25703,"C",None,20800),
("West Side Shay 70-3","XL",158200,158200,34397,"W",23550,None),
]
print("name | usable TE | base | TE mod | wood old->new | coal old->new")
for n,s,W,Wd,te,f,ow,oc in R:
    us,b,m,w,c=price(s,W,Wd,te,f)
    print(f"{n} | {us} | {b} | {m:+d} | {ow} -> {w} | {oc} -> {c}")
# boilers: (name, fuel, grate, fb, tubes, d, L, old weight, new weight)
ft=lambda f,i=0: f+i/12
B=[("Shay A 13","W",5.5,34,251,1.75,ft(7,7),30000,28200),("Shay A 18","W",7.8,45,370,1.75,ft(8,3),40000,41300),
("Shay B 36","W",12.5,66,624,1.75,ft(9,6),72000,78000),("Shay B 42","W",14.8,75,740,1.75,ft(10,1),84000,87000),
("Shay B 50","W",16.5,82,838,1.75,ft(10,7),96000,105200),("West Side Shay","W",25.5,114,1346,2.0,13.0,154400,158200),
("Climax A 18","W",5.5,35,260,1.75,ft(7,8),30000,36000),("Climax A 22","W",7.2,43,347,1.75,ft(8,1),40000,44000),
("Climax 3-truck 50","C",18.5,90,950,1.75,ft(11,1),110000,100000),
("Candelaria/Belleville","W",8.5,54,471,1.75,ft(8,9),40000,48000),("Eureka","W",8.2,55,485,1.75,ft(8,10),44000,39000),
("General Vallejo","W",7.5,49,416,1.75,ft(8,5),38000,39000),("Unaka","W",12.0,73,707,1.75,ft(9,11),58000,52000),
("SV 10-26-E","W",15.0,82,833,1.75,ft(10,6),70000,68000),("DSP&P 51","C",13.8,76,754,1.75,ft(10,2),58300,56000),
("Bell's Gap No. 1","C",6.0,36,274,1.75,ft(8,3.5),30000,33000)]
print("\nboiler refits: name | grate | firebox | tubes | burn min | gal/h at pace")
def show(n,f,g,fb,tu,d,L):
    mx=fb*55+tu*rate(d,L); p=0.25 if f=='C' else 0.20
    lbh=mx*(p/6.75 if f=='C' else p/3)
    print(f"{n} | {g:.1f} | {fb:.0f} | {tu:.0f} | {7.4*g*2.2046/lbh*60:.1f} | {mx*p/8.33:.0f}")
for n,f,g,fb,tu,d,L,ow,nw in B:
    k=nw/ow; show(n,f,g*k,fb*k,tu*k,d,L)
show("Heisler 50 (real 52-ton boiler)","W",20.1,84,815,2.0,9.0)
show("Brooks B-4F (catalogue boiler)","C",19.3,130,1159,2.0,10.09)
show("Brooks B-4F (old)","C",16.5,89,945,1.75,ft(11,3))
