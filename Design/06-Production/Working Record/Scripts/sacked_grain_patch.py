# 2026-12-06 Freight cars chat: sacked grain = packaged, to the 2/3 door line; overload refinement merged; grain table on the door line
import sys
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,old,new,n=1):
    c=s.count(old); assert c==n,(c,old[:80]); return s.replace(old,new)
def line_starting(s,prefix,contains=''):
    L=[l for l in s.split('\n') if l.startswith(prefix) and contains in l]; assert len(L)==1,(prefix,len(L)); return L[0]

# Mechanics
p="02-Design/Mechanics.md"; s=load(p)
old_over=line_starting(s,"- **Bulk overage (decided 2026-12-05):**")
old_ref=line_starting(s,"- **Overload refined (decided 2026-12-05, Freight cars chat, user):**")
new_over=("- **Bulk overage and overload (decided 2026-12-05; the Freight cars chat's refinement merged in 2026-12-06):** loose bulk (Coal, Fuel Coal, Iron Ore, Copper Ore, Gold Ore and Grain) loads by amount. **Where weight is the limit, loading may go on past the rating until the car's volume is full**; weight over the rating takes overload wear. **Open-top cars** (gondolas and drop-bottoms) may also carry a **heap up to 10% over their volume** before it spills, only where a heap makes sense (e.g. extra coal heaped in a gondola). **Closed cars (box cars, reefers, tank cars) are held to their volume**, since the load is confined on four sides. **Grain in box cars fills only to the door line, ⅔ of the inside height** (grain doors), **loose or sacked** (decided 2026-12-06: sacked grain counts as packaged goods but is stacked no higher than the door line, about 5 sacks, leaving about 2 ft under the roof); other packaged goods fill to the roof and never pass the car's limits. Period basis: coal-car capacities quoted with a heap adding up to about 10%, and tariffs capping loads at 10% over the marked capacity; recorded grain load lines sat between half and three-quarters of the height (an 1895 Minnesota law barred loading above a car's grain line). **Penalty:** weight over the car's rating feeds the wear and damage system as an overload multiplier, like the other over-limits (rates set in the wear and damage chat). **Liquids (decided 2026-12-05):** a tank fills to its full volume even where that passes the weight rating; weight over the rating takes the same overload wear (no allowance past the tank's volume).")
s=rep(s,old_over+"\n"+old_ref+"\n",new_over+"\n")
s=rep(s,"Stopping at the right moment is the skill: loose bulk can run 10% over before it spills (a heap above the sides in open-top cars only); overflow is lost |",
 "Stopping at the right moment is the skill: past the weight rating the car takes overload wear, open-top cars heap 10% over their volume before spilling, and grain in box cars stops at the ⅔ door line; overflow is lost |")
s=rep(s,"Solids: up to 10% over before spilling (heap only in open-top cars; closed cars held to their volume). Liquids:",
 "Solids: past the weight rating up to the car's volume; a 10% heap over the volume in open-top cars only; closed cars held to their volume, Grain in box cars to the ⅔ door line (loose or sacked). Liquids:")
save(p,s)

# Rolling Stock
p="03-Content/Rolling Stock.md"; s=load(p)
s=rep(s,"(box cars or flats; lifted in lots; may share a car with other packaged goods; on a flat it takes the weather risk). Both are the same good at the same price per tonne. Loose grain counts by car are in the load tables below.",
 "(box cars or flats; lifted in lots; may share a car with other packaged goods; on a flat it takes the weather risk). Both are the same good at the same price per tonne. **Sacked grain counts as packaged goods** (decided 2026-12-06, Your idea ✓): never over the car's limits, and **in box cars stacked no higher than the ⅔ door line**, like loose grain (about 5 sacks high). Loose grain counts by car are in the load tables below.")
old72=line_starting(s,"- **Exception, loose bulk (decided 2026-12-05):**")
new72=("- **Exception, loose bulk (decided 2026-12-05; refinement merged 2026-12-06):** Coal, Fuel Coal, Iron Ore, Copper Ore, Gold Ore and Grain load by amount; where weight is the limit, loading may go on past the rating until the volume is full, with overload wear (Mechanics E2b). Open-top cars (gondolas, drop-bottoms) may also heap up to 10% over their volume before spilling; box cars, reefers and tanks are held to their volume, and Grain in box cars (loose or sacked) stops at the ⅔ door line. Liquids (decided 2026-12-05): a tank fills to its full volume even past its weight rating, with the same overload wear.")
s=rep(s,old72,new72)
s=rep(s,"decided 2026-12-05; packaged goods fill to the roof. At current ratings Grain still reaches the weight rating first in every box car.",
 "decided 2026-12-05; packaged goods fill to the roof, except **sacked Grain, which also stops at the door line** (decided 2026-12-06). Grain fills at 0.77 t/m³ loose (wheat, 48.25 lb/cu ft, FAO) and about 0.70 t/m³ sacked (bags take about 10% more space). The door line limits loose Grain before the rating in Box 20 (17 t) and Box 25 (18 t); every other box car reaches its rating first (table below, corrected 2026-12-06).")
s=rep(s,"| Box 20 | 24 | 18 | 18 | 10 | 10 | 10 | 24 |","| Box 20 | 24 | 18 | 17 | 10 | 10 | 10 | 24 |")
s=rep(s,"| Box 25 | 30 | 22 | 22 | 12 | 10 | 10 | 30 |","| Box 25 | 30 | 22 | 18 | 12 | 10 | 10 | 30 |")
s=rep(s,"Books and Canned Meat load like Fruit; Raw Copper and boxed Copper Sheets like Tools (an odd count of Raw Copper is allowed).",
 "Books and Canned Meat load like Fruit; Raw Copper and boxed Copper Sheets like Tools (an odd count of Raw Copper is allowed). Grain is loose tonnes to the ⅔ door line (corrected 2026-12-06: Box 20 17, Box 25 18); sacked Grain gives the same counts except Box 20 15 t and Box 25 16 t.")
save(p,s)

# Decision Log
p="06-Production/Decision Log.md"; s=load(p)
anchor=line_starting(s,"| 2026-12-06 |  | Cleared-names row closed")
s=rep(s,anchor,anchor+"\n| 2026-12-06 | ✓ | Sacked grain counts as packaged goods (never over the car's limits) and in box cars is stacked no higher than the ⅔ door line, like loose grain (about 5 sacks; ~2 ft left under the roof) | Sacks to the roof; sacks to ~1 ft under the roof (85%) | Sacks would not have been stacked to the roof; one grain line for both forms | A period source on sack stacking in cars |"
 "\n| 2026-12-06 |  | Grain load table corrected to the ⅔ door line: Box 20 17 t, Box 25 18 t (loose wheat 0.77 t/m³); sacked Box 20 15 t, Box 25 16 t; other box cars unchanged (rating first) | – | The table had used the weight rating only | – |"
 "\n| 2026-12-06 |  | Overload refinement merged into Mechanics E2b's bulk overage rule (one bullet) and into Rolling Stock and the E2c summary | Leaving it for the Loading equipment chat | Housekeeping; no rule changed | – |")
r=line_starting(s,"| 2026-12-05 | Loose bulk up to 10% over the first limit")
s=rep(s,r,r+"\n| 2026-12-05 | Packaged goods fill a box car to the roof (sacked grain included) | User, 2026-12-06: sacks would not have been stacked to the roof | Sacked grain stops at the ⅔ door line like loose grain |")
save(p,s)

# Pending log
p="06-Production/Working Record/Pending Decisions Log.md"; s=load(p)
s=rep(s,'(used by the Tank cars and Engines chats; the list stays in Car Prototypes, "Display names"). Still open:',
 '(used by the Tank cars and Engines chats; the list stays in Car Prototypes, "Display names"). The overload refinement was merged into Mechanics E2b on 2026-12-06 (Freight cars chat). Nothing open.')
s=rep(s,"\n| Item | State | Next step |\n|---|---|---|\n"+line_starting(s,"| Overload refinement |")+"\n","\n")
save(p,s)
print("ok")
