"""Add the `stage` and `solo-essential` frontmatter fields to every note that lacks them
(Conventions, rule 4; Audit move plan M-20, 2026-12-09). Frontmatter only: no note text changes.
Notes with frontmatter get the two lines after `status:`. Notes with none get a full block.
Start Here is skipped (Conventions, rule 10). Templates are skipped. Safe to run twice.
Usage: python3 frontmatter_stage_patch.py <vault root> [--write]"""
import os, re, sys

root = sys.argv[1]
write = '--write' in sys.argv
WR = '06-Production/Working Record'
ESSENTIAL_WR = {'Working Rules.md', 'Folder Guide.md', 'Pending Decisions Log.md'}
ARCHIVE_DATES = {
    'Cars by ton class - section as written 2026-12-03.md': '2026-12-03',
    'Pending Decisions Log - written 2026-12-03.md': '2026-12-03',
    'Start Here - written 2026-12-09.md': '2026-12-09',
    'pending_decisions_written_2026-12-01.md': '2026-12-01',
    'pending_decisions_written_2026-12-01b.md': '2026-12-01',
}

def values(rel):
    """Return (stage, solo_essential, block) for a note; block is the full frontmatter for notes with none."""
    d, f = os.path.split(rel)
    if rel == '00-Index/00 Home.md': return 'concept', 'true', None
    if rel == '00-Index/Examples and References.md': return 'concept', 'false', None
    if rel == '06-Production/Version History/Version History.md': return 'pre-production', 'true', None
    if d in (WR + '/Topics', WR + '/Open Items', WR + '/Handoffs'): return 'pre-production', 'true', None
    if d == WR + '/Sources':
        return 'pre-production', 'false', ('working-record', 'active', '[gdd/production, gdd/working-record]', '')
    if d == WR + '/Archive':
        return 'pre-production', 'false', ('archive', 'superseded', '[gdd/production, gdd/working-record, gdd/archive]', ARCHIVE_DATES.get(f, ''))
    if rel == WR + '/User Ideas.md':
        return 'pre-production', 'true', ('working-record', 'active', '[gdd/production, gdd/working-record, gdd/design]', '')
    if d == WR: return 'pre-production', 'true' if f in ESSENTIAL_WR else 'false', None
    if d == 'Archive': return 'production', 'false', None
    return None

def targets():
    for top in sorted(os.listdir(root)):
        if not (re.match(r'0\d-', top) or top == 'Archive'): continue
        for d, _, files in os.walk(os.path.join(root, top)):
            for f in sorted(files):
                rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
                if not f.endswith('.md') or rel.startswith('Archive/Templates/'): continue
                if rel == WR + '/Start Here.md': continue
                yield rel

done = skipped = 0
for rel in targets():
    p = os.path.join(root, rel)
    s = open(p, encoding='utf-8', newline='').read()
    has_fm = s.startswith('---\n')
    fm_end = s.find('\n---\n', 4) if has_fm else -1
    if has_fm and re.search(r'^stage:', s[:fm_end], re.M) and re.search(r'^solo-essential:', s[:fm_end], re.M):
        skipped += 1; continue
    v = values(rel)
    if v is None: print('NO RULE', rel); continue
    stage, solo, block = v
    if has_fm:
        head = s[:fm_end]
        new_head, n = re.subn(r'^(status:.*)$', lambda m: f'{m.group(1)}\nstage: {stage}\nsolo-essential: {solo}', head, count=1, flags=re.M)
        if n != 1: print('NO STATUS LINE', rel); continue
        new = new_head + s[fm_end:]
    else:
        typ, status, tags, created = block
        new = (f'---\ntype: {typ}\nstatus: {status}\nstage: {stage}\nsolo-essential: {solo}\n'
               f'tags: {tags}\ncreated: {created}'.rstrip() + '\n---\n\n' + s)
    done += 1
    print(('WROTE ' if write else 'WOULD ') + rel)
    if write: open(p, 'w', encoding='utf-8', newline='').write(new)
print(done, 'changed;', skipped, 'already had both fields')
