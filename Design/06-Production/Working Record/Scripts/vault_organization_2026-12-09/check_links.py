"""List wikilinks that do not resolve. Checks the note path and, where given, the heading.
Covers every .md outside the root Sources folder, .obsidian, .copilot, copilot and .claude.
Usage: python3 check_links.py <vault root> [--templates]"""
import os, re, sys
root = sys.argv[1]
SKIP_TOP = {'Sources', '.obsidian', '.copilot', 'copilot', '.claude', '.git'}
notes = {}
for dp, dns, fns in os.walk(root):
    rel = os.path.relpath(dp, root).replace(os.sep, '/')
    if rel == '.': dns[:] = [d for d in dns if d not in SKIP_TOP]
    for f in fns:
        if f.endswith('.md'):
            r = (rel + '/' + f) if rel != '.' else f
            notes[r[:-3]] = os.path.join(dp, f)
base = {}
for k in notes: base.setdefault(k.split('/')[-1], []).append(k)
def headings(p):
    return {re.sub(r'\s+', ' ', m.group(1).strip()) for m in re.finditer(r'^#{1,6}\s+(.*)$', open(p, encoding='utf-8').read(), re.M)}
hc = {}
bad = 0; total = 0; short = 0
for k, p in sorted(notes.items()):
    s = open(p, encoding='utf-8').read()
    for m in re.finditer(r'!?\[\[([^\]\n]*?)\]\]', s):
        inner = m.group(1).replace('\\|', '|')
        target = inner.split('|')[0]
        note, _, head = target.partition('#')
        note = note.strip()
        total += 1
        if not note:
            tgt = k
        elif note in notes: tgt = note
        elif note.endswith('.md') and note[:-3] in notes: tgt = note[:-3]
        elif '/' not in note and note in base and len(base[note]) == 1:
            tgt = base[note][0]; short += 1
            if '--short' in sys.argv: print('SHORT', k, '->', note)
        else:
            if k.startswith('Templates/') and '{{' in note: continue
            print('UNRESOLVED', k, '->', target); bad += 1; continue
        if head:
            if tgt not in hc: hc[tgt] = headings(notes[tgt])
            if re.sub(r'\s+', ' ', head.strip()) not in hc[tgt]:
                print('NO HEADING', k, '->', target); bad += 1
print(f'{len(notes)} notes, {total} links, {short} by short name, {bad} unresolved')
