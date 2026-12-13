"""Helpers for the Vault organization edit scripts: exact, counted replacements so nothing changes by accident."""
import os, sys
ROOT = os.environ.get('VAULT', '.')
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8', newline='').write(s)
def sub(p, old, new, count=1):
    s = rd(p); n = s.count(old)
    if n != count: sys.exit(f'{p}: expected {count} of {old[:70]!r}, found {n}')
    wr(p, s.replace(old, new)); print('ok', p, '|', old[:50].replace('\n', ' '))
def append(p, text):
    s = rd(p)
    wr(p, s.rstrip('\n') + '\n' + text.rstrip('\n') + '\n')

UNSORTED = '06-Production/Working Record/Unsorted.md'
UNSORTED_HEAD = '''---
type: working-record
status: active
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record]
created: 2026-12-09
---

# Unsorted

Text taken out of a note during the Vault organization pass (2026-12-09) that has no clear home. Nothing is deleted from the vault in that pass: what a step of the move plan or the STRUCTURE list in [[06-Production/Working Record/Audit|Audit]] removes from a note is kept here, word for word, under the note and heading it came from and the step that moved it. Nothing here is current design text. The user decides what to keep, re-home or delete.
'''
def unsorted(source, step, text):
    """Keep removed text, word for word, under where it came from."""
    full = os.path.join(ROOT, UNSORTED)
    s = rd(UNSORTED) if os.path.exists(full) else UNSORTED_HEAD
    s = s.rstrip('\n') + f'\n\n## From {source} ({step})\n\n' + text.strip('\n') + '\n'
    wr(UNSORTED, s); print('unsorted <-', source, step)

AUDIT = '06-Production/Working Record/Audit.md'
FOUND_HEAD = '''
## Found while carrying out the plan (Vault organization chat, 2026-12-09)

New conflicts and problems met while moving text. None was resolved: each is **Status: Open** for the user or the owning topic (Conventions, rules 2 and 7). IDs continue the audit's letters (C = contradiction, D = duplicate, L = link, S = misplaced or off-structure, W = Working Record contents).

| ID | Files and headings | Finding | Status |
|---|---|---|---|
'''
def found(i_d, where, finding):
    s = rd(AUDIT)
    if '## Found while carrying out the plan' not in s: s = s.rstrip('\n') + '\n' + FOUND_HEAD
    assert f'| {i_d} |' not in s.split('## Found while carrying out the plan')[1], i_d
    s = s.rstrip('\n') + f'\n| {i_d} | {where} | {finding} | Open |\n'
    wr(AUDIT, s); print('audit finding', i_d)
