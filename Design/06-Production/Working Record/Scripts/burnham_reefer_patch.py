import sys
B=sys.argv[1]
def rd(p): return open(f"{B}/{p}",encoding="utf-8").read()
def wr(p,s): open(f"{B}/{p}","w",encoding="utf-8").write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(a[:60],c); return s.replace(a,b)
p="03-Content/Car Prototypes.md"; s=rd(p)
s=rep(s,"| Reefer 20 | 18 | D&RGW 1908 30-ft reefer (Series 32–69, ACF) |","| Reefer 20 | 18 | D&RG 1908 30-ft reefer, class 4r (Nos. 32–81, 50 cars, built at the D&RG's Burnham shops, August 1908) |")
s=rep(s,"24,400 lb (1923 roster) | 20 tons / 1,031","24,400 lb (1923 roster; HOn3 Annual gives 26,400) | 20 tons / 1,031")
s=rep(s,"| Reefer 20 | 18 | 1908 AC&F 20-ton Reefer (builder flagged: one source says Burnham) |","| Reefer 20 | 18 | 1908 Burnham 20-ton Reefer |")
s=rep(s,"**South Baker** for the SV's shops.","**South Baker** for the SV's shops (Burnham cleared by the user's trademark check, 2026-12-06).")
wr(p,s)
p="06-Production/Working Record/Pending Decisions Log.md"; s=rd(p)
lines=s.split("\n"); n0=len(lines)
lines=[l for l in lines if not (l.startswith('| "Burnham" as a shop name |') or l.startswith('| Reefer 20 builder |'))]
assert n0-len(lines)==2; wr(p,"\n".join(lines))
p="06-Production/Decision Log.md"; s=rd(p)
i=s.index("\n## Reversed decisions"); head=s[:i].rstrip("\n"); tail=s[i:]
head+="\n| 2026-12-06 | ✓ | \"Burnham\" (D&RG Denver shops) cleared for display names by the user's trademark check | – | Same test as the railroad names | – |"
head+="\n| 2026-12-06 |  | Reefer 20 = 1908 Burnham 20-ton Reefer: the D&RG built the class 4r reefers (Nos. 32–81, 50 cars) at Burnham in August 1908 (Durango Railroad Historical Society; HOn3 Annual); prototype row corrected from \"Series 32–69, ACF\"; weight kept at the 1923 roster's 24,400 lb (HOn3 Annual: 26,400) | AC&F | Two sources name the D&RG shops; none found for AC&F | – |\n"
s=head+tail
s=s.rstrip("\n")+"\n| 2026-12-05 | Reefer 20 display name 1908 AC&F 20-ton Reefer (builder flagged) | The sources say the D&RG built the series at Burnham | 1908 Burnham 20-ton Reefer (2026-12-06) |\n"
wr(p,s)
p="06-Production/Working Record/Start Here.md"; s=rd(p)
s=rep(s,"(poured goods in box cars to a ⅔ door line).","(poured goods in box cars to a ⅔ door line). Burnham cleared (user's trademark check) and Reefer 20 named 1908 Burnham 20-ton Reefer, 2026-12-06.")
wr(p,s)
p="06-Production/Version History/Version History.md"; s=rd(p)
L=s.split("\n")
L.insert(133+1,"| 2026-12-06 0025 before Burnham reefer.zip | 2026-12-06, about 00:25 (New York) | State before Burnham was cleared and Reefer 20 became a Burnham car (Freight cars chat) |")
s="\n".join(L).rstrip("\n")+"\n| 2026-12-06 | Car Prototypes (Reefer 20 row, display names), Decision Log (+ reversed), Pending log, Start Here; new Scripts/burnham_reefer_patch.py | Burnham cleared; Reefer 20 = 1908 Burnham 20-ton Reefer, series corrected to Nos. 32–81. Snapshot: 2026-12-06 0025 before Burnham reefer.zip |\n"
wr(p,s)
print("ok")
