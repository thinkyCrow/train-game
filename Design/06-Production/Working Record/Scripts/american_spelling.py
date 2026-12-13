"""Audit decision 8 (2026-12-09): American spelling in the live notes.
Skips the root Sources and Archive folders, Working Record/Sources and /Archive, Version History, Scripts, .obsidian and copilot folders,
User Ideas.md (the user's own file), Audit.md and Decisions.md (records). Keeps "catalogue" (also American), "tonne" (a unit) and quoted names.
Usage: python3 american_spelling.py <vault root> [--write]"""
import os, re, sys, collections
root = sys.argv[1]; write = '--write' in sys.argv
skip_dirs = {'Sources', 'Archive', 'Version History', '.obsidian', '.copilot', 'copilot', '.claude', 'Scripts', '.git'}
skip_files = {'User Ideas.md', 'Audit.md', 'Decisions.md'}
M = {'colour':'color','colours':'colors','coloured':'colored','colourblind':'colorblind','customisation':'customization','customise':'customize',
     'customised':'customized','customising':'customizing','flavour':'flavor','flavours':'flavors','flavourful':'flavorful','centre':'center',
     'centres':'centers','centred':'centered','centreline':'centerline','centring':'centering','favour':'favor','favoured':'favored',
     'neighbour':'neighbor','neighbours':'neighbors','neighbouring':'neighboring','behaviour':'behavior','behaviours':'behaviors','labour':'labor',
     'metre':'meter','metres':'meters','litre':'liter','litres':'liters','modelled':'modeled','modelling':'modeling','modeller':'modeler',
     'labelled':'labeled','levelled':'leveled','normalised':'normalized','synthesised':'synthesized','specialisation':'specialization',
     'organised':'organized','signalling':'signaling','travelled':'traveled','travelling':'traveling','grey':'gray','greybox':'graybox',
     'tyre':'tire','tyres':'tires','fibre':'fiber','fibres':'fibers','cosy':'cozy'}
rx = re.compile(r'(?<![\w/])(' + '|'.join(sorted(M, key=len, reverse=True)) + r')(?![\w])', re.I)
KEEP = ['one-lever "cosy"', "Steam Wheels' one-lever cosy mode"]
def case(src, dst):
    if src.isupper(): return dst.upper()
    if src[0].isupper(): return dst[0].upper() + dst[1:]
    return dst
cnt = collections.Counter(); files = 0
for dp, dns, fns in os.walk(root):
    dns[:] = [d for d in dns if d not in skip_dirs]
    for f in fns:
        if not (f.endswith('.md') or f.endswith('.csv')) or f in skip_files: continue
        p = os.path.join(dp, f); enc = 'utf-8-sig' if f.endswith('.csv') else 'utf-8'
        s = open(p, encoding=enc).read(); guard = {}
        for i, k in enumerate(KEEP):
            if k in s: guard[f'\x00{i}\x00'] = k; s = s.replace(k, f'\x00{i}\x00')
        def sub(m):
            w = m.group(1); a = m.start(); pre = s[max(0, a-120):a]
            if re.search(r'https?://\S*$', pre): return w
            cnt[w.lower()] += 1; return case(w, M[w.lower()])
        t = rx.sub(sub, s)
        for g, k in guard.items(): t = t.replace(g, k)
        s0 = open(p, encoding=enc).read()
        if t != s0:
            files += 1
            if write: open(p, 'w', encoding=enc, newline='').write(t)
print(files, 'files;', sum(cnt.values()), 'words;', dict(cnt.most_common()))
