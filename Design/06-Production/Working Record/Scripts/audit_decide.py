"""Record an audit decision: a row in Decisions.md and a Done line under the decision's heading in Audit.md.
Usage: python3 audit_decide.py <Working Record dir> <number> <chosen> <what was changed>"""
import sys, os, re
d, num, chosen, changed = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
a = os.path.join(d, 'Audit.md'); s = open(a, encoding='utf-8').read()
m = re.search(r'^#### ' + re.escape(num) + r'\. (.+)$', s, re.M)
if not m: sys.exit('STOP: heading not found')
title = m.group(1)
line = f'\n**Status: Done 2026-12-09.** Chosen: {chosen}. Recorded in [[06-Production/Working Record/Decisions|Decisions]].\n'
if '**Status: Done' in s[m.end():m.end()+200]: sys.exit('STOP: already marked')
s = s[:m.end()] + '\n' + line + s[m.end():]
open(a, 'w', encoding='utf-8', newline='').write(s)
p = os.path.join(d, 'Decisions.md'); t = open(p, encoding='utf-8').read().rstrip('\n')
t += f'\n| {num} | 2026-12-09 | {title} | {chosen} | {changed} |\n'
open(p, 'w', encoding='utf-8', newline='').write(t); print('recorded', num, title)
