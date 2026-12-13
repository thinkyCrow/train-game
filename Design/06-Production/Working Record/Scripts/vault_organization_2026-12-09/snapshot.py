"""Take a Version History snapshot (Working Rules; Conventions rule 9).
Leaves out the root Sources folder, .copilot, .claude and the zips already in Version History.
Usage: python3 snapshot.py <vault root> "<change>"   ->  YYYY-MM-DD HHMM before <change>.zip (Detroit time)"""
import os, sys, zipfile, datetime
from zoneinfo import ZoneInfo
root, change = sys.argv[1], sys.argv[2]
now = datetime.datetime.now(ZoneInfo('America/Detroit'))
name = f"{now:%Y-%m-%d %H%M} before {change}.zip"
out = os.path.join(root, '06-Production/Version History', name)
assert not os.path.exists(out), out
n = 0
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for dp, dns, fns in os.walk(root):
        rel = os.path.relpath(dp, root).replace(os.sep, '/')
        if rel == '.':
            dns[:] = [d for d in dns if d not in ('Sources', '.copilot', '.claude', '.git')]
        dns[:] = [d for d in dns if d != '__pycache__']
        for f in fns:
            if rel == '06-Production/Version History' and f.endswith('.zip'): continue
            p = os.path.join(dp, f)
            z.write(p, os.path.relpath(p, root)); n += 1
print(name, n, 'files', os.path.getsize(out), 'bytes')
