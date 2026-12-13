"""Append a row to Version History's "Notes changed since the latest snapshot" table (the file's last table).
Usage: python3 vh_row.py <vault root> <notes> <what changed>"""
import sys, os
p = os.path.join(sys.argv[1], '06-Production/Version History/Version History.md')
s = open(p, encoding='utf-8').read().rstrip('\n')
s += f'\n| 2026-12-09 | {sys.argv[2]} | {sys.argv[3]} |\n'
open(p, 'w', encoding='utf-8', newline='').write(s)
