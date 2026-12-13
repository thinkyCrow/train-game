"""Fill the blank `created` frontmatter field with the best date the vault's own evidence gives
(Audit move plan M-21, 2026-12-09). Frontmatter only: no note text changes. Safe to run twice.

Basis of each date:
- Stock notes that came with the vault (every blank outside Working Record): 2026-11-26, the
  `created` date of 00 Home and the eight other notes made with the vault. Their files were last
  written together on 2026-11-27, so they are no later than that.
- Source transcriptions: the date in the note's own heading lines; where it has none, the first
  Version History row that names the file, or the file's last-saved date (Detroit time).
- User Ideas: 2026-12-09, the file's last-saved date and its first mention in the vault. It may be older.
Usage: python3 frontmatter_created_patch.py <vault root> [--write]"""
import os, re, sys

root = sys.argv[1]
write = '--write' in sys.argv
WR = '06-Production/Working Record'
STOCK = '2026-11-26'
SOURCES = {
    'alco_1917_table14.md': '2026-12-03',            # heading
    'baldwin_1885_tables.md': '2026-12-02',          # heading
    'baldwin_1900_tables.md': '2026-12-02',          # file date
    'brakes_sources.md': '2026-12-04',               # heading
    'brooks_1899_tables.md': '2026-12-02',           # file date
    'caboose_sources.md': '2026-12-05',              # heading
    'car_builders_dictionary_tank_cars.md': '2026-12-04',  # heading
    'car_outside_dimensions.md': '2026-12-05',       # heading
    'climax_1924_tables.md': '2026-12-02',           # heading
    'climax_a_frame_drawings.md': '2026-12-05',      # heading
    'climax_a_gears.md': '2026-12-05',               # heading
    'coupler_swing_sources.md': '2026-12-05',        # heading
    'ctsrr_dispatch_fall_2005.md': '2026-12-06',     # heading
    'curve_running_gear_sources.md': '2026-12-05',   # heading
    'cutoff_and_steam_rate_sources.md': '2026-12-05',  # heading
    'drgw_1923_roster.md': '2026-12-05',             # Version History
    'general_vallejo.md': '2026-12-05',              # heading
    'heisler_55_8_38_data_sheet.md': '2026-12-05',   # heading
    'heisler_articles.md': '2026-12-02',             # heading
    'lima_shay_1921_tables.md': '2026-12-02',        # heading
    'lima_shay_speed_limits.md': '2026-12-03',       # heading
    'orer_1917_tables.md': '2026-12-05',             # Version History
    'osl_narrow_gauge_c1900.md': '2026-12-06',       # heading
    'poors_manual_tables.md': '2026-12-05',          # heading
    'porter_1908_tables.md': '2026-12-05',           # Version History
    'power_at_speed_sources.md': '2026-12-03',       # heading
    'rail_sections_asce.md': '2026-12-05',           # heading
    'sand_sources.md': '2026-12-05',                 # heading
    'slack_sources.md': '2026-12-04',                # heading
    'south_park_passenger_drawings.md': '2026-12-06',  # heading
    'sv18_baldwin_spec.md': '2026-12-05',            # heading
    'tweetsie_12_tender.md': '2026-12-05',           # heading
    'wear_service_life_sources.md': '2026-12-06',    # heading
}

def date_for(rel):
    d, f = os.path.split(rel)
    if d == WR + '/Sources': return SOURCES.get(f)
    if rel == WR + '/User Ideas.md': return '2026-12-09'
    if rel.startswith(WR + '/'): return None
    return STOCK

done = 0
for top in sorted(os.listdir(root)):
    if not (re.match(r'0\d-', top) or top == 'Archive'): continue
    for d, _, files in os.walk(os.path.join(root, top)):
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
            if not f.endswith('.md') or rel.startswith('Archive/Templates/'): continue
            p = os.path.join(root, rel)
            s = open(p, encoding='utf-8', newline='').read()
            if not s.startswith('---\n'): continue
            end = s.find('\n---\n', 4)
            head = s[:end]
            if not re.search(r'^created: *$', head, re.M): continue
            date = date_for(rel)
            if date is None: print('NO DATE', rel); continue
            new = re.sub(r'^created: *$', 'created: ' + date, head, count=1, flags=re.M) + s[end:]
            done += 1
            print(('WROTE ' if write else 'WOULD ') + date + ' ' + rel)
            if write: open(p, 'w', encoding='utf-8', newline='').write(new)
print(done, 'dated')
