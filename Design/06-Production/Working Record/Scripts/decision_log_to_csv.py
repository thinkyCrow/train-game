"""Audit decision 7 (2026-12-09): move the Decision Log's two tables into CSV files (UTF-8 with BOM, opens in Excel).
Markdown links and formatting are flattened to plain text. Usage: python3 decision_log_to_csv.py <vault root> [--write]"""
import csv, re, sys, os
root = sys.argv[1]; write = '--write' in sys.argv
src = os.path.join(root, '06-Production/Decision Log.md')
L = open(src, encoding='utf-8').read().split('\n')
def cells(line):
    parts = re.split(r'(?<!\\)\|', line.strip())[1:-1]
    return [flat(p.strip()) for p in parts]
def flat(t):
    t = t.replace('\\|', '|')
    t = re.sub(r'!?\[\[([^\]|]+)\|([^\]]+)\]\]', r'\2', t)
    t = re.sub(r'!?\[\[([^\]]+)\]\]', lambda m: m.group(1).split('/')[-1].split('#')[-1], t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'\1 (\2)', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'\1', t)
    t = t.replace('`', '').replace('<br>', '; ')
    return t
def table(start_hdr, end_marker):
    i = L.index(start_hdr); hdr = cells(L[i]); rows = []
    j = L.index(end_marker, i) if end_marker else len(L)
    for k in range(i + 1, j):
        l = L[k]
        if not l.startswith('|') or re.match(r'^\|[-\s|:]+\|$', l) or l == start_hdr: continue
        r = cells(l)
        if len(r) != len(hdr): sys.exit(f'STOP: line {k+1} has {len(r)} cells, expected {len(hdr)}')
        rows.append(r)
    return hdr, rows, i, j
h1, r1, a1, b1 = table('| Date | Your idea | Decision | Alternatives considered | Reason | Revisit when |', '## Reversed decisions')
h2, r2, a2, b2 = table('| Date | Original | What changed | New decision |', None)
other = [l for k, l in enumerate(L) if l.startswith('|') and not (a1 <= k < b1 or a2 <= k < b2)]
print('main', len(r1), 'reversed', len(r2), 'table lines outside the two tables:', len(other))
print('dates', min(r[0] for r in r1), max(r[0] for r in r1), 'ticks', sum(1 for r in r1 if r[1].startswith('✓')))
if write:
    for name, h, r in (('Decision Log.csv', h1, r1), ('Decision Log - Reversed.csv', h2, r2)):
        p = os.path.join(root, '06-Production', name)
        assert not os.path.exists(p)
        with open(p, 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f); w.writerow(h); w.writerows(r)
    print('written')
