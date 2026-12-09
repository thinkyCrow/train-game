import sys
B=sys.argv[1]
def rd(p): return open(f"{B}/{p}",encoding="utf-8").read()
def wr(p,s): open(f"{B}/{p}","w",encoding="utf-8").write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(a[:70],c); return s.replace(a,b)
def line_starting(s,prefix):
    L=[l for l in s.split("\n") if l.startswith(prefix)]; assert len(L)==1,(prefix,len(L)); return L[0]
D="2026-12-06"
# ---------------- Rolling Stock ----------------
p="03-Content/Rolling Stock.md"; s=rd(p)
l=line_starting(s,"- **Stock cars are generic** (cattle or chickens).")
s=rep(s,l,"- **Stock cars carry one kind of livestock at a time** (cattle or chickens; decided 2026-12-06: livestock rides alone and never with another kind). **Grain (decided 2026-12-06): the platform sets its form.** Pull up to the **grain chute** for **loose** grain (box cars only; poured as from a silo; sold by amount; never mixed), or to a **crane** for **sacked** grain (box cars or flats; lifted in lots; may share a car with other packaged goods; on a flat it takes the weather risk). Both are the same good at the same price per tonne. Loose grain counts by car are in the load tables below.")
l=line_starting(s,"- **Milk, Cheese and Beer travel only in reefer cars**")
s=rep(s,l,"- ~~Milk, Cheese and Beer travel only in reefer cars, never a regular box car~~ (reversed 2026-12-06). **Perishables in box cars (decided 2026-12-06, Your idea ✓):** Fruit, Eggs, Milk, Cheese and Beer may ride in box cars, but take a **heavy loss of value** for spoilage (a flat penalty, not a spoilage system); in reefers they arrive at full value. Period basis: fruit went in ventilated box cars in the 1880s before reefers took over (the D&RG turned 20 of its 25 fruit cars into refrigerator cars in 1894–95). The size of the penalty is for the Economy model chat. Canned goods may ride in reefers as an extra car but need no reefer.")
l=line_starting(s,"- **Gondolas don't carry wood items**")
s=rep(s,l,"- ~~Gondolas don't carry wood items (Cordwood, Logs, Lumber, Timber)~~ (reversed 2026-12-06). **Wood and long goods in gondolas (decided 2026-12-06, Your idea ✓):** Lumber, Timber, Cordwood, Logs, Rails, Steel Beams and Iron Pipes may ride in gondolas, cut to the car's **inside** length. **Wood may stand no more than 10% above the top of the walls** (a volume limit), which makes low-side gondolas poor wood cars (table in \"Wood in gondolas and on staked flats\" below). Bundled and stacked goods come out of a gondola by receiving crane (Mechanics E2), so gondolas unload wood slowly; flats roll or push it off quickly.")
l=line_starting(s,"- **Cordwood rides only on staked flat cars.**")
s=rep(s,l,"- ~~Cordwood rides only on staked flat cars~~ (reversed 2026-12-06). **Stakes (decided 2026-12-06, Your idea ✓):** every flat comes with stakes, put up or taken down while stopped (a style swap, no cost). Stakes rise only as high as the load needs to reach the car's weight rating **plus 10%**, with a **1.5 m ceiling** above the deck (close to the East Broad Top log flats' stakes, about 4 ft 6 in above a 3 ft 6 in deck). The 5–10 ton flats reach their rating with wood below 1.2 m and need no stakes; the stack limit also stops unstaked flats from overloading past 10%. Light goods (Hay, Hops, Seeds) stop at the 1.5 m ceiling. Staked loads roll off when the stakes are tripped (Mechanics E2).")
l=line_starting(s,"- **Car eligibility widened (decided 2026-12-05):**")
s=rep(s,l,"- **Car eligibility (widened 2026-12-05; settled 2026-12-06):** the full list is in \"Car types and what they carry\" below. **No car carries everything:** liquids need a tank (or barrels, below), livestock a stock car, gold the secure express car; goods that need a roof may ride in open cars (flats, gondolas) at a **weather risk** (ruined or sold for less: for the Economy model chat), and perishables may ride in box cars at a spoilage penalty. **No covered gondolas or hoppers** (covered hoppers date from the 1930s and carried grain only from the late 1950s). **Box cars load and unload through side doors only** (decided 2026-12-06, Your idea ✓; no end doors, so nothing needs uncoupling and rolling loading keeps working).\n- **Second loading methods (decided 2026-12-06):** Crude Oil and Kerosene may also ship in **barrels** in box cars or on flats (as packaged goods, never with food); Grain **sacked** (above); Copper Sheets and Steel Billet keep their two methods. **Pig Iron rides in gondolas only, as loose bulk** (decided 2026-12-06: period evidence shows it handled piece by piece or dropped by casting machine into open cars; no box car, flat or drop-bottom evidence found); it tips out and never mixes.")
l=line_starting(s,"- **Deck length matters:**")
s=rep(s,l,"- ~~Deck length matters: an item longer than the deck can't be loaded~~ (superseded 2026-12-05 by cut-to-length). **Long goods are cut to the car's inside length** (decided 2026-12-06, Your idea ✓): the deck length on flats, the inside length between the end walls in gondolas.")
l=line_starting(s,"- **Mixed loads are allowed (decided 2026-12-05)**")
s=rep(s,l,"- **Mixed loads are allowed (decided 2026-12-05)** within the car's weight and volume limits. **Rules (decided 2026-12-06):** **packaged goods mix freely**; **loose bulk never mixes** (it all leaves the car at once); **livestock rides alone, one kind per car** (no cattle with chickens; Your idea ✓); **one tank holds one liquid**; **no kerosene or oil barrels in a car with food**. Period basis: less-than-carload freight packed many small consignments into one box car, and peddler cars picked them up station by station. Replaces the earlier \"only goods that mix easily\" starting point.")
s=rep(s,"- **Rails, Steel Beams and Iron Pipes are cut to the car's length and paid by the ton (decided 2026-12-05; replaces \"units reflect length\")**","- **Rails, Steel Beams and Iron Pipes are cut to the car's (inside) length and paid by the ton (decided 2026-12-05; replaces \"units reflect length\"; inside length 2026-12-06)**")
l=line_starting(s,"- **Chickens ship in a stock car**")
s=rep(s,l,"- **Chickens (decided 2026-12-06):** chickens are **livestock** (they ride alone, never with cattle). They ship in **coops** of about 24 × 18 × 15 in (an 1889 shipping-coop guide), about 9 hens of ~2.3 kg plus ~8 kg of crate: **~29 kg a coop**. Coops stack **five tiers** high. The loading lot is a **coop rack: a stack of about 34 coops, ~1 t, ~300 birds**, crane-loaded through the stock car door as one lift and carried off at the stock-car coop rate when unloaded. Loads are **limited by space** (about 80% of the floor, leaving the door and an aisle): about **6.2 t in Stock 10, 6.8 t in the SV stock cars, 7.9 t in Stock 25** (estimates; 55–70% of the ratings). For comparison, **cattle are 0.45 t a head** (decided 2026-12-06, the period railroads' \"two cattle to a ton\"): Stock 10 11 head ≈ 5.0 t, SV 12 ≈ 5.4 t, Stock 25 14 ≈ 6.4 t. Balancing the two (price per tonne, recipe yields) is for Production and prices. Period basis: poultry first went in coops in box cars; live-poultry cars (tiers of coops either side of an aisle, with an attendant) were patented in 1884.")
# Other loads chickens row
l=line_starting(s,"| Chickens (coop racks, stock cars) |")
s=rep(s,l,"| Chickens (coop racks, stock cars) | Coop racks of ~1 t (~34 coops, ~300 birds), five tiers, limited by space (decided 2026-12-06) | Stock 10 (DSP&P) ~6.2 t; Sumpter Valley stock cars ~6.8 t; Stock 25 ~7.9 t (estimates; replaces 12 / 13 / 14 racks, which were over the ratings at ~1 t a rack) |")
s=rep(s,"- Chickens in the Sumpter Valley stock cars and the Flat 5 log count wait for the loading discussion (2026-12-05). Stagecoach on the Flat 5 settled 2026-12-05 (one).","- Chickens settled 2026-12-06 (coop racks by space; \"Other loads\"). The Flat 5 log count is answered by logs by size (Loading equipment). Stagecoach on the Flat 5 settled 2026-12-05 (one).\n- Car eligibility, mixed loads, grain, second loading methods, wood in gondolas and stakes settled 2026-12-06 (\"Units and loading\", \"Car types and what they carry\"). Still to do: the caboose records desk.")
l=line_starting(s,"- **4-wheel cars:** Flat 5 (and staked)")
s=rep(s,l,l.replace("**Box 5 carries farm goods only:** Seeds, Grain, Hay Bales, Hops, Fruit. Not Cattle or Chickens (stock cars) or Eggs (need cooling, so they ride in reefers).","**Box 5 carries farm goods only:** Seeds, Grain, Hay Bales, Hops, Fruit (Fruit at the box-car spoilage penalty since 2026-12-06). Not Cattle or Chickens (stock cars). Eggs may ride at the same penalty since 2026-12-06."))
l=line_starting(s,"- **Staked flat:** the flat with stakes fitted")
s=rep(s,l,"- **Stakes:** every flat carries them as a style swapped while stopped (decided 2026-12-06; see \"Units and loading\"). The separate \"staked flat\" is folded into the Flat 5; ~~Cordwood rides only on staked flats~~ (reversed 2026-12-06).")
# Car types table
i=s.index("## Car types and what they carry"); j=s.index("| **Caboose** | From the 1840s | Crew car, no cargo |")
j=s.index("\n",j)+1
new="""## Car types and what they carry
Settled 2026-12-06 (Freight cars chat). **Main** = the goods each car was built for; **also** = goods it may carry under the widened eligibility, with the penalty noted. Period notes are research. Roofed goods = Paper, Books, Seeds, loose or sacked Grain, Hay Bales, Hops, Fruit, Canned Meat (and Canned Fruit if added), Tools, Raw Copper, boxed Copper Sheets. Perishables = Fruit, Eggs, Milk, Cheese, Beer.

| Car | Period notes | Main | Also (penalty) |
|---|---|---|---|
| **Flat** (stakes as a style, swapped when stopped) | Throughout | Lumber, Timber, Cordwood, Logs, Steel Billet, Steel Beams, Rails, Iron Pipes, Copper Sheets (crane), Minecarts, Stagecoaches, Automobiles | Copper Ingots; Raw Copper barrels; Crude Oil and Kerosene in barrels; sacked Grain (weather); other roofed goods (weather) |
| **Log car** | Logging railroads from the 1870s | Logs | – |
| **Gondola** (low-side / high-side) | Throughout | Iron, Copper and Gold Ore; Coal and Fuel Coal; Pig Iron (loose bulk, gondolas only); Steel Billet; Copper Ingots | Lumber, Timber, Cordwood, Logs (wood to 10% above the walls); Rails, Steel Beams, Iron Pipes (cut to the inside length); roofed goods (weather). Stacked goods come out by receiving crane |
| **Drop-bottom gondola** | Narrow-gauge lines used these in the hopper's role | Iron, Copper and Gold Ore; Coal and Fuel Coal | – |
| **Box** (side doors only) | Throughout | Paper, Books, Raw Copper, Copper Sheets (1 t lots), Tools, Seeds, Grain (loose at the chute, or sacked), Hay Bales, Hops, Canned Meat, Copper Ingots | Fruit, Eggs, Milk, Cheese, Beer (spoilage); Crude Oil and Kerosene in barrels (never with food) |
| **Stock** (one kind of livestock per car) | Cattle by rail from 1867; poultry first in coops in box cars, live-poultry cars patented 1884 | Cattle; Chickens (coop racks) | – |
| **Reefer** | Brewery reefers 1876; meat reefers 1878; fruit in ventilated box cars until reefers took over | Milk, Cheese, Beer, Eggs, Fruit | Canned goods (no penalty, no need) |
| **Tank** | Wooden tubs on flatcars 1865; horizontal iron tanks ~1868–69 | Water tanks carry Water; oil tanks carry Crude Oil and Kerosene; one liquid per tank | – |
| **Secure express** | Gold usually rode in baggage or express cars | Raw Gold, Gold Ingots | – |
| **Coach** | 1871 Jackson & Sharp built the first U.S. narrow-gauge car (D&RG) | Passengers | – |
| **Coach-Baggage** | Common on mixed and branch trains | Passengers + Mail | – |
| **Parlor** | Extra-fare first-class cars with armchairs, often a buffet and an open observation platform | Passengers (role waits for the loading discussion) | – |
| **Open observation** | Open-sided sightseeing cars for the canyons | Passengers (role waits for the loading discussion) | – |
| **Mail car** | Railway Post Office cars from 1864 | Mail | – |
| **Caboose** | From the 1840s | Crew car, no cargo | – |
"""
s=s[:i]+new+s[j:]
# Wood table section before "### Other loads"
k=s.index("### Other loads")
wood="""### Wood in gondolas and on staked flats (decided 2026-12-06)

Tonnes, by weight and volume (Lumber 1.75 m³ a tonne, Timber and Iron Pipes 1.6, Cordwood 2.0, Hay 4.9, Hops 4.0). Gondolas: inside volume + 10% (wood to 10% above the walls). Flats: stack to the rating + 10%, ceiling 1.5 m above the deck; shown as at the rating / with the 10% overload (overload wear past the rating).

| Gondola | Lumber | Cordwood |
|---|---|---|
| Low 5 / medium 5 | 2.3 / 3.1 t | 2.0 / 2.7 t |
| East Broad Top high 7 | 5.0 t | 4.4 t |
| Low 8 / low 10 | 3.7 / 3.3 t | 3.3 / 2.9 t |
| Medium 10 | 6.8 t | 5.9 t |
| High 10 | 9.1 t (10.3 with overload) | 9.0 t |
| High 15 | 9.8 t | 8.6 t |
| Medium 20 / SV gondola 20 | 8.7 / 10.6 t | 7.6 / 9.3 t |
| High 25 / high 32 | 12.6 / 15.6 t | 11.1 / 13.6 t |

| Flat | Lumber | Timber, Pipes | Cordwood | Hay | Hops |
|---|---|---|---|---|---|
| Flat 5 | 4.5 / 5.0 | 4.5 / 5.0 | 4.5 / 5.0 | 3.2 | 3.9 |
| Flat 8 | 7.3 / 8.0 | 7.3 / 8.0 | 7.3 / 8.0 | 5.2 | 6.3 |
| Flat 10 | 9.1 / 10.0 | 9.1 / 10.0 | 9.1 / 10.0 | 5.6 | 6.9 |
| Flat 15 | 13.6 / 15.0 | 13.6 / 15.0 | 13.6 / 13.9 | 5.6 | 6.9 |
| Flat 20 | 17.8 / 17.8 | 18.1 / 19.5 | 15.6 / 15.6 | 6.3 | 7.8 |

Stakes are needed only on Flat 15 and Flat 20 for wood (1.2–1.5 m); the 5–10 ton flats reach the rating below 1.2 m. Hay and Hops carry the weather risk on flats; Box 20 carries about 6.5 t of Hay.

"""
s=s[:k]+wood+s[k:]
s=rep(s,"Unit price = tier price per tonne × lot weight,","The **Car** column below is each good's main car; every car a good may use is in \"Car types and what they carry\". Unit price = tier price per tonne × lot weight,")
wr(p,s)
# ---------------- Mechanics ----------------
p="02-Design/Mechanics.md"; s=rd(p)
s=rep(s,"**Car eligibility widened (decided 2026-12-05; replaces \"each product rides only on a few car types\"):** goods may ride in more car types than before. How far it widens, and whether a limit against a \"god\" car that carries everything stays, is open (Pending Decisions Log).","**Car eligibility widened (decided 2026-12-05; settled 2026-12-06 in the Freight cars chat):** the full list is in Rolling Stock, \"Car types and what they carry\". No car carries everything: liquids need a tank (or barrels), livestock a stock car (one kind per car), gold the secure express car; roofed goods may ride in open cars at a weather risk and perishables in box cars at a spoilage penalty (both penalties: Economy model chat). Box cars load and unload through side doors only.")
s=rep(s,"Open: which goods may share a car, how a mixed car is shown, how it loads and unloads, and whether bulk goods load as loose quantities instead of whole units (Pending Decisions Log).","**Which goods may share a car (decided 2026-12-06):** packaged goods mix freely; loose bulk never mixes; livestock rides alone, one kind per car; one liquid per tank; no kerosene or oil barrels with food. (Display, loading and unloading of mixed cars and bulk by amount were decided 2026-12-05, below and in E2.)")
s=rep(s,"| Mixed loads | Several goods can share a car within its limits; pull up to the next platform to add another good (which goods may share a car: Freight cars and loads) |","| Mixed loads | Several goods can share a car within its limits; pull up to the next platform to add another good. Packaged goods mix freely; loose bulk never mixes; livestock rides alone, one kind per car; no oil or kerosene barrels with food |")
s=rep(s,"| Livestock and vehicles | Cattle walk up the ramp (car stopped); Stagecoaches and Automobiles roll on |","| Livestock and vehicles | Cattle walk up the ramp (car stopped); Chickens go in by crane as coop racks (~1 t stacks of coops); Stagecoaches and Automobiles roll on |")
s=rep(s,"| Bulk (Coal, Fuel Coal, ores, Grain, Water, Crude Oil, Kerosene) |","| Bulk (Coal, Fuel Coal, ores, loose Grain, Pig Iron in gondolas, Water, Crude Oil, Kerosene) |")
s=rep(s,"| Rails, Steel Beams, Iron Pipes | Cut to the car's length; paid by the ton |","| Rails, Steel Beams, Iron Pipes | Cut to the car's inside length; paid by the ton |\n| Wood and long goods in gondolas | Wood to 10% above the walls; long goods cut to the inside length; lifted out by receiving crane |\n| Stakes on flats | Every flat; swapped when stopped; stack to the rating + 10%, ceiling 1.5 m |\n| Grain | Loose at the chute (box cars only), or sacked at a crane (box cars or flats) |\n| Chickens | Coop racks of ~1 t (~34 coops, ~300 birds), five tiers, limited by space: about 6–8 t per stock car |")
s=rep(s,"(possible exception: Chickens, whose loading the Freight cars chat has not yet discussed)","(Chickens, settled 2026-12-06 in the Freight cars chat: coop racks are carried off as lots at the stock-car rate)")
s=rep(s,"- **Chickens** are crane-loaded: stackable coop racks placed through the stock car door.","- **Chickens** are crane-loaded: **coop racks** (stacks of about 34 coops, ~1 t, ~300 birds; decided 2026-12-06) placed through the stock car door, one rack per lift; coops stack five tiers and the load is limited by space (Rolling Stock).")
s=rep(s,"**Still open (Pending Decisions Log):** Chickens (coop racks like big cages; probably no stop needed; with their loading, Freight cars and loads); which goods may share a car and how far car eligibility widens (Freight cars and loads); how grain was carried (Freight cars and loads); ","**Still open (Pending Decisions Log):** weather and spoilage penalties (Economy model); whether grain industries get both a chute and a sack platform (Industries); ")
wr(p,s)
print("ok")
