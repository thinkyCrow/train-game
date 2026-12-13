"""Audit W-01: move the rows of the Pending Decisions Log that are marked decided, settled, closed, fixed or superseded,
and have nothing left open in them, to Working Record/Archive, word for word. Each was first checked against the design
notes and the Decision Log CSVs (key terms and figures found there). Rows that still hold an open, revisit, tune,
waiting or routing note stay where they are.
Usage: VAULT=<vault root> python3 w01_pending_rows_patch.py"""
import re
from vo import *
P = '06-Production/Working Record/Pending Decisions Log.md'
OUT = '06-Production/Working Record/Archive/Pending Decisions Log - decided rows superseded 2026-12-09.md'
rows = {29:'Level-track speeds',35:'Geared drivetrain efficiency',40:'Coupler sideways play',44:'Tank lineup and names',53:'Mixed car display',58:'Cranes under the new capacity rules',59:'Copper Sheets recipe',71:'Curve data for Operation and physics',
 90:'**Production and prices**',91:'**Production and prices**',92:'**Production and prices**',93:'**Economy model**',94:'**Economy model**',96:'**Production and prices**',97:'**Production and prices / Passengers and mail**',98:'**Production and prices**',99:'**Economy model**',101:'**Wear and damage**',105:'**Multiplayer**',109:'**Production and prices**',
 125:'Industry points and player count',128:'Road to Playtest listen server',135:'Wear basis per part',136:'Life multipliers per part',137:'Work-based wear',140:'Worn couplers',141:'Hot box trigger and default',145:'Water inside each boiler',146:'"Wrecked past repair" threshold',148:'Brake shoe renewal',149:'Worn brake shoes: force fade',150:'Firebox material by era',
 206:'Observation fare steps',207:'Off-map supply',210:'**Production and prices**',211:'Running size by supplies',212:'Growth receiving points',213:'Industry growth',214:'Settlement growth',266:'Crane reach along the track'}
L = rd(P).split('\n')
keep = []; moved = {}; sec = None; hdr = None
for i, ln in enumerate(L, 1):
    if ln.startswith('## '): sec = ln; hdr = None
    if ln.startswith('|') and hdr is None: hdr = [ln, L[i]]          # table header and its separator
    if i in rows:
        assert ln.split('|')[1].strip().startswith(rows[i]), (i, ln[:60])
        moved.setdefault(sec, {'hdr': hdr, 'rows': []})['rows'].append(ln)
    else: keep.append(ln)
    if not ln.startswith('|'): hdr = None
note = ("\n**Moved out 2026-12-09 (Audit, W-01):** the rows marked decided, settled, closed, fixed or superseded that had nothing left open "
        "are now in `Archive/Pending Decisions Log - decided rows superseded 2026-12-09.md`, word for word. Each was checked against the design notes and the Decision Log first.\n")
s = '\n'.join(keep)
anchor = "then remove it here.\n"
assert s.count(anchor) == 1
wr(P, s.replace(anchor, anchor + note))
out = '''---
type: archive
status: superseded
stage: pre-production
solo-essential: false
tags: [gdd/production, gdd/working-record, gdd/archive]
created: 2026-12-09
---

# Pending Decisions Log – decided rows (moved out 2026-12-09)

**Not current.** These rows were moved here from `06-Production/Working Record/Pending Decisions Log.md` on 2026-12-09 (Audit, W-01), because that log holds open and undecided items only. Each row was marked decided, settled, closed, fixed or superseded and had nothing left open in it. Before the move, each row's key terms and figures were found in the design notes or the Decision Log CSV files, which are the authority. The text of every row is unchanged, under the heading and table header it had in the log.

Some rows also hold research leads or period evidence that is recorded nowhere else: "Coupler sideways play" (the drawgear and mine-car coupler studies), "Tank lineup and names" (builders found and not found) and "Hogs price and Hog Farm band" (period livestock prices).
'''
n = 0
for sec, d in moved.items():
    out += '\n' + sec + '\n\n' + d['hdr'][0] + '\n' + d['hdr'][1] + '\n' + '\n'.join(d['rows']) + '\n'; n += len(d['rows'])
wr(OUT, out); print('moved', n, 'rows from', len(moved), 'sections;', len(L), '->', len(keep), 'lines')
