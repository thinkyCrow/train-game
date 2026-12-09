# 2026-12-07 Freight cars chat: Explosives car and mixing rules; hog items to pending
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,o,n):
    assert s.count(o)==1,(s.count(o),o[:70]); return s.replace(o,n)
RULE=("**Explosives (decided 2026-12-07, Your idea ✓):** box cars only; **never in a car with hazardous or flammable goods, and those goods never go into a car holding Explosives** (currently Crude Oil, Kerosene, Gasoline and Lubricating Oil in barrels; Whiskey to confirm). "
      "An Explosives car **can explode** (knocks and fire as triggers; sensitivity and blast tuned in the Wear and damage chat, kept neither too touchy nor too insensitive). "
      "Period basis: the ARA's 1908 rules treated explosives and inflammable articles as separate classes; explosives cars were tight box cars kept clear of sparks, and blasts came from switching shocks and fire.")
p="03-Content/Rolling Stock.md"; s=load(p)
s=rep(s,"**no kerosene or oil barrels in a car with food**. Period basis:","**no kerosene or oil barrels in a car with food**; "+RULE+" Period basis (mixed loads):")
save(p,s)
p="02-Design/Mechanics.md"; s=load(p)
s=rep(s,"one liquid per tank; no kerosene or oil barrels with food. (Display,","one liquid per tank; no kerosene or oil barrels with food; Explosives ride in box cars only, never with hazardous or flammable goods (either way), and the car can explode (decided 2026-12-07; Rolling Stock; tuning with Wear and damage). (Display,")
s=rep(s,"livestock rides alone, one kind per car; no oil or kerosene barrels with food |","livestock rides alone, one kind per car; no oil or kerosene barrels with food; Explosives never share a car with hazardous or flammable goods |")
save(p,s)
p="06-Production/Decision Log.md"; L=load(p).split('\n')
rev=[i for i,l in enumerate(L) if l.startswith('## Reversed')][0]
last=max(i for i,l in enumerate(L[:rev]) if l.startswith('| 2026-12-0'))
L.insert(last+1,"| 2026-12-07 | ✓ | Explosives ride in box cars only; they may not be loaded into a car holding hazardous or flammable goods, nor those goods into a car holding Explosives (Crude Oil, Kerosene, Gasoline, Lubricating Oil; Whiskey to confirm); an Explosives car can explode, its sensitivity tuned in Wear and damage | Explosives as an ordinary box-car load; banning only oils | Period practice: separate classes for explosives and inflammables (ARA 1908); blasts came from switching shocks and fire | Wear and damage tuning; playtesting |")
save(p,'\n'.join(L))
p="06-Production/Working Record/Pending Decisions Log.md"; s=load(p)
anchor=[l for l in s.split('\n') if l.startswith('| **Map and world design** | Hazards the cupola flags')][0]
s=rep(s,anchor,anchor+
"\n| **Wear and damage** | Explosives car blast (decided 2026-12-07, user's idea; Rolling Stock, Mechanics E2) | An Explosives car can explode. To tune: what sets it off (hard knocks past a threshold, fire after a wreck), how likely, and the blast's reach on neighbouring cars and track; neither too touchy nor too insensitive (user). Period basis: the 1903 Crestline blast was probably a switching shock; spark-tight cars and placement away from the engine were the precautions |"
"\n| **Freight cars and loads (open)** | Whiskey with Explosives | Is Whiskey (high-proof spirit) one of the flammable goods barred from an Explosives car? |"
"\n| **Freight cars and loads (open) / Production and prices** | Hogs: decks and price | **Decks:** period hogs rode double-deck (D&RG narrow-gauge 5500-series stock cars, ACF 1904, included double-deckers; older cars got a middle deck later). Our Stock 25 is that 1904 series. A second deck roughly doubles a car's hogs (SV stock ~42 → ~84 head, ~4.3 → 8.6 t; Stock 25 ~51 → ~102, 5.2 → 10.4 t, at ~4.1 sq ft and ~225 lb a hog) and would outweigh cattle per car (user: needs more investigation). **Yield:** usable meat about 50–55% of live weight for hogs against about 40% for cattle; the Cannery swap (about 3.5 t of Hogs for 11 Cattle) already matches. **Price:** Hogs $170/t is about 1.6× Cattle $107/t, but period live prices per hundredweight were about equal (Fort Dodge 1890: hogs $3.70–3.80, cattle about $3.00+; Chicago cattle $4–6 in the 1870s–1890s); for Production and prices if the user agrees |")
save(p,s)
print("ok")
