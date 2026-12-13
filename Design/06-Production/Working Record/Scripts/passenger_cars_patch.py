import sys,re
B=sys.argv[1]
def rd(p): return open(f"{B}/{p}",encoding="utf-8").read()
def wr(p,s): open(f"{B}/{p}","w",encoding="utf-8").write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(a[:70],c); return s.replace(a,b)
MOVE={"Combination (Auraria)":(8,5),"Coach (Denver)":(14,8),"Coach (Geneva)":(15,14),"Coach (Como)":(20,15),"Combination (#26)":(21,20),"Coach (D&RG 280)":(5,21),"Open observation (Royal Gorge)":(30,17)}
def relevel(s,label):
    out=[];n=0
    for l in s.split("\n"):
        for name,(o,nw) in MOVE.items():
            pre=f"| {name} | {o} |"
            if l.startswith(pre):
                l=f"| {name} | {nw} |"+l[len(pre):]; n+=1
        out.append(l)
    print(label,"relevelled",n); return "\n".join(out)
# Car Prototypes
p="03-Content/Car Prototypes.md"; s=rd(p); s=relevel(s,p)
LOAD={"| Combination (#23/#25) |":"24 seats (6 rows of 2+2) and a baggage end; game load 24 passengers + ~86 mail sacks (2026-12-06)",
}
def setload(s,prefix,old,new):
    L=[l for l in s.split("\n") if l.startswith(prefix) and old in l]; assert len(L)==1,(prefix,len(L))
    return s.replace(L[0],L[0].replace(old,new))
W="game load waits for the loading discussion"
s=setload(s,"| Combination (#23/#25) |",W,"game load 24 passengers + ~86 mail sacks (2026-12-06)")
s=setload(s,"| Coach (ex-AT&SF) |",W,"game load ~40 passengers (est., length rule, 2026-12-06)")
s=setload(s,"| Coach (D&RG 280) |",W,"game load 44 passengers (2026-12-06)")
s=setload(s,"| Mail (D&RG 119) |",W,"game load ~146 mail sacks (~5.1 t; mail room about half the car, by volume, 2026-12-06)")
s=setload(s,"| Mail (D&RG 53) |",W,"game load ~120 mail sacks (~4.2 t; by volume, 2026-12-06)")
s=setload(s,"| Combination (Auraria) |",W,"game load 15 passengers + ~99 mail sacks (2026-12-06; ross-crain says 11 rows of 2+1, flagged)")
s=setload(s,"| Coach (Denver) |",W,"game load ~30 passengers (est., length rule, 2+1; the tight-curve coach, 2026-12-06)")
s=setload(s,"| Coach (Geneva) |",W,"game load 42 passengers (21 double seats; 23 in 1916; a plain coach: the \"chair car\" label traces to a misattributed drawing, 2026-12-06)")
s=setload(s,"| Coach (Como) |",W,"game load 46 passengers (23 double seats, 2026-12-06)")
s=setload(s,"| Combination (#26) |",W,"game load 28 passengers + ~99 mail sacks (2026-12-06)")
s=setload(s,"| Coach (Pullman) |",W,"game load ~48 passengers (est., length rule, 2026-12-06)")
s=setload(s,"| Parlor (Ouray) |","role and load wait for the loading discussion","48 passengers, big parlor (fare ×2) (1923 roster p. 106 checked on the page image, 2026-12-06)")
s=setload(s,"| Parlor (Durango) |","role and load wait for the loading discussion","24 passengers, small parlor (fare ×3) (1923 roster p. 106, 2026-12-06)")
s=setload(s,"| Open observation (Royal Gorge) |","role and load wait for the loading discussion","48 passengers, fare ×1.5 plus the scenery bonus (2026-12-06)")
s=setload(s,"| Open observation (Royal Gorge) |","takes the level 30 slot that Secure express L held","moved to level 17 (1905) under build-year order, 2026-12-06")
wr(p,s)
# Rolling Stock
p="03-Content/Rolling Stock.md"; s=rd(p); s=relevel(s,p)
L=[l for l in s.split("\n") if l.startswith("- **Passenger coaches:**")]; assert len(L)==1
s=s.replace(L[0],"- **Passenger cars (decided 2026-12-06):** **passengers = seats on record**; where the South Park lists count double seats (1885), double them; where no figure was printed, the **length rule** (about 4 ft for stove and toilet, a row every 3.1 ft, 4 across, 3 across in the 7 ft 7 in Hallack cars). Loads: BD&Co Coach-Baggage 24, BD&Co Coach ~40, Auraria 15, Denver ~30 (the tight-curve coach), Geneva 42, Como 46, Ohio Falls Coach-Baggage 28, Rico 44, Pullman ~48, parlors Ouray 48 and Durango 24, open observation 48 (Car Prototypes). Passengers are counted per head. **Unlock order follows build year** within the passenger slots (2026-12-06; Unlocks by Level). **Fare tiers (decided 2026-12-06, Your idea ✓; values for Production and prices):** base cars ×1, **named** cars ×1.5 (Auraria, Denver, Geneva, Como, Rico), **specialty** cars at least ×1.5 (open observation ×1.5), **big parlors** (46–48 seats, Ouray) ×2, **small parlors** (24 seats, Durango) ×3. The open observation car also raises the **mileage rate inside scenic zones** (zones: Map and world design; mileage rate: Economy model). **Boarding:** passengers line up at the car door and walk on at **1.5 s each**, through **both end doors on coaches** (and parlors) and **one door on coach-baggage cars**; unloading takes about the same. **Passenger weight:** adults only, a lopsided mix (about 45–100 kg plus 0–15 kg of hand luggage) averaging **150 lb (68 kg)**, the usual rule of thumb; a full 44-seat coach carries about 3.0 t. The small 4-wheel passenger-line cars are deferred.")
L=[l for l in s.split("\n") if l.startswith("- **Mail:** the **combinations**")]; assert len(L)==1
s=s.replace(L[0],"- **Mail (decided 2026-12-06): by volume.** Sacks of about 35 kg and 0.15 m³, stacked 1.5 m high in the mail room: coach-baggage cars about **86–99 sacks** (3.0–3.5 t; the room is the body less its seat rows), mail cars about **146 (D&RG 119) and 120 (D&RG 53)** (4.2–5.1 t; half the car is the sorting room). Mail is **craned in netted lots** (about 28 sacks a tonne) through the baggage door and comes off the same way. Sack price and pacing: Production and prices with the Passengers and mail chat. **Mail units are sacks.**")
s=rep(s,"| Passengers | 1 passenger | Small coaches 28–36; large coaches 44–52; combinations about 20; parlors and the open observation car wait for the loading discussion |","| Passengers | 1 passenger (adult, ~68 kg average) | Seats on record (2026-12-06): coaches ~30–48, coach-baggage 15–28, parlors 24 / 48, open observation 48 (see \"Units and loading\") |")
s=rep(s,"| Mail | 1 sack | Combinations 16; mail cars 30 |","| Mail | 1 sack (~35 kg, 0.15 m³) | By volume (2026-12-06): coach-baggage ~86–99; mail cars ~120–146 |")
s=rep(s,"| Passengers | Coach, Combination | 1 passenger | $10 |","| Passengers | Coach, Coach-Baggage, Parlor, Open observation | 1 passenger | $10 (base; car fare tiers ×1 / ×1.5 / ×2 / ×3, values to be set) |")
L=[l for l in s.split("\n") if l.startswith("| **Parlor** |")]; assert len(L)==1
s=s.replace(L[0],"| **Parlor** | Extra-fare first-class cars with armchairs, often a buffet and an open observation platform | Passengers: big parlors (46–48 seats) fare ×2, small parlors (24 seats) ×3 | – |")
L=[l for l in s.split("\n") if l.startswith("| **Open observation** |")]; assert len(L)==1
s=s.replace(L[0],"| **Open observation** | Open-sided sightseeing cars for the canyons | Passengers: fare ×1.5 plus a higher mileage rate inside scenic zones | – |")
wr(p,s)
# Unlocks by Level
p="03-Content/Unlocks by Level.md"; s=rd(p)
def lvl(s,n,old,new):
    L=[l for l in s.split("\n") if l.startswith(f"| {n} |")]; assert len(L)==1,n
    assert old in L[0],(n,old); return s.replace(L[0],L[0].replace(old,new))
s=lvl(s,5,"Coach (D&RG 280)","Combination (Auraria)")
s=lvl(s,8,"Combination (Auraria)","Coach (Denver)")
s=lvl(s,14,"Coach (Denver)","Coach (Geneva)")
s=lvl(s,15,"Coach (Geneva)","Coach (Como)")
s=lvl(s,17,"Parlor (Durango) |","Parlor (Durango), Open observation (Royal Gorge) |")
s=lvl(s,20,"Coach (Como)","Combination (#26)")
s=lvl(s,21,"Combination (#26)","Coach (D&RG 280)")
s=lvl(s,30,"Open observation (Royal Gorge)","–")
s=s.rstrip("\n")+"\n\n**Passenger cars in build-year order (decided 2026-12-06, Freight cars chat):** the passenger slots at levels 5, 8, 14, 15, 20 and 21 are filled in build order (Auraria 1874, Denver 1874, Geneva 1878, Como 1879, Ohio Falls Coach-Baggage 1879, Rico 1880); the open observation car moved from level 30 to level 17 (in the 1904 folio, so 1904 at the latest).\n"
wr(p,s)
# Mechanics
p="02-Design/Mechanics.md"; s=rd(p)
s=rep(s,"- **Mail** goes several sacks per trip.","- **Mail** (decided 2026-12-06): craned in **netted lots** (about 28 sacks a tonne) through the baggage door, and lifted off the same way.\n- **Passengers** (decided 2026-12-06, user's idea): line up at the car door on the platform and walk on at **1.5 s each**, through both end doors on coaches and parlors and one door on coach-baggage cars (a 44-seat coach about 33 s; a platform as long as the train boards every car at once). They walk off at about the same rate.")
wr(p,s)
print("ok")
