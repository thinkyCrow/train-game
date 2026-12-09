import math
LC=30.25/12          # butt to coupling line, ft (MCB 1909)
SW=math.atan(1.25/15) # shank swing each side: 1.25 in clearance each side at carrier ~15 in ahead of butt (estimate)
KN=math.radians(11.25) # angling between two coupled heads (10A contour figure)
def pos(c,R,s):
    # car whose centre is at arc length s; truck centres (or axles) c apart on circle R
    th=s/R; d=math.sqrt(R*R-c*c/4)
    return (d*math.cos(th),d*math.sin(th)),(-math.sin(th),math.cos(th))
def ok(A,B,R):
    (cA,LA),(cB,LB)=A,B
    (pa,ua)=pos(cA,R,0.0)
    ba=(pa[0]+ua[0]*(LA/2-LC),pa[1]+ua[1]*(LA/2-LC))
    best=None
    for i in range(-400,401):
        s=(LA+LB)/2+i*0.002
        (pb,ub)=pos(cB,R,s)
        bb=(pb[0]-ub[0]*(LB/2-LC),pb[1]-ub[1]*(LB/2-LC))
        vx,vy=bb[0]-ba[0],bb[1]-ba[1]; D=math.hypot(vx,vy)
        if D>2*LC: continue
        bend=2*math.acos(D/(2*LC))
        if bend>KN: continue
        base=math.atan2(vy,vx); half=bend/2
        for sg in (1,-1):
            dA=base+sg*half; dB=base-sg*half
            aA=math.atan2(ua[0]*math.sin(dA)-ua[1]*math.cos(dA),ua[0]*math.cos(dA)+ua[1]*math.sin(dA))
            aB=math.atan2(ub[0]*math.sin(dB)-ub[1]*math.cos(dB),ub[0]*math.cos(dB)+ub[1]*math.sin(dB))
            m=max(abs(aA),abs(aB))
            if best is None or m<best: best=m
    return best is not None and best<=SW, best
def minR(A,B):
    for R in range(20,2000):
        if ok(A,B,R)[0]: return R
cars={"Coach (Pullman)":(27.33,49.5),"Coach (Geneva)":(30.5,48.0),"Box 20":(19.33,32.5),"Box 8":(13.67,26.1),"Flat 5":(10,19.5),"Box 5":(7,17.5),"Caboose S":(8,18.5)}
print(f"shank swing ±{math.degrees(SW):.1f}°, knuckle angling {math.degrees(KN):.2f}°")
for A,B in [("Box 5","Box 5"),("Flat 5","Flat 5"),("Box 8","Box 8"),("Box 20","Box 20"),("Coach (Pullman)","Coach (Pullman)"),("Box 20","Flat 5"),("Box 8","Box 5"),("Coach (Pullman)","Box 20"),("Coach (Pullman)","Flat 5")]:
    R=minR(cars[A],cars[B]); print(f"{A:16s} + {B:16s}: tightest {R} ft ({5729.6/R:.0f}°)")
