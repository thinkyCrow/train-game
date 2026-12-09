import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import derive3 as d, cars as c
L15={g:v[1] for g,v in c.L.items()}
L15.update({'Books':13.5,'Canned Meat':13.5,'Raw Copper':12,'Copper Sheets':12,'Copper Ore':13,'Steel Beams':12,'Minecarts':12,'Crude Oil':11.3,'Logs':12,'Cordwood':10})
def check(P,label):
    print('==',label)
    for i,o in d.R:
        for g in o:
            ins=[x for x in i if x in P]
            dt=max(ins,key=lambda x:P[x]); okt=P[g]>P[dt]
            cin=[x for x in ins if x in L15]
            if g in L15 and cin:
                dc=max(cin,key=lambda x:P[x]*L15[x]); vc=P[g]*L15[g]; okc=vc>P[dc]*L15[dc]
                print(f"{g:14s} t:{'ok ' if okt else 'FAIL'} {P[g]:5.0f} vs {dt} {P[dt]:5.0f} | car:{'ok ' if okc else 'FAIL'} {vc:6.0f} vs {dc} {P[dc]*L15[dc]:6.0f}")
            else:
                print(f"{g:14s} t:{'ok ' if okt else 'FAIL'} {P[g]:5.0f} vs {dt} {P[dt]:5.0f} | car: n/a")
if __name__=='__main__': check(d.D,'tuned set')
