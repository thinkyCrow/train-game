"""Audit W-01, second part (2026-12-09, on the user's word): the 19 Pending Decisions Log rows that say decided but still hold
an open, revisit or routing note are handed to the chats that own them. One dated line each under "Found by other chats"
in the topic's Open Items file (Conventions, rule 2). The Pending log itself is not changed.
Usage: VAULT=<vault root> python3 w01_route_leftovers_patch.py"""
from vo import *
P = 'Pending Decisions Log'
END = ' Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.'
def row(sec, name, state, left, tail=END): return f'- 2026-12-09: {P}, "{sec}", row "{name}": {state}, but it still holds {left}.{tail}'
OP, LE, FC, WD, EG = 'Operation and physics (opened 2026-12-03)', 'Loading and capacities (Loading equipment chat, 2026-12-05)', 'Handed on by the Freight cars chat (2026-12-06)', 'Wear and damage (Wear and damage chat, opened 2026-12-06)', 'Economy and growth (Economy and growth chat, opened 2026-12-06)'
CLOSE = ' That note is already on the receiving topic\'s list, so the row can close once you confirm (Audit, W-01). Found by Vault organization.'
lines = {
 'Operation and physics': [
  row(OP, 'Turntables: open details', 'marked SETTLED', 'the turn speed and snap to tune in playtesting, and a recheck of the fit if real engine-and-tender wheelbases are found'),
  row(OP, 'Geared engine speed limits', 'marked SETTLED', 'a "Still open" list: the integrity × 1.45 placeholder, Climax A\'s 6 mph resting on a weaker source, and the Shay A 10 and 18-ton on Lima\'s 1921 class figures'),
  row(OP, 'Power at speed (flat-track runaways)', 'marked SETTLED', 'a "Still open" list: the zero point as a judgment, light rod engines passing integrity by up to 6%, and checks not rerun with geared engines at 75%'),
  row(OP, 'Sanding: open details', 'marked decided except the revisit item', 'that item: drag on the cars from sanded rail, and sanding on dry rail to watch in playtests')],
 'Loading equipment': [
  row(LE, 'Unloading times', 'first pass accepted', 'open unloading times for each car type and the rolling offloads idea'),
  row(LE, 'Freight cars handoff (unloading cranes), 2026-12-06', 'marked DECIDED', 'two routed pieces: platform layout for Industries and Chickens unloading for Freight cars and loads', ' Both now have a line in those topics\' Open Items files, so the row can close once you confirm (Audit, W-01). Found by Vault organization.')],
 'Industries': [
  f'- 2026-12-09: {P}, "{LE}", row "Freight cars handoff (unloading cranes), 2026-12-06": it routes platform layout to this topic (cranes facing the train against facing the industry; room for both kinds of platform at one industry). Not yet on this list. Found by Vault organization (Audit, W-01).'],
 'Freight cars and loads': [
  f'- 2026-12-09: {P}, "{LE}", row "Freight cars handoff (unloading cranes), 2026-12-06": it routes Chickens unloading to this topic, with chicken loading. Mechanics E2 already has coop racks lifted out of stock cars by the receiving cranes (2026-12-06); confirm nothing is left. Found by Vault organization (Audit, W-01).'],
 'Map and world design': [
  row(FC, 'Scenic areas', 'at least three on every map is decided', 'how many beyond three, how big and where')],
 'Business and launch': [
  row(FC, 'Age rating and casualties', 'the presentation is decided', 'the rating to confirm with the IARC questionnaire')],
 'Accessibility, UI and controls': [
  row(FC, 'Memorial death tally (decided 2026-12-06)', 'marked decided', 'where the tally sits on the memorial screen and how it reads'),
  row(FC, 'Caboose desk, waybill and cupola screens (decided 2026-12-06, user\'s ideas)', 'marked decided', 'the layout, the inputs and how the highlights look')],
 'Wear and damage': [
  row(FC, 'Explosives car blast (decided 2026-12-07, user\'s idea; Rolling Stock, Mechanics E2)', 'marked decided', 'the tuning: what sets it off, how likely, and the blast\'s reach'),
  row(WD, 'Warning zone and failure curve', 'marked DECIDED', 'a note for Difficulty dial and settings to add the slider to the presets', CLOSE),
  row(WD, 'Fire side wear and the top-up rhythm', 'marked PARTLY DECIDED and "Row closed"', 'the suggestion to widen the firebox part to the whole fire side'),
  row(WD, 'Era scaling shape', 'marked DECIDED', 'a note for Accessibility, UI and controls about the early / middle / late label in the shop', CLOSE),
  row(WD, 'Impact thresholds: remaining details', 'marked DECIDED', 'a revisit if engine journal sizes or wheel figures are found'),
  row(WD, 'Landmark wrecks: remaining', 'marked DECIDED', 'two things listed as later: salvage for scrap, and a real crater with terrain deformation'),
  row(WD, 'Boiler data', 'marked PARTLY SETTLED', 'boiler diameters sourced for two engines only, and no plate thicknesses'),
  f'- 2026-12-09: {P}, "{WD}", row "Stuck safety valve as a boiler-explosion cause": marked DROPPED 2026-12-06, but Mechanics C1 (now `02-Design/Systems/Component maintenance.md`) still has one bullet calling it "suggested, not decided" and pointing at this row, beside another saying none in 1.0 (Audit, C-27). The row stays until that bullet is settled. Found by Vault organization.'],
 'Economy and growth': [
  row(EG, 'Growth step costs', 'the structure is decided', 'the machine count per slot, waiting on the Machine Shop recipe')],
}
INTRO = 'Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.'
n = 0
for topic, ls in lines.items():
    p = f'06-Production/Working Record/Open Items/{topic} - Open Items.md'
    s = rd(p)
    if '## Found by other chats' not in s:      # the files written before the template had the section: add it after "Open now"
        k = s.index('## Carried over from Start Here')
        s = s[:k] + '## Found by other chats\n\n' + INTRO + '\n\n- \n\n' + s[k:]
    i = s.index('## Found by other chats'); j = s.find('\n## ', i + 5); assert j > 0 or topic, topic
    j = len(s) if j < 0 else j
    sec = s[i:j].rstrip('\n').rstrip(' '); assert sec.endswith('\n-'), (topic, sec[-40:])
    sec = sec[:-2] + '\n' + '\n'.join(ls) + '\n'
    wr(p, s[:i] + sec + s[j:]); n += len(ls); print('ok', topic, len(ls))
print(n, 'lines in', len(lines), 'Open Items files')
