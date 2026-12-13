"""2026-12-09, on the user's word (Working Record/Decisions, row 38): fill "Depends on" and "Owner" in the Systems Index.
Depends on: the other systems each system note's own text refers to (by Mechanics section letter or by name).
Owner: the topic whose Scope line covers the system; "None yet" where no topic's Scope line covers it (Conventions, rule 2: the user decides).
The system notes themselves are not changed: their text stays under the Mechanics headings.
Usage: VAULT=<vault root> python3 systems_index_columns_patch.py"""
from vo import *
SI = '02-Design/Systems Index.md'
ROWS = {
 'Driving controls': ('Braking; Component maintenance', 'Operation and physics (control layouts: Accessibility, UI and controls)'),
 'Braking': ('Component maintenance', 'Operation and physics'),
 'Train simulation, wheel slip and sanding': ('Derailments and rerailing', 'Operation and physics'),
 'Derailments and rerailing': ('Driving controls; Firebox, steam and water; Component maintenance; Cargo damage and loss; Loading, unloading and payment', 'Operation and physics (damage amounts: Wear and damage)'),
 'Firebox, steam and water': ('Driving controls; Component maintenance; Loading, unloading and payment', 'Operation and physics'),
 'Fuel and water supply': ('–', 'Buildings (where they are generated: Map and world design)'),
 'On foot and god mode': ('–', 'None yet'),
 'Component maintenance': ('Driving controls; Train simulation, wheel slip and sanding; Derailments and rerailing', 'Wear and damage'),
 'Weather': ('Calendar; Loading, unloading and payment', 'Weather'),
 'Calendar': ('–', 'Calendar'),
 'Random events': ('–', 'Events'),
 'Track': ('Train simulation, wheel slip and sanding; Derailments and rerailing; Engine houses and buildings', 'Track building and terrain'),
 'Engine houses and buildings': ('–', 'Buildings'),
 'Buying engines and rolling stock': ('–', 'None yet'),
 'Industries': ('–', 'Production and prices (layouts: Industries)'),
 'Loading, unloading and payment': ('Fuel and water supply', 'Cargo Mini Game (E2, E2c); Loading equipment (E2b)'),
 'Cargo damage and loss': ('Derailments and rerailing', 'None yet'),
 'Passengers': ('Loading, unloading and payment', 'Passengers and mail'),
}
s = rd(SI)
for name, (dep, own) in ROWS.items():
    head = f'| {name} | [[02-Design/Systems/{name}\\|{name}]] |'
    i = s.index(head); j = s.index('\n', i)
    row = s[i:j]
    assert row.endswith('| draft | | |'), row
    s = s[:i] + row[:-len('| draft | | |')] + f'| draft | {dep} | {own} |' + s[j:]
old = '"Depends on" and "Owner" are for the owning topics to fill in.'
assert s.count(old) == 1
s = s.replace(old, '"Depends on" names the other systems each note\'s own text refers to; "Owner" is the topic whose Scope line covers the system, and "None yet" means no topic\'s Scope line does (both filled 2026-12-09, Working Record/Decisions, row 38).')
wr(SI, s); print('ok', SI)

WR = '06-Production/Working Record/'
append(WR + 'Decisions.md', '| 38 | 2026-12-09 | Filling in the system notes\' headings | The Systems Index columns only: "Depends on" and "Owner". The system notes stay under their Mechanics headings | Systems Index: Depends on from each note\'s cross-references; Owner from the topics\' Scope lines; "None yet" for On foot and god mode, Buying engines and rolling stock, and Cargo damage and loss. Script systems_index_columns_patch.py |')
sub(WR + 'Open Items/Vault organization - Open Items.md',
    '- **System notes:** their text keeps its Mechanics headings and is not sorted under the template\'s headings; "Depends on" and "Owner" in the Systems Index are blank.',
    '- **System notes:** "Depends on" and "Owner" filled in the Systems Index (decision 38); the notes stay under their Mechanics headings. Three systems have no owning topic: On foot and god mode, Buying engines and rolling stock, Cargo damage and loss (the user decides).')
sub(WR + 'Folder Guide.md', '`d09_t10_patch.py`,', '`d09_t10_patch.py`, `systems_index_columns_patch.py`,')
append('06-Production/Version History/Version History.md', '| 2026-12-09 | Systems Index (the Depends on and Owner columns, and one sentence of its intro); Decisions (row 38), Vault organization – Open Items, Folder Guide | On the user\'s word: Depends on filled from each system note\'s cross-references, Owner from the topics\' Scope lines; three systems have no owning topic yet. The system notes are unchanged. Snapshot 2026-12-09 1913 before Systems Index columns |')
