# 2026-12-05: caboose trucks 3 ft 7 in (model-maker sources; NPS nomination for No. 0577 gives 37 in, later ACF-style trucks);
# truck centres kept, totals recomputed; Caboose S wheelbase 9 ft (NPS nomination: earlier cars' 9-foot "Bobber" wheelbase).
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
p = '03-Content/Car Prototypes.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
L = s.split('\n')
def fix(prefix, old, new, note_old=None, note_new=None):
    k = [n for n, l in enumerate(L) if l.startswith(prefix)]; assert len(k) == 1, prefix
    l = L[k[0]]; assert l.count(old) == 1, (prefix, old); l = l.replace(old, new)
    if note_old: assert l.count(note_old) == 1, note_old; l = l.replace(note_old, note_new)
    L[k[0]] = l
fix('| Caboose S | 6 |', '| 8\' 0" | 8\' 0" |', '| 9\' 0" | 9\' 0" |', 'weight not published |', 'weight not published; wheelbase 9 ft from the National Register nomination for No. 0577 (the earlier cabooses\' 9-foot "Bobber" wheelbase; was 8 ft, 2026-12-05) |')
fix('| Caboose M | 8 |', '| 11\' 6" | 4\' 4" |', '| 10\' 9½" | 3\' 7" |', 'Year corrected 2026-12-05 (was 1900) |', 'Year corrected 2026-12-05 (was 1900). Caboose trucks 3\' 7" (2026-12-05; model-maker sources, the NPS nomination for No. 0577 gives 37 in on later ACF-style trucks); truck centres kept, total wheelbase was 11\' 6" on 4\' 4" trucks |')
fix('| Caboose L | 15 |', '| 19\' 6" | 4\' 8" |', '| 18\' 4½" | 3\' 7" |', 'weight estimated from body length |', 'weight estimated from body length; caboose trucks 3\' 7" (2026-12-05, as Caboose M; was 19\' 6" on 4\' 8" trucks) |')
fix('| Caboose L (rebuilt) | 26 |', '| 19\' 0" (est., over sills − 6 ft) | 4\' 8" (est., as Caboose L) |', '| 17\' 11" (est.: truck centres from over sills − 6 ft, on caboose trucks) | 3\' 7" (est., caboose trucks as Caboose L) |')
s = '\n'.join(L)
rep('| Caboose S | 8 ft | 38 ft | 30 ft |', '| Caboose S | 9 ft | 43 ft | 34 ft |')
L = s.split('\n')
for pre, name in (('| 4 ft 4 in | 21 ft | 16 ft |', 'Caboose M'), ('| 4 ft 8 in | 22 ft | 18 ft |', 'Caboose L (rebuilt)'), ('| 4 ft 8 in | 22 ft | 18 ft |', 'Caboose L')):
    k = [n for n, l in enumerate(L) if l.startswith(pre)][0]
    parts = L[k].rstrip(' |').split('| ', 4)
    cars = [c.strip() for c in L[k].split('|')[4].split(';')]
    assert name in cars, (pre, name); cars.remove(name)
    cols = L[k].split('|'); cols[4] = ' ' + '; '.join(cars) + ' '; L[k] = '|'.join(cols)
k = [n for n, l in enumerate(L) if l.startswith('| Truck wheelbase | Advised | Practicable | Cars |')][0]
L.insert(k + 2, '| 3 ft 7 in | 17 ft | 14 ft | Caboose M; Caboose L; Caboose L (rebuilt) (caboose trucks, 2026-12-05) |')
open(p, 'w', encoding='utf-8').write('\n'.join(L))
print('ok')
