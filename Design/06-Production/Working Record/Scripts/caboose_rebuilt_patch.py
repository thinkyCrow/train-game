# 2026-12-05: adds the 1912-23 rebuilt long caboose (Sloan's Class 5) as a second long caboose at level 26.
import os
os.chdir(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)

cp = '03-Content/Car Prototypes.md'
L = open(cp, encoding='utf-8').read().split('\n')
i = [n for n, l in enumerate(L) if l.startswith('| Gondola high 32 ⚠ | 26 |')][0]
L.insert(i + 1, "| Caboose L (rebuilt) | 26 | D&RG long caboose rebuilt from old short cabooses' parts (Sloan's Class 5): 0503 (1912), 0517 (1920), 0505, 0540, 0574 (1923); dated 1923 as rebuilt cars are dated by the year they became that car; $2,100 each | 25' 0\" body, 2' end platforms (~29' 0\" overall) | 8' 0\" (est., as Caboose L) | ~12' 2\" to cupola (est., as Caboose L); round roof | ~15,400 lb (derived: the Caboose L body-length split, no record of its own) | – | 19' 0\" (est., over sills − 6 ft) | 4' 8\" (est., as Caboose L) | automatic air + hand | variant of Caboose L, kept for variety (2026-12-05); all five survive |")
s = '\n'.join(L)
a = '| Caboose L | ~31\' 6" |'
assert s.count(a) == 1
s = s.replace(a, a + '\n| Caboose L (rebuilt) | ~29\' 0" (over the platforms) |')
a = '| Caboose L | 4 | 14.8 ft | 1.8 t | – | 15.8 lb/ton (126 lb) | – | ~3.9 ft |'
assert s.count(a) == 1
s = s.replace(a, a + '\n| Caboose L (rebuilt) | 4 | 14.3 ft | 1.75 t | – | 16.4 lb/ton (126 lb) | – | ~3.9 ft (as Caboose L) |')
open(cp, 'w', encoding='utf-8').write(s)
# curve-limit truck table: add to the 4 ft 8 in row after Caboose L
s = open(cp, encoding='utf-8').read()
L = s.split('\n')
k = [n for n, l in enumerate(L) if l.startswith('| 4 ft 8 in | 22 ft | 18 ft |')]
assert len(k) == 1 and 'Caboose L' in L[k[0]]
L[k[0]] = L[k[0]].replace('Caboose L', 'Caboose L; Caboose L (rebuilt)', 1)
open(cp, 'w', encoding='utf-8').write('\n'.join(L))

patch('03-Content/Rolling Stock.md', [(
    '| Caboose M (short 8-wheel) / Caboose L (long) | 8 / 15 | 1886 / 1900 | ~10,500 / ~16,000 | derived from the 1923 roster average of 11,800 lb for 26 cabooses, split by body length |',
    '| Caboose M (short 8-wheel) / Caboose L (long) | 8 / 15 | 1886 / 1900 | ~10,500 / ~16,000 | derived from the 1923 roster average of 11,800 lb for 26 cabooses, split by body length |\n| Caboose L (rebuilt; round roof, 25 ft body) | 26 | 1923 (rebuilt 1912–23) | ~15,400 | same body-length split; variant kept for variety (2026-12-05) |')])
patch('03-Content/Unlocks by Level.md', [('| 26 | 1923 | K-28 | Gondola high 32 ⚠ |', '| 26 | 1923 | K-28 | Gondola high 32 ⚠, Caboose L (rebuilt) |')])
patch('03-Content/Purchase Prices.md', [('| Caboose, 4-wheel / short / long | $500 / $750 / $1,250 | |', '| Caboose, 4-wheel / short / long | $500 / $750 / $1,250 | both long cabooses (1900 and the 1923 rebuilt car) at $1,250 (2026-12-05) |')])
print('ok')
