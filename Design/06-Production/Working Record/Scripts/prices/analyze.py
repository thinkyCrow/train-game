import statistics as st, importlib
raw={}
for m in ['data','data2','data3','data4']:
    raw.update(importlib.import_module(m).raw)
def annual(txt):
    out={}
    for line in txt.strip().splitlines():
        y,rest=line.split(':'); vals=[float(v) for v in rest.split() if v!='-']
        out[int(y)]=sum(vals)/len(vals)
    return out
A={k:annual(v) for k,v in raw.items()}
# splices
A['copper']={**A['cu_lake'],**A['cu_elec']}
A['pig']={**A['pig_phila'],**A['pig_epa']}
LB=0.45359237; ST=907.18474; LT=1016.0469
conv={ # factor: series unit -> $/metric t
 'wheat':(lambda v:v/100/(60*LB)*1000,'c/bu 60 lb','Chicago'),
 'oats':(lambda v:v/100/(32*LB)*1000,'c/bu 32 lb','Chicago'),
 'cattle':(lambda v:v/100/LB*1000,'$/100 lb live','Chicago'),
 'eggs':(lambda v:v/100/(1.5*LB)*1000,'c/doz (1.5 lb)','New York'),
 'bitcoal':(lambda v:v/ST*1000,'$/short t','at mines'),
 'crude':(lambda v:v/(42*3.785411784*0.85)*1000,'$/bbl @0.85','Pa. wells'),
 'kerosene':(lambda v:v/100/(3.785411784*0.80)*1000,'c/gal @0.80','New York'),
 'pig':(lambda v:v/LT*1000,'$/long t','Phila./E. Pa.'),
 'billets':(lambda v:v/LT*1000,'$/long t','Pittsburgh'),
 'rails':(lambda v:v/LT*1000,'$/long t','Pa. mills'),
 'copper':(lambda v:v/100/LB*1000,'c/lb','New York'),
 'cu_sheet':(lambda v:v/100/LB*1000,'c/lb','New York'),
 'lead':(lambda v:v/100/LB*1000,'c/lb','New York'),
}
rows=[]
for k,(f,u,mkt) in conv.items():
    yrs={y:f(v) for y,v in A[k].items() if 1871<=y<=1929}
    vals=list(yrs.values())
    pre={y:v for y,v in yrs.items() if y<=1914}
    rows.append((k,min(yrs),max(yrs),st.median(vals),st.mean(vals),st.median(pre.values()) if pre else None,yrs.get(1913),min(vals),max(vals),u,mkt))
print(f"{'good':9s} {'years':9s} {'median':>7s} {'mean':>7s} {'med<=1914':>9s} {'1913':>7s} {'low':>6s} {'high':>6s}")
for r in rows:
    print(f"{r[0]:9s} {r[1]}-{r[2]} {r[3]:7.1f} {r[4]:7.1f} {r[5] if r[5] is None else round(r[5],1):>9} {r[6]:7.1f} {r[7]:6.1f} {r[8]:6.1f}  {r[9]} {r[10]}")
# freight
f13={1871:1.707,1872:1.676,1873:1.641,1874:1.530,1875:1.360,1876:1.189,1877:1.147,1878:1.051,1879:0.902,1880:1.011,1881:0.942,1882:0.945,1883:0.991,1884:0.915,1885:0.827,1886:0.857,1887:0.817,1888:0.775,1889:0.809,1890:0.803}
fall={1888:1.001,1889:0.922,1890:0.941,1891:0.895,1892:0.898,1893:0.878,1894:0.860,1895:0.839,1896:0.806,1897:0.798,1898:0.753,1899:0.724,1900:0.729,1901:0.750,1902:0.757,1903:0.763,1904:0.780,1905:0.766,1906:0.748,1907:0.759,1908:0.754,1909:0.763,1910:0.753,1911:0.757,1912:0.744,1913:0.729,1914:0.737,1915:0.735,1916:0.719,1917:0.728,1918:0.862,1919:0.987,1920:1.069,1921:1.294,1922:1.194,1923:1.132,1924:1.132,1925:1.114,1926:1.096,1927:1.095,1928:1.094,1929:1.088}
ratio=st.mean(fall[y]/f13[y] for y in (1888,1889,1890))
spl={y:(f13[y]*ratio if y<1888 else fall[y]) for y in range(1871,1930)}
raw13={y:(f13[y] if y<1888 else fall[y]) for y in range(1871,1930)}
for name,s in (('spliced x%.2f'%ratio,spl),('unspliced',raw13)):
    v=list(s.values()); print(f"\nfreight {name}: median {st.median(v):.3f} mean {st.mean(v):.3f} c/short-ton-mile; 1871 {s[1871]:.3f} 1913 {s[1913]:.3f} 1929 {s[1929]:.3f}")
m=st.median(spl.values())
print(f"per metric t-mile {m*1.10231:.3f} c; per metric t-km {m*1.10231/1.609344:.3f} c")
