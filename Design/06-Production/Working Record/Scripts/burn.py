src=open('/home/claude/crane/topup.py').read()
i=src.index('E=['); depth=0
for j in range(i+2,len(src)):
    if src[j]=='[': depth+=1
    elif src[j]==']':
        depth-=1
        if depth==0: end=j; break
ns={}; exec(src[:end+1],ns); rate=ns['rate']
res={'W':[], 'C':[]}
def burn(grate,fb,tubes,d,L,f,econ=1.0):
    mx=fb*55+tubes*rate(d,L)
    lbh=mx*(0.25/6.75 if f=='C' else 0.20/3)*econ
    return 7.4*grate*2.2046/lbh*60
for n,f,g,fb,tu,d,L in ns['E']:
    for ff in (f.split('/') if '/' in f else [f]):
        res[ff].append((round(burn(g,fb,tu,d,L,ff),1),n))
for k in res:
    r=sorted(res[k]); print(k,'burn min',r[0],r[-1],' top-up',round(r[0][0]*0.4,1),round(r[-1][0]*0.4,1), 'n',len(r))
print('K-27 simple',round(burn(30.2,106,2027,2.0,14+5.5/12,'C'),1),'compound',round(burn(30.2,106,2027,2.0,14+5.5/12,'C',0.78),1))
print('Porter starter old',round(burn(3.2,22,143,1.75,7.08,'W'),1),'new',round(burn(2.6,17.6,114.4,1.75,7.08,'W'),1))
print('Porter 0-4-2T old',round(burn(3.5,25,170,1.75,7.17,'W'),1),'new',round(burn(4.2,29.9,203,1.75,7.17,'W'),1))
