"""Set the Status cell of findings in Audit.md and the Status cell of the AUTO / decision tables.
Usage: python3 audit_status.py <Audit.md> ID=Status [ID=Status ...]"""
import sys, re
p = sys.argv[1]; want = dict(a.split('=', 1) for a in sys.argv[2:])
L = open(p, encoding='utf-8').read().split('\n'); hit = set()
for i, l in enumerate(L):
    m = re.match(r'^\| ([A-Z]-\d+b?|H-01 to H-07|V-03 \(leftovers\)) \|', l)
    if not m: continue
    k = m.group(1)
    if k in want:
        cells = l.split(' | ')
        cells[-1] = want[k] + ' |'
        L[i] = ' | '.join(cells); hit.add(k)
missing = set(want) - hit
if missing: sys.exit(f'STOP: not found {missing}')
open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L)); print('set', sorted(hit))
