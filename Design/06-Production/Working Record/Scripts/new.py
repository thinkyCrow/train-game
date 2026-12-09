from b2 import bench, ft, evap
LB_GAL=8.34; CORD=2998; TON=2204.6   # cord 1.36 t as in Mechanics (was 2646 = 1.2 t; aligned 2026-12-06)
def tender(empty,gal,coal_t=0,cords=0): return round(empty+gal*LB_GAL+coal_t*TON+cords*CORD)
E=[ # level, name, type, old vault row (1%,2%,4%,6%) or None, data
(1,'Porter starter (1874)','rod',(81,45,22,13),dict(W=12000,Wd=12000,TE=2499,stroke=12,D=24,fuel='W',boiler=(18,114,1.75,7.08))),
(1,"Bell's Gap No. 1",'rod',(146,77,31,14),dict(W=33000,Wd=33000,TE=5714,stroke=16,D=36,fuel='C',boiler=(39.6,301.4,1.75,8.29),tender=tender(8050,750,1.35))),
(1,'Eureka','rod',(179,91,34,12),dict(W=39000,Wd=26000,TE=5595,stroke=16,D=42,idle=2,fuel='W',boiler=(48.7,429.9,1.75,8.83),tender=tender(12900,1200,0,2.0))),
(1,'Bully Boy','rod',(230,127,61,35),dict(W=46000,Wd=39000,TE=8386,stroke=16,D=37,idle=3,fuel='W',boiler=(58,522,1.75,9.0))),
(1,'San Juan','rod',(240,134,65,38),dict(W=43850,Wd=37200,TE=8064,stroke=16,D=34,idle=4,fuel='C',boiler=(76,504,2.0,9.83))),
(1,'Glenbrook','rod',(187,96,36,14),dict(W=52000,Wd=42000,TE=7288,stroke=16,D=41,idle=1,fuel='W',boiler=(48,427,2.0,8.875),tender=tender(12900,1200,0,2.0))),
(1,'Mountaineer','rod',(300,166,79,46),dict(W=62000,Wd=62000,TE=10985,stroke=18,D=39,fuel='C',boiler=(76,754,1.75,8.25))),
(2,'DSP&P No. 51','rod',(362,195,86,45),dict(W=56000,Wd=48000,TE=12095,stroke=18,D=37,idle=1,fuel='C',boiler=(73.0,724.2,1.75,10.17),tender=tender(22600,1600,4.54))),
(2,'Candelaria','rod',(163,83,30,10),dict(W=48000,Wd=32000,TE=9639,stroke=18,D=42,idle=2,fuel='W',boiler=(64.8,565.2,1.75,8.75),tender=tender(19100,1600,0,2.5))),
(2,'Watauga','rod',(271,144,61,30),dict(W=50000,Wd=42000,TE=10259,stroke=18,D=38,idle=1,fuel='W',boiler=(53,587,1.75,8.52),tender=tender(18500,1500,0,2.0))),
(3,'C-19','rod',(429,229,98,49),dict(W=68000,Wd=60000,TE=17055,stroke=20,D=37,idle=1,fuel='C',boiler=(81.2,845.8,1.75,10.58),tender=tender(20300,1800,5.0))),
(3,'Brooks U&N','rod',(255,135,58,28),dict(W=45800,Wd=38500,TE=10240,stroke=18,D=41,idle=1,fuel='C',boiler=(65,595,1.75,9.54),tender=tender(17650,1358,2.72))),
(4,'C-16','rod',(345,182,77,37),dict(W=60000,Wd=52000,TE=13439,stroke=20,D=37,idle=1,fuel='C',boiler=(88,764,2.0,9.79),tender=tender(19100,1600,4.54))),
(4,'Unaka','rod',(323,172,74,37),dict(W=52000,Wd=44000,TE=12157,stroke=18,D=37,idle=1,fuel='W',boiler=(65.4,633.9,1.75,9.92),tender=tender(18500,1500,0,2.0))),
(4,'Dunkirk 15-ton','geared',(196,110,55,33),dict(W=30000,Wd=30000,TE=9520,stroke=10,D=26,ratio=3.25,fuel='C',boiler=(34,256,1.75,7.67))),
(4,'Dunkirk 20-ton','geared',(251,141,69,42),dict(W=40000,Wd=40000,TE=11588,stroke=10,D=28,ratio=3.25,fuel='C',boiler=(42,338,1.75,8.08))),
(4,'Dunkirk 25-ton','geared',(302,169,83,50),dict(W=50000,Wd=50000,TE=15300,stroke=12,D=30,ratio=3.0,fuel='C',boiler=(50,420,1.75,8.5))),
(5,'T-12','rod',(290,151,61,26),dict(W=53000,Wd=40000,TE=10366,stroke=20,D=45,idle=2,fuel='C',boiler=(76,785,1.75,10.83),tender=tender(19100,1600,4.54))),
(5,'Shay A 10-ton','geared',(88,48,23,13),dict(W=20000,Wd=20000,TE=3927,stroke=8,D=20,ratio=3.08,fuel='C',boiler=(27,188,1.75,7.33))),
(5,'Shay A 18-ton','geared',(264,148,74,45),dict(W=41300,Wd=41300,TE=9442,stroke=12,D=26,ratio=3.07,fuel='C',boiler=(46.5,382.0,1.75,8.25))),
(5,'Belleville','rod',(163,83,30,10),dict(W=48000,Wd=32000,TE=9639,stroke=18,D=42,idle=2,fuel='W',boiler=(64.8,565.2,1.75,8.75),tender=tender(19100,1600,0,2.5))),
(6,'Cooke 2-6-0','rod',(305,160,66,30),dict(W=58300,Wd=50500,TE=10871,stroke=18,D=40,idle=1,fuel='C',boiler=(64,636,1.75,9.5),tender=tender(23900,1600,5.44))),
(7,'BRB&L No. 5','rod',(174,93,41,21),dict(W=50000,Wd=34000,TE=6567,stroke=16,D=49,idle=3,fuel='C',boiler=(68,608,1.75,9.83))),
(8,'SV 10-26-E','rod',(407,217,93,46),dict(W=68000,Wd=60000,TE=17643,stroke=20,D=37,idle=1,fuel='W',boiler=(79.7,809.2,1.75,10.5),tender=tender(20300,1800,0,2.5))),
(9,'Gilbert 15-ton','geared',(196,110,55,33),dict(W=30000,Wd=30000,TE=9520,stroke=10,D=26,ratio=3.25,fuel='C',boiler=(34,256,1.75,7.67))),
(9,'Gilbert 20-ton','geared',(251,141,69,42),dict(W=40000,Wd=40000,TE=11588,stroke=10,D=28,ratio=3.25,fuel='C',boiler=(42,338,1.75,8.08))),
(9,'Gilbert 25-ton','geared',(302,169,83,50),dict(W=50000,Wd=50000,TE=15300,stroke=12,D=30,ratio=3.0,fuel='C',boiler=(50,420,1.75,8.5))),
(9,'General Vallejo','rod',(137,68,24,7),dict(W=39000,Wd=26000,TE=5829,stroke=16,D=42,idle=2,fuel='C',boiler=(50.3,426.9,1.75,8.42),tender=tender(12900,1200,0,2.0))),
(10,'Maine Forney','rod',(150,81,37,20),dict(W=40000,Wd=24000,TE=5566,stroke=14,D=33,idle=2,fuel='C',boiler=(38,277,1.75,7.33))),
(11,'C-18','rod',(420,224,96,47),dict(W=72000,Wd=64000,TE=17055,stroke=20,D=37,idle=1,fuel='C',boiler=(88,932,1.75,11.0),tender=tender(24500,2500,5.4))),
(12,'Climax three-truck 50-ton','geared',(570,317,152,89),dict(W=100000,Wd=100000,TE=26991,stroke=14,D=31,ratio=2.25,fuel='C',boiler=(81.8,863.6,1.75,11.08))),
(13,'Brooks B-4F','rod',(556,298,130,67),dict(W=94500,Wd=86000,TE=21172,stroke=20,D=37,idle=1,fuel='C',boiler=(130,1159,2.0,10.09),tender=67000)),
(14,'RGS 20','rod',(456,241,100,47),dict(W=85000,Wd=69000,TE=18651,stroke=20,D=42,idle=2,fuel='C',boiler=(86,899,1.75,10.83),tender=tender(24500,2500,4.54))),
(16,'K-27 (compound, as built)','rod',(698,372,159,79),dict(W=125500,Wd=100000,TE=25703,stroke=22,D=40,idle=2,fuel='C',boiler=(106,2027,2.0,14.46),tender=tender(30500,3500,7.71))),
(18,'White Pass No. 69','rod',(835,454,206,112),dict(W=134360,Wd=124000,TE=31416,stroke=22,D=42,idle=1,fuel='C',boiler=(100,1576,2.0,13.42),tender=tender(33500,4000,7.5))),
(18,'Heisler 36-ton','geared',(338,187,88,51),dict(W=72000,Wd=72000,TE=21090,stroke=12,D=33,ratio=2.1,fuel='W',boiler=(66,614,1.75,9.42))),
(18,'Heisler 42-ton','geared',(383,211,99,56),dict(W=84000,Wd=84000,TE=24951,stroke=12,D=33,ratio=2.1,fuel='W',boiler=(74,721,1.75,10.0))),
(18,'Heisler 50-ton','geared',(424,233,109,61),dict(W=100000,Wd=100000,TE=31161,stroke=14,D=36,ratio=2.1,fuel='W',boiler=(84,815,2.0,9.0))),
(18,'Porter 0-4-2T (1908)','rod',(72,39,18,10),dict(W=21500,Wd=16500,TE=3332,stroke=12,D=24,idle=1,fuel='W',boiler=(30,203,1.75,7.17))),
(20,'EBT No. 12','rod',(590,316,137,69),dict(W=112000,Wd=88000,TE=22108,stroke=24,D=48,idle=2,fuel='C',boiler=(110,1576,2.0,15.33),tender=tender(27500,3000,5.44))),
(20,'Shay A 13-ton','geared',(141,78,37,21),dict(W=28200,Wd=28200,TE=6854,stroke=10,D=22,ratio=3.08,fuel='C',boiler=(32.0,235.9,1.75,7.58))),
(20,'Shay B 36-ton','geared',(342,189,89,51),dict(W=78000,Wd=78000,TE=16223,stroke=10,D=29,ratio=2.05,fuel='W',boiler=(71.5,676.0,1.75,9.5))),
(20,'Shay B 42-ton','geared',(392,216,102,58),dict(W=87000,Wd=87000,TE=19138,stroke=12,D=29.5,ratio=2.05,fuel='W',boiler=(77.7,766.4,1.75,10.08))),
(21,'B&SR No. 7','rod',(258,140,64,35),dict(W=66500,Wd=38000,TE=10072,stroke=16,D=35,idle=3,fuel='C',boiler=(56,515,1.75,8.67))),
(22,'SV No. 18','rod',(621,332,144,73),dict(W=126000,Wd=95000,TE=23161,stroke=22,D=42,idle=2,fuel='W',boiler=(111,1783,2.0,16.0),tender=tender(23151,4000,0,6.5))),  # empty worked back from 76,000 lb loaded at 1.36 t per cord (2026-12-06); Baldwin spec via Locobase 12507 (2026-12-05)
(23,'Tweetsie No. 12','rod',(508,270,114,55),dict(W=98800,Wd=80050,TE=19149,stroke=22,D=45,idle=2,fuel='C',boiler=(116,1187,2.0,12.125),tender=tender(33200,3000,3.63))),  # sourced 2026-12-05 (NRHP / Baldwin 1917 spec)
(24,'SV No. 19','rod',(631,336,144,71),dict(W=128000,Wd=100000,TE=23711,stroke=20,D=44,idle=2,fuel='W',boiler=(122,1498,2.0,13.75),tender=tender(33500,4000,0,6.0))),
(25,'Shay B 50-ton','geared',(431,237,111,63),dict(W=105200,Wd=105200,TE=25571,stroke=12,D=32,ratio=2.21,fuel='W',boiler=(89.9,918.3,1.75,10.58))),
(26,'K-28','rod',(735,391,166,81),dict(W=140000,Wd=112000,TE=27540,stroke=22,D=44,idle=2,fuel='C',boiler=(102,1498,2.0,14.5),tender=98500)),
(27,'Climax A 15-ton','geared',(165,92,45,26),dict(W=30000,Wd=30000,TE=13456,stroke=7,D=26,ratio=7.5,fuel='W',boiler=(35,260,1.75,7.67))),
(27,'Climax A 18-ton','geared',None,dict(W=36000,Wd=36000,TE=13900,stroke=7,D=27,ratio=7.5,fuel='W',boiler=(42,312,1.75,7.67))),
(27,'Climax A 22-ton','geared',(212,118,57,34),dict(W=44000,Wd=44000,TE=14875,stroke=7,D=27,ratio=7.5,fuel='W',boiler=(47.3,381.7,1.75,8.08))),
(27,'Climax B 35-ton','geared',(333,184,87,50),dict(W=70000,Wd=70000,TE=19171,stroke=12,D=30,ratio=2.33,fuel='W',boiler=(65,600,1.75,9.33))),
(27,'Climax B 40-ton','geared',(375,207,97,56),dict(W=80000,Wd=80000,TE=21874,stroke=12,D=30,ratio=2.33,fuel='W',boiler=(72,698,1.75,9.83))),
(27,'Climax B 45-ton','geared',(411,226,106,61),dict(W=90000,Wd=90000,TE=23367,stroke=14,D=33,ratio=2.25,fuel='W',boiler=(78,787,1.75,10.25))),
(28,'K-36','rod',(971,520,227,116),dict(W=187100,Wd=143800,TE=36164,stroke=24,D=44,idle=2,fuel='C',boiler=(145,1973,2.0,16.0),tender=100000)),
(28,'West Side Lumber Shay 70-3','geared',(644,352,162,90),dict(W=158200,Wd=158200,TE=34397,stroke=15,D=36,ratio=2.25,fuel='W',boiler=(116.8,1379.1,2.0,13.0))),
(29,'Uintah Nos. 50/51','rod',(916,496,223,119),dict(W=246000,Wd=194000,TE=42075,stroke=22,D=42,idle=2,fuel='C',boiler=(125,1975,2.0,18.0))),
(30,'K-37','rod',(1000,535,233,118),dict(W=187250,Wd=148250,TE=37091,stroke=24,D=44,idle=2,fuel='C',boiler=(249,1853,2.0,15.0),tender=114000)),
]
if __name__=='__main__':
    import json
    print(len(E),'engines'); rows=[]
    for L,n,typ,old,e in E:
        r,lim,pull=bench(e); r2,lim2,pull2=bench(e,k=1.0)
        d='' if not old else f"{100*(r[1]-old[1])/old[1]:+.0f}%"
        sp='' if e.get('ratio') else f"{1100*e['D']/(56.02*e['stroke']):.0f}/{1600*e['D']/(56.02*e['stroke']):.0f}"
        rows.append(dict(level=L,name=n,type=typ,new=r,old=old,limit=lim,full=r2,limit_full=lim2,speed=sp))
        print(f"L{L:<2} {n:28} {str(r):28} old {str(old):22} 2% {d:5} limit {lim:9} | full Cole {r2[1]:4} ({lim2}) | {sp}")
    json.dump(rows,open('bench_new.json','w'))
