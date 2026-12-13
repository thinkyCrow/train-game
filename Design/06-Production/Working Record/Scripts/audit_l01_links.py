"""Audit L-01 (2026-12-09): strip the old `Game Projects/Railroad Game/` prefix from wikilinks,
then report link targets that do not resolve. Skips the root Sources folder, Archive/, .obsidian and Audit.md.
Usage: python3 audit_l01_links.py <vault root> [--check-only]"""
import os, re, sys
root = sys.argv[1]; check_only = '--check-only' in sys.argv
OLD = '[[Game Projects/Railroad Game/'
skip_dirs = {'.obsidian', '.copilot', '.git', 'Archive', 'copilot'}
files = []
for dp, dns, fns in os.walk(root):
    rel = os.path.relpath(dp, root)
    if rel == 'Sources' or rel.startswith('Sources' + os.sep):
        dns[:] = []; continue
    dns[:] = [d for d in dns if d not in skip_dirs]
    for f in fns:
        if f.endswith('.md') and not (f == 'Audit.md' and 'Working Record' in rel):
            files.append(os.path.join(dp, f))
changed = 0; nlinks = 0
if not check_only:
    for p in files:
        s = open(p, encoding='utf-8').read()
        n = s.count(OLD)
        if n:
            open(p, 'w', encoding='utf-8', newline='').write(s.replace(OLD, '[['))
            changed += 1; nlinks += n
    print(f'replaced {nlinks} links in {changed} notes')
# resolution check over every .md in the vault except the root Sources folder
allmd = set(); names = set()
for dp, dns, fns in os.walk(root):
    rel = os.path.relpath(dp, root)
    if rel == 'Sources' or rel.startswith('Sources' + os.sep): dns[:] = []; continue
    for f in fns:
        r = os.path.normpath(os.path.join(rel, f)).replace(os.sep, '/')
        allmd.add(r); names.add(f)
        if f.endswith('.md'): allmd.add(r[:-3]); names.add(f[:-3])
bad = {}
for p in files:
    s = open(p, encoding='utf-8').read()
    for m in re.finditer(r'!?\[\[([^\]|#\\]*)', s):
        t = m.group(1).strip()
        if not t: continue
        if t in allmd or t.lstrip('/') in allmd or os.path.basename(t) in names: continue
        bad.setdefault(os.path.relpath(p, root), []).append(t)
for k, v in bad.items(): print('UNRESOLVED', k, '->', sorted(set(v)))
print('unresolved notes:', len(bad))
