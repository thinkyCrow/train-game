"""Compare a snapshot zip with the vault as it is now: list every line of every note in the snapshot that is no longer
anywhere in the vault (in any note). Those are the lines that were edited or removed, to be read one by one.
Usage: python3 check_nothing_lost.py <vault root> "<snapshot zip name>" [--full]"""
import os, sys, zipfile, re
root, snap = sys.argv[1], sys.argv[2]; full = '--full' in sys.argv
now = set()
for dp, dns, fns in os.walk(root):
    rel = os.path.relpath(dp, root).replace(os.sep, '/')
    if rel == '.': dns[:] = [d for d in dns if d not in ('Sources', '.obsidian', '.copilot', 'copilot', '.claude')]
    for f in fns:
        if f.endswith('.md'):
            for ln in open(os.path.join(dp, f), encoding='utf-8').read().split('\n'): now.add(ln.strip())
z = zipfile.ZipFile(os.path.join(root, '06-Production/Version History', snap))
skip = ('06-Production/Working Record/Audit.md', '06-Production/Version History/Version History.md')
n = files = 0
for name in sorted(z.namelist()):
    if not name.endswith('.md') or name.startswith(('.obsidian', 'copilot/')) or name in skip: continue
    miss = []
    for ln in z.read(name).decode('utf-8').split('\n'):
        s = ln.strip()
        if not s or s in now: continue
        if s.startswith('### ') and s[1:] in now: continue          # a Mechanics heading, now one level up in a system note
        miss.append(s)
    if miss:
        files += 1; print(f'\n== {name}: {len(miss)} line(s) changed or gone')
        for s in miss: n += 1; print('   ' + (s if full else s[:230] + (' …' if len(s) > 230 else '')))
print(f'\n{n} lines in {files} notes')
