# strongest engine available by level (usable TE, lbf) -> train goods -> fill time under tier spreads
# usable TE = min(TE, 25% of weight on drivers); trailing tonnes = usable TE / 100 (ratio implied by the
# vault's reference trains 65/160/260/390 t); goods (1 t units) = 62% of trailing weight.
new={1:[('Mountaineer',10985),('Bully Boy',8386),('San Juan',8064),('Glenbrook',7288),("Bell's Gap",5714),('Eureka',5595),('Porter',2499)],
2:[('DSP&P 51',12000),('Watauga',10259),('Candelaria',8000)],3:[('C-19',15000),('Brooks U&N',9625)],
4:[('C-16',13000),('Dunkirk 25',12500),('Unaka',11000)],5:[('T-12',10000),('Shay A 18',9442)],6:[('Cooke',10871)],7:[('BRB&L 5',6567)],
8:[('SV 10-26-E',15000)],9:[('Gilbert 25',12500)],10:[('Maine Forney',5566)],11:[('C-18',16000)],12:[('Climax 3-truck',25000)],
13:[('Brooks B-4F',21172)],14:[('RGS 20',17250)],16:[('K-27',25000)],18:[('White Pass 69',31000),('Heisler 50',22258)],
20:[('EBT 12',22000),('Shay B 42',19138)],21:[('B&SR 7',9500)],22:[('SV 18',23161)],23:[('Tweetsie 12',19149)],24:[('SV 19',23711)],
25:[('Shay B 50',25571)],26:[('K-28',27540)],27:[('Climax B 45',22500)],28:[('K-36',35950),('West Side Shay',34397)],29:[('Uintah',42075)],30:[('K-37',37062)]}
best=[];cur=('',0)
for L in range(1,31):
    for e in new.get(L,[]):
        if e[1]>cur[1]: cur=e
    best.append((L,cur))
def tp(L,spread):
    a,b,c=spread; return 8 if L<a else 16 if L<b else 24 if L<c else 32
spreads={'3/13/28 (recorded)':(3,13,28),'3/12/18':(3,12,18),'3/12/22':(3,12,22),'3/12/20':(3,12,20)}
rows=[]
for L,(n,te) in best:
    g=te/100*0.62
    rows.append((L,n,te,g,{k:g/tp(L,s) for k,s in spreads.items()}))
start=0
for i in range(len(rows)):
    if i+1==len(rows) or rows[i+1][1]!=rows[i][1] or any(tp(rows[i+1][0],s)!=tp(rows[i][0],s) for s in spreads.values()):
        L0=rows[start][0];L,n,te,g,f=rows[i]
        print(f"L{L0}-{L}: {n} {te} lbf, {te/100:.0f} t train, {g:.0f} t goods | "+' | '.join(f"{k}: {v:.1f}" for k,v in f.items()))
        start=i+1
print('\nnewest road engine each level (goods t):',{L:(e[0][0],round(e[0][1]*0.0062)) for L,e in new.items()})
