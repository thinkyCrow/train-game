exec(open('/home/claude/unl/base.py').read())
import numpy as np, itertools
from scipy.optimize import linear_sum_assignment
rng={"Box 8 (D&RG)":(1872,1874),"Gondola low 15":(1881,1885),"Caboose S":(1871,1885),"Box 20":(1895,1902),"Stock 25":(1904,1905),"Log 35 EBT":(1923,1925),"Tank L":(1924,1930)}
svr={1890:(1890,1895),1900:(1896,1900),1905:(1901,1905),1910:(1906,1910),1915:(1911,1915)}
cars.sort(key=lambda c:(c[1],c[2]))
def R(n,y): return svr[y] if n.startswith('SV') else rng.get(n,(y,y))
base_years=sorted(eng)
def run(extra,CAP=4):
    yrs=sorted(base_years+list(extra)); lvo={y:i for i,y in enumerate(yrs,start=2)}
    gate_y={3:1881,4:1882,5:1883,6:1884,7:1885}
    def ok(n,Y):
        g=gate(n); return Y>=gate_y.get(g,1880)
    slots=[(Y,k) for Y in yrs for k in range(1 if Y in cov else 0,CAP)]
    C=np.full((len(cars),len(slots)),1e6)
    for i,(n,y,t) in enumerate(cars):
        lo,hi=R(n,y)
        for j,(Y,k) in enumerate(slots):
            if not ok(n,Y) or Y<lo: continue
            late=max(0,Y-max(hi,1880)) if hi>=1880 else (Y-1880)*(1+(1880-hi)/10)
            C[i,j]=late**2+0.001*t*(Y-1880)+0.01*(Y-lo)
    r,c=linear_sum_assignment(C)
    lv={Y:[] for Y in yrs}; st=[]
    for i,j in zip(r,c):
        n,y,t=cars[i]; Y=slots[j][0]; lo,hi=R(n,y); lv[Y].append((n,lo,hi,t)); st.append(max(0,Y-max(hi,1880)))
    return yrs,lv,st
if __name__=='__main__':
    cands=[1887,1900,1902,1905,1910,1915]
    res=[]
    for comb in itertools.combinations(cands,3):
        yrs,lv,st=run(comb)
        res.append((sum(d**2 for d in st),sum(d<=2 for d in st),max(st),comb))
    for r in sorted(res)[:8]: print(r)
