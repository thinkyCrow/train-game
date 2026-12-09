import math
FT=30.25/12; FSW=math.atan(1.25/15); KN=math.radians(11.25)
def pos(c,R,s):
    th=s/R; d=math.sqrt(R*R-c*c/4)
    return (d*math.cos(th),d*math.sin(th)),(-math.sin(th),math.cos(th))
def link(car):
    c,L,kind=car
    return ((L-c)/2, None) if kind=='radial' else (FT, FSW)
def ok(A,B,R,PSW):
    (cA,LA,kA),(cB,LB,kB)=A,B
    lA,swA=link(A); lB,swB=link(B); swA=swA or PSW; swB=swB or PSW
    pa,ua=pos(cA,R,0.0); ba=(pa[0]+ua[0]*(LA/2-lA),pa[1]+ua[1]*(LA/2-lA))
    for i in range(-600,601):
        s=(LA+LB)/2+i*0.002
        pb,ub=pos(cB,R,s); bb=(pb[0]-ub[0]*(LB/2-lB),pb[1]-ub[1]*(LB/2-lB))
        vx,vy=bb[0]-ba[0],bb[1]-ba[1]; D=math.hypot(vx,vy)
        # two links lA,lB with hinge: feasible if |lA-lB|<=D<=lA+lB
        if D>lA+lB or D<abs(lA-lB): continue
        base=math.atan2(vy,vx)
        a=math.acos(max(-1,min(1,(lA*lA+D*D-lB*lB)/(2*lA*D))))
        b=math.acos(max(-1,min(1,(lB*lB+D*D-lA*lA)/(2*lB*D))))
        if a+b>KN: continue
        for sg in (1,-1):
            dA=base+sg*a; dB=base-sg*b
            angA=abs(math.atan2(ua[0]*math.sin(dA)-ua[1]*math.cos(dA),ua[0]*math.cos(dA)+ua[1]*math.sin(dA)))
            angB=abs(math.atan2(ub[0]*math.sin(dB)-ub[1]*math.cos(dB),ub[0]*math.cos(dB)+ub[1]*math.sin(dB)))
            if angA<=swA and angB<=swB: return True
    return False
def minR(A,B,PSW):
    lo,hi=15,3000
    if not ok(A,B,hi,PSW): return None
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(A,B,m,PSW): hi=m
        else: lo=m
    return hi
P=(27.33,49.5,'radial'); G=(30.5,48.0,'radial'); B20=(19.33,32.5,'f'); F5=(10,19.5,'f'); B8=(13.67,26.1,'f')
for d in (10,12,15,18,20):
    PSW=math.radians(d)
    print(f"passenger swing ±{d}°: Pullman+Pullman {minR(P,P,PSW)} ft | Pullman+Box20 {minR(P,B20,PSW)} | Pullman+Flat5 {minR(P,F5,PSW)} | Geneva+Box8 {minR(G,B8,PSW)}")
