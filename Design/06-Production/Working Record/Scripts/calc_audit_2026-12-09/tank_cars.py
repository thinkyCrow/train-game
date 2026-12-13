"""Audit check (2026-12-09): tank cars. Formula weights (flat + 1.33 lb/gal), litres, and Car Prototypes derived values
(axle loads, Davis rolling resistance), from the figures in the notes. Prints every row with a flag where it differs."""
import math
hu=lambda x,d=1: math.floor(round(x*10**d,6)+0.5)/10**d
GAL=3.785411784; LB=0.45359237
# name, axles, empty lb (note), gallons, density t per 1000 L, flat lb, derived-row figures from Car Prototypes
cars=[('Water tank 1,000 gal',2,5330,1000,1.0,4000,(1.2,3.1,23.1,61,9.8,67)),
('Oil tank 2,000 gal',4,11360,2000,0.85,8700,(1.3,2.9,21.7,123,10.4,133)),
('Water tank 2,000 gal',4,12810,2000,1.0,10150,(1.5,3.3,19.4,124,9.2,135)),
('Coffin tank 3,000 gal (oil)',4,15190,3000,0.85,11200,(1.7,4.1,16.6,126,7.7,140)),
('Water tank 3,000 gal',4,15190,3000,1.0,11200,(1.7,4.6,16.6,126,7.1,142)),
('Oil tank 4,500 gal',4,19935,4500,0.85,13950,(2.3,5.9,12.9,129,5.8,150)),
('Water tank 4,000 gal',4,19270,4000,1.0,13950,(2.2,6.0,13.3,129,5.7,150)),
('Oil tank 6,000 gal (steel frame)',4,24150,6000,0.85,None,(2.7,7.6,10.9,132,4.8,159)),
('Water tank 6,000 gal (steel frame)',4,24150,6000,1.0,None,(2.7,8.4,10.9,132,4.4,164)),
('Oil tank 5,500 gal (No. 187)',4,18500,5500,0.85,None,(2.1,6.5,13.8,128,5.3,153))]
for n,ax,W,gal,rho,flat,(ae,al,de,dle,dl,dll) in cars:
    msgs=[]
    if flat is not None and flat+1.33*gal!=W: msgs.append(f'weight {flat}+{1.33*gal:.0f}={flat+1.33*gal:.0f} vs {W}')
    load_kg=gal*GAL*rho; Wl=W+load_kg/LB
    def davis(w):
        st=w/2000; d=1.3+29/(st/ax); return d, d*st
    e=(hu(W*LB/1000/ax), hu(Wl*LB/1000/ax), hu(davis(W)[0]), round(hu(davis(W)[1],0)), hu(davis(Wl)[0]), round(hu(davis(Wl)[1],0)))
    cur=(ae,al,de,dle,dl,dll)
    raw=(W*LB/1000/ax, Wl*LB/1000/ax, davis(W)[0], davis(W)[1], davis(Wl)[0], davis(Wl)[1])
    for lab,c,x,r in zip(('axle empty','axle loaded','davis empty','lb empty','davis loaded','lb loaded'),cur,e,raw):
        if c!=x: msgs.append(f'{lab}: table {c}, calc {r:.3f} -> {x} ({abs(c-r)/r*100:.1f}% off)')
    print(n,'| load %.2f t, loaded %.0f lb |'%(load_kg/1000,Wl),'OK' if not msgs else '; '.join(msgs))
print('steel frame: 0.87*(1630+570*25+100*27) =',0.87*(1630+570*25+100*27),'+ tank',1.33*6000)
print('crude load 4,500 gal with tank, lb:', 4500*GAL*0.85/LB, '+ tank 5985 =', 4500*GAL*0.85/LB+5985)
for g in (1000,2000,3000,4000,4500,5500,6000): print(g,'gal =',round(g*GAL,1),'L')
