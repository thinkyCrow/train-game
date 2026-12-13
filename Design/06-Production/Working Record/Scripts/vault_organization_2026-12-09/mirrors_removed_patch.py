"""2026-12-09, on the user's word (Decisions, row 35): the claude.ai project keeps one mirror, of Start Here. The other ten were
compared with their vault notes line by line (nothing missing from the vault) and deleted from the project. This script brings
the vault's rules and pointers in line: pointers to a project doc now name the vault note. No other text changes.
Usage: VAULT=<vault root> python3 mirrors_removed_patch.py"""
from vo import *
WR = '06-Production/Working Record/'; H = WR + 'Handoffs/'
MB, TD = 'Handoff - Market research and brainstorm mailbox', 'Handoff - Market research for Technical design'
sub(WR + 'Working Rules.md', "A claude.ai project doc that copies a vault note is a mirror: its first line names the vault note. Edit the vault note, then refresh the mirror from it; never edit only the mirror.",
    "The claude.ai project keeps one mirror, of Start Here, so a chat opened without the vault can find it: its first line names the vault note. Edit the vault note, then refresh the mirror from it; never edit only the mirror. The ten other mirrors were removed on 2026-12-09 after checking that the vault held everything in them (Working Record/Decisions, row 35); vault notes are not copied into the project.")
sub('00-Index/Conventions.md', "- **A rename** updates every link to the note and the first line of any claude.ai project mirror (Working Rules, the mirror rule).",
    "- **A rename** updates every link to the note. Only Start Here has a claude.ai project mirror (Working Rules, the mirror rule).")
B = WR + 'Brainstorm Record - Ideas Only.md'
sub(B, "the same text is the claude.ai project doc *Brainstorm Record – Ideas Only*. The brainstorm chat keeps both in step (last synced 2026-12-06).",
       "the claude.ai project doc *Brainstorm Record – Ideas Only* held the same text until it was removed on 2026-12-09 (Working Record/Decisions, row 35); this vault note is now the only copy.")
sub(B, "*Market Research – Brainstorm Handoff* (claude.ai project; shared mailbox", f"*Market Research – Brainstorm Handoff* (`Working Record/Handoffs/{MB}.md`; shared mailbox")
sub(B, "*Brainstorm Handoff – Updates for Existing Chats* (claude.ai project; what each", "*Brainstorm Handoff – Updates for Existing Chats* (`Working Record/Handoffs/Handoff - Brainstorm updates for existing chats.md`; what each")
F = WR + 'Folder Guide.md'
sub(F, "and renamed on 2026-12-09, with their project mirrors keeping the old names:", "and renamed on 2026-12-09 (their project copies were removed the same day):")
sub(F, "(2026-12-06; also in the claude.ai project as *Technical Handoff – Prototype 1*)", "(2026-12-06)")
sub(F, "(2026-12-07; also in the claude.ai project; renamed", "(2026-12-07; renamed")
sub(F, "Kept in step with the claude.ai project doc of the same name (2026-12-06).", "The claude.ai project copy was removed on 2026-12-09.")
sub(WR + 'Roadmap - Planning Record.md', "This vault note is the master; the project doc mirrors it.", "This vault note is the only copy since the project doc was removed on 2026-12-09 (Working Record/Decisions, row 35).")
for t in ('Accessibility, UI and controls', 'Cargo Mini Game', 'Industries', 'Loading equipment'):
    sub(WR + f'Topics/{t}.md', "(*Loading and Unloading – How It Plays*; mirrored in the claude.ai project)", "(*Loading and Unloading – How It Plays*)")
sub(WR + 'Topics/Game design brainstorm.md', " (kept in step with the claude.ai project doc of the same name)", "")
sub('06-Production/Prototype 1 Scope.md', " (mirrored in the claude.ai project as *Loading and Unloading – How It Plays*)", " (*Loading and Unloading – How It Plays*)")
sub('06-Production/Scope and Roadmap.md', "(Working Record; mirrored in the claude.ai project)", "(Working Record)")
sub('01-Concept/Competitive Analysis.md', "Details: project doc `claude/Market Research - Brainstorm Handoff.md`, request 9.", f"Details: [[{H}{MB}|{MB}]], request 9.")
FC = '01-Concept/Feature Comparison.md'
sub(FC, "through the project doc `claude/Market Research - Brainstorm Handoff.md`.", f"through the [[{H}{MB}|{MB}]].")
sub(FC, "Technical inputs in project doc `claude/Technical Handoff - From Market Research.md`", f"Technical inputs in [[{H}{TD}\\|{TD}]]")
sub(H + 'Handoff - Technical design (prototype 1).md', "and the claude.ai project docs *Technical Handoff – From Market Research* and *Roadmap – Planning Record*.",
    f"and the vault notes *Technical Handoff – From Market Research* (`Working Record/Handoffs/{TD}.md`) and *Roadmap – Planning Record* (`Working Record/Roadmap - Planning Record.md`).")
sub(H + TD + '.md', "; also the project doc *Loading and Unloading – How It Plays*)", ", *Loading and Unloading – How It Plays*)")
sub(WR + 'Open Items/Production and prices - Open Items.md', "the corrected figure in the handoff and its project mirror.", "the corrected figure in the handoff (its project mirror was removed 2026-12-09).")
sub(WR + 'Open Items/Technical design - Open Items.md', "the corrected wording in those three places and the project mirror.", "the corrected wording in those three places (the project mirror was removed 2026-12-09).")
P = WR + 'Pending Decisions Log.md'
sub(P, "Handoff - Unloading cranes.md** (also in the claude.ai project) |", "Handoff - Unloading cranes.md** |")
sub(P, 'Suggestions written into the project doc "Unloading Cranes Handoff - From Freight Cars" (section', 'Suggestions written into `Working Record/Handoffs/Handoff - Unloading cranes.md` (section')
sub(P, 'Noted in the project doc "Technical Handoff - From Market Research" |', f'Noted in `Working Record/Handoffs/{TD}.md` |')
sub(P, 'Handoffs: claude.ai project, "Production and Prices Handoff - Updates for Other Chats".', 'Handoffs: `Working Record/Handoffs/Handoff - Production and prices updates for other chats.md`.')
DEC = WR + 'Decisions.md'
s = rd(DEC).rstrip('\n')
s += "\n| 35 | 2026-12-09 | The claude.ai project mirrors (changes decision 3; settles move plan M-06) | Keep only the Start Here mirror; remove the other ten, after making sure nothing in them is missing from the vault. Reason: a mirror only helps a chat that has no vault attached, and each one is a second copy to refresh | Checked: every line of the ten project docs is in its vault note (0 missing); the five refreshed earlier that day had not changed since the morning's rewrite from the vault, and 52 passages from their earlier text were found in the vault. Ten project docs deleted. Working Rules (the mirror rule), Conventions (renames), Folder Guide, and 22 pointers in 16 notes that named a project doc now name the vault note. No Conventions mirror is made (M-06 dropped). Script mirrors_removed_patch.py |\n"
wr(DEC, s)
O = WR + 'Open Items/Vault organization - Open Items.md'
s = rd(O); i = s.index('- **M-06:**'); j = s.index('\n', i) + 1; wr(O, s[:i] + s[j:]); print('ok M-06 line removed')
sub(F, '`w01_route_leftovers_patch.py`, `h_boundaries_patch.py`,', '`w01_route_leftovers_patch.py`, `h_boundaries_patch.py`, `mirrors_removed_patch.py`,')
found('L-08', 'Open Items: Economy and growth, Production and prices, Roadmap, Technical design, Wear and damage (two places), under "Carried over from Start Here (2026-12-09)"; Pending Decisions Log, "Production and prices: agreed directions" (a sync note)',
      'These history lines name claude.ai project docs ("Start with the claude.ai project doc …", "also in the claude.ai project"). The ten project mirrors were removed on 2026-12-09 (decision 35) and the same text is in the vault under `Working Record/` and `Working Record/Handoffs/`. Not changed, because those sections are history kept as written')
A = AUDIT; s = rd(A)
for old, new in [("To decide: may a summary note restate facts, or does E2c become links |", "To decide: may a summary note restate facts, or does E2c become links. (The project mirror was removed on 2026-12-09, decision 35; E2c is now in `02-Design/Systems/Loading, unloading and payment.md`) |"),
                 ("To decide: cut the handoff sections to links and mirror the research note, or keep the copy.", "To decide: cut the handoff sections to links, or keep the copy. (Update 2026-12-09: the mirrors were removed, decision 35, so the reason for keeping the handoff copy is gone.)")]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
wr(A, s)
V = '06-Production/Version History/Version History.md'
s = rd(V).rstrip('\n')
s += '\n| 2026-12-09 | claude.ai project: ten mirror docs deleted, Start Here kept. Vault: Working Rules, Conventions, Folder Guide, Brainstorm Record, Roadmap – Planning Record, Scope and Roadmap, Prototype 1 Scope, Competitive Analysis, Feature Comparison, two handoffs, five topic notes, two Open Items files, Pending Decisions Log (pointers only); Decisions (row 35), Audit, Vault organization – Open Items | On the user\'s word, after a line-by-line check that the vault holds everything the ten mirrors held. The mirror rule now covers Start Here alone; pointers that named a project doc name the vault note. No design text changed. Snapshot 2026-12-09 1703 before removing the project mirrors |\n'
wr(V, s)
