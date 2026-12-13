"""Mark steps and findings in Audit.md. A row is found by its first cell; its last cell is the Status.
Usage: VAULT=<vault root> python3 audit_mark.py add-columns     (once: gives the move plan and STRUCTURE tables a Status column)
       VAULT=<vault root> python3 audit_mark.py <ID> "<status>" [<ID> "<status>" ...]"""
import sys, re
from vo import *
A = '06-Production/Working Record/Audit.md'
def add_columns():
    L = rd(A).split('\n'); out = []; region = None; in_table = False; done_first = set()
    heads = {'### STRUCTURE work, in order': 'S', '## 1. Pointers to Conventions and the new templates': '1', '## 2. Moves and renames': '2', '## 3. Frontmatter': '3'}
    for ln in L:
        if ln.startswith('#'):
            region = heads.get(ln.strip()); in_table = False
        if region and region not in done_first:
            if ln.startswith('|'):
                if not in_table:
                    in_table = True; assert 'Status' not in ln, ln; ln += ' Status |'
                elif re.match(r'^\|[-| ]+\|$', ln): ln += '---|'
                else:
                    first = ln.split('|')[1].strip()
                    ln += ' ' + ('Dropped' if first in ('M-13', 'M-14') else 'Done' if first in ('M-20', 'M-21') else 'Open') + ' |'
            elif in_table: done_first.add(region); in_table = False
        out.append(ln)
    assert done_first == set('S123'), done_first
    wr(A, '\n'.join(out))
def mark(pairs):
    L = rd(A).split('\n')
    for i_d, status in pairs:
        n = 0
        for i, ln in enumerate(L):
            if ln.startswith('|') and ln.split('|')[1].strip() == i_d:
                cells = ln.rstrip().rstrip('|').split('|')
                cells[-1] = ' ' + status + ' '
                L[i] = '|'.join(cells) + '|'; n += 1
        print(i_d, '->', status[:60], f'({n} rows)')
        assert n, i_d
    wr(A, '\n'.join(L))
if __name__ == '__main__':
    if sys.argv[1] == 'add-columns': add_columns()
    else: mark(list(zip(sys.argv[1::2], sys.argv[2::2])))
