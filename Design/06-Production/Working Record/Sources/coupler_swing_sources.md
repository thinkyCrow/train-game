---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record]
created: 2026-12-05
---

# Coupler swing between cars: sources (2026-12-05, Operation and physics)

For the possible second curve check (Mechanics D1): whether two coupled cars can get round a curve without their couplers binding. Nothing decided.

## Found

| Figure | Value | Source |
|---|---|---|
| Coupler length, back of butt to inside face of knuckle | 30¼ in (1909); 30 in standard, 28 in allowed only for cars in service (1889) | Car Builders' Dictionary 1913 (MCB), "Automatic Car Coupler", miscellaneous MCB standards (archive.org cu31924032183208; OCR garbled in places) |
| Shank | 5 × 7 in back of the head (1901) | same |
| Side clearance of the shank (play at the carrier iron) | 1889: carrier opening 5 5/16 in high (width unreadable in the OCR); 1899: not less than ¼ in each side (OCR "14"); 1905: total 2½ in; 1907: total not less than 2½ in (OCR "2>4"); 1909: total 1⅞ in? (OCR "lyi") | same; **check the scans** before using |
| Horn to buffer beam spacing | 1¼ in spring gear, 2¼ in friction gear (1905 recommended practice, OCR) | same |
| Angling between two coupled heads | about 11¼° toward the knuckle side, 12° toward the guard arm (standard 10A contour, 1918 onward; later than our period) | US patent 3,856,156 (Google Patents) |
| Passenger and interurban cars | "radial" couplers mounted to swing on centres well inside the car body; wide lateral movement for severe curves | US patent 915,341 (1909); Street Railway Journal item on the Chicago, Lake Shore & South Bend (1909) |
| Not found | swing in degrees for period freight couplers; ¾-size narrow-gauge coupler dimensions; any rule on coupling long cars to short | Car-Builder's Dictionary 1879/1888 (describes the carry-iron only); web searches |

## First-pass geometry (estimates; Scripts/coupler_swing_first_pass.py)

Full-size MCB coupler (30¼ in), 1¼ in clearance each side at a carrier about 15 in ahead of the butt (position estimated) = about ±4.8° shank swing; 11¼° angling between the heads. Tightest curve two coupled cars can pass:

| Pair | Tightest |
|---|---|
| Box 5 + Box 5 | 49 ft |
| Flat 5 + Flat 5 | 55 ft |
| Box 8 + Box 8 | 73 ft |
| Box 20 + Box 20 | 91 ft |
| Pullman coach + Pullman coach | 138 ft |
| Box 20 + Flat 5 | 129 ft |
| Pullman coach + Box 20 | 311 ft |
| Pullman coach + Flat 5 | 427 ft |

Freight pairs look plausible. Coach pairings are too strict: mixed trains with coaches ran the Silverton branch's 191 ft curves, so passenger cars must have had more swing (radial or long-shank couplers). Link-and-pin is not needed: every car and engine uses knuckle couplers in the game (decided 2026-11-28, Mechanics), so the MCB figures apply to all years.

## Added later on 2026-12-05

| Figure | Value | Source |
|---|---|---|
| Radial draw gear | "Center Draft Drawbar": specially designed for the very sharp curves (90 and 100 ft radius) of elevated railroads and subways; also termed radial draw gear | Car Builders' Dictionary 1913, entries B–D |
| Drawbar centering device | keeps the drawbar on the centre line of draft but lets it move to either side on curves (no figures) | same |
| ¾-size couplers | about ¾ the size of a full coupler, used by many narrow-gauge lines; the D&RG used larger ones (modellers' forum measurements; weak) | mylargescale.com threads |

**Passenger cars with radial draw gear** (coupler pivoting at the body bolster; Scripts/coupler_swing_passenger.py; freight couplers as above): about **±10° swing** lets two Pullman-length coaches (49½ ft over couplers) pass **91 ft**, matching the elevated-railway figure of 90–100 ft. With that, Pullman + Box 20 passes 100 ft and Pullman + Flat 5 93 ft (the freight car's coupler limits), so mixed trains clear Silverton's 191 ft easily. Whether our period's narrow-gauge coaches had radial gear is not sourced.

**Side-clearance check (2026-12-05, later):** the 1906 Car Builders' Dictionary (MCB recommended practice, archive.org carbuildersdict00mast) reads "the total side clearance of the coupler be 2}4 inches" (OCR: 2¼ or 2½); the 1913 edition's history gives 1905 cleanly as "21/2 inches". So 2¼–2½ in total (1⅛–1¼ in each side) for 1905–1907; the 1909 figure is still unreadable. At 1⅛ in each side the freight swing is about ±4.3° instead of ±4.8°, which moves the 2.8 factor to about 3.0; within the slider. Page images not yet checked.

## Scan check (2026-12-06): figures confirmed from the page images

The user added both books to the vault's root Sources folder (cu31924032183208.pdf, 1913; carbuildersdict00mast.pdf, 1906; the 1906 scan earlier taken for this one was a different item). Crops saved beside this note.

| Figure | Confirmed value | Where |
|---|---|---|
| Carrier-iron opening where the coupler enters (1889) | **5¾ in vertically, 5½ in horizontally** | 1913, "Automatic Car Coupler (Miscellaneous M. C. B. Standards)", Side Clearance; PDF page 22 (cbd_1913_p22_coupler_side_clearance.png) |
| Shank play in the carry iron (1899) | **not less than ½ in each side** | same |
| Total coupler side clearance | **2½ in** in 1905 (increased to), 1907 ("not less than 2½ in", made standard) and 1909 ("to be 2½ in") | same; also 1906, "Attachment of Couplers to Cars (M. C. B. Recommended Practice)", item 6, PDF page 16 (cbd_1906_p16_coupler_side_clearance.png), and "Draw-timber Guards", PDF page 65 (cbd_1906_p65_coupler_side_clearance.png) |
| Coupler horn to buffer beam (1905 recommended practice) | **1¾ in spring gear, 2¾ in friction gear** | 1906, same entry, item 3 |
| Followers | 1⅝ in thick (tandem spring gear), 2¼ in (twin spring and friction gear) | 1906, same entry, item 5 |

**Result:** 2½ in total = **1¼ in each side**, exactly the figure the first-pass geometry used, so the **2.8 freight factor stands** (the carrier's position behind it is still an estimate). The earlier OCR readings (2¼ in, 1⅞ in for 1909, ¼ in for 1899) were garbles. The 1889 horizontal opening of 5½ in matches a shank about 5 in wide with ¼ in each side, before the 1899 and 1905 increases.
