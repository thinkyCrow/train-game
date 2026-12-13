"""Append a row to 06-Production/Decision Log.csv. Usage: python3 decision_log_row.py <vault root> <date> <your idea> <decision> <alternatives> <reason> <revisit>"""
import csv, sys, os
p = os.path.join(sys.argv[1], '06-Production/Decision Log.csv')
s = open(p, encoding='utf-8-sig').read()
with open(p, 'a', encoding='utf-8', newline='') as f:
    if not s.endswith('\n'): f.write('\r\n')
    csv.writer(f).writerow(sys.argv[2:8])
r = list(csv.reader(open(p, encoding='utf-8-sig'))); assert all(len(x) == 6 for x in r); print(len(r) - 1, 'rows')
