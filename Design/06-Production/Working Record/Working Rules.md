---
type: working-record
status: active
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/working-record]
created: 2026-12-09
---

# Working Rules

Read by every chat. Start Here holds the claim table and its six instructions; everything else about how to work is here. Technical and build chats have their own claim table and instructions, [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]] (decided 2026-12-10); the rest of this note applies to them too.

## Where things go

- **The vault** is at `N:\RailroadGame\Design`. Attached to a chat it appears as the folder `Design`.
- **Start Here** and **Start Here – Technical** take claims, releases and new topic rows only.
- **Your topic's note** (`Working Record/Topics/`) gets one dated line under Log when you claim or release it.
- **Your topic's Open Items file** (`Working Record/Open Items/`) is the short list of what is left. Keep it current. The wording and detail of undecided items go in the Pending Decisions Log.
- **Handoffs** go in `Working Record/Handoffs/`, one file per handoff, saying who it is from, who it is for and the date. Link it from the receiving topic's note under Handoffs. Before starting, check for a Handoff or Open Items file that concerns your topic.
- **Decided items** go in the design notes and the Decision Log, which is the spreadsheet `06-Production/Decision Log.csv` (one row per decision, appended at the end; reversals also in `Decision Log - Reversed.csv`; decided 2026-12-09).
- **Do not use anything in the vault's root `Sources` folder unless the user tells you to.**
- **The vault is the master copy (decided 2026-12-09).** The claude.ai project keeps two mirrors and no others, of Start Here and of Start Here – Technical (the second added and confirmed by the user 2026-12-10, so technical chats can reach it before they have the vault), so a chat opened without the vault can find them: each mirror's first line names its vault note. Edit the vault note, then refresh the mirror from it; never edit only the mirror. The ten other mirrors were removed on 2026-12-09 after checking that the vault held everything in them (Working Record/Decisions, row 35); vault notes are not copied into the project.
- **Do not search or use the vault's root `Archive` folder unless the user tells you to** (decided 2026-12-09). It holds superseded design text, such as the old price tiers. `Working Record/Sources/` (the transcriptions the values rest on) is fine to use.
- **User Ideas.md** is the user's own file. Do not edit it except to mark an idea accepted or rejected.
- **Each fact lives in one note.** Link to it instead of restating it ([[00-Index/Conventions|Conventions]], rule 1).
- **Edit only the notes your topic owns.** A problem found in another topic's note goes in that topic's Open Items file, under "Found by other chats" (Conventions, rule 2).
- **Create a new note only if no existing note covers the subject,** and add it to 00 Home (Conventions, rule 5).

## Frontmatter and tags

Every note starts with six frontmatter fields, in this order: `type`, `status`, `stage`, `solo-essential`, `tags` and `created`. What each holds, and the values for each kind of note: [[00-Index/Conventions|Conventions]], "Frontmatter". Tags use the vault's `gdd/…` family.

| Kind of note | type | Tags |
|---|---|---|
| Topic note | topic | gdd/production, gdd/topic, plus the area tag its design notes use (for example gdd/multiplayer) |
| Open Items file | open-items | gdd/production, gdd/open-items, plus the area tag |
| Handoff | handoff | gdd/production, gdd/handoff, plus the area tag |
| Other Working Record note | working-record | gdd/production, gdd/working-record |
| Design note | as its folder's other notes | as its folder's other notes |

Keep a topic note's `status` in step with its row in Start Here or Start Here – Technical (open, claimed, done).

**Templates (2026-12-09):** `Templates/` holds Topic Note, Open Items, Handoff and Data Page for these note kinds; start new notes of those kinds from them. It also holds System Design Doc, Research Note, Source Transcription, Experiment and Playtest Session. Which template to use and where to save the note: Conventions, "Templates".

## The user's standing rules: how to work

- **Record only decided items.** Label suggestions as suggestions. Exploratory talk stays in chat. "Commit" means writing to the vault, not a git commit. Git is in use, and snapshots stay as well, for rolling back in the middle of a session (decided 2026-12-09; Working Record/Decisions, row 23).
- Confirmed decisions go into the design notes where they belong; unconfirmed ones go in the pending file, so any chat can see cross-interactions.
- Flag conflicts, mistakes and ranges that need a single value. Update stale values. **Tables are preferred.** Most values get sliders. Focus on what belongs in 1.0.
- **Rounding (decided 2026-12-09): exact halves round up** (665 gal → 670; $3,225 → $3,250; 28.5 ft → 29 ft). Python's `round` sends halves to the even number instead, so scripts use floor(value ÷ step + 0.5) × step, taken after clearing float error (for example `round(x, 6)` first). Where a table shows the parts of a rounded total, the parts are shown unrounded (to the dollar) and only the total is rounded, as in the engine price table.
- Decision Log rows get a "Your idea" ✓ for the user's ideas. Researched or calculated values never get the check.
- **Take a snapshot before each round of changes** (06-Production/Version History) and list the notes changed. Leave the root `Sources` folder, the `.copilot` cache (the Obsidian Copilot plugin's; decided 2026-12-09) and the zips already in Version History out of the snapshot.

## The user's standing rules: design

These repeat decisions recorded in the Decision Log and the design notes, which are the authority.

- Engine and car figures are **as built** (release year, before rebuilds).
- **Sourcing rule:** sourced values, with preference for the catalogue and as-built records. Apply it without asking where it already answers.
- **Year rule (reworded 2026-12-05 in the Legal chat):** the **build year** is shown in front of a store name; where the values come from a later source, the source-year gap is recorded (engines: Locomotive Roster, "Store names"). Levels stay as set; nothing unlocks before its build year.
- **Narrow gauge only.** Truck count follows history. Engines with no narrow-gauge example are dropped.
- **Tractive effort stays on the vault formula** for every engine (0.85 × P × bore² × stroke ÷ driver diameter for rod engines, **0.75 × P for geared engines** (Lima's rule, accounting for gear losses; decided 2026-12-05); × gear ratio; × 1.5 for three-cylinder Shays; × 2 for the Fairlie; compound form for Vauclain compounds).
- **Speeds are calculated for every engine:** rod engines practical at 1,100 ft/min piston speed, integrity at 1,600; geared engines practical at the builder's speed limit as an engine-shaft speed (Lima's per-class figures; other builders by size), integrity × 1.45 (revised 2026-12-03). No exceptions made to match articles.
- **Car sizes S / M / L are abandoned in favor of payload ton classes.** The word "variant" is dropped. Engines keep S / M / L / XL, and **cabooses and secure express cars keep S / M / L** as a written exception, since they have no payload class (decided 2026-12-09).
- The user does not want to reopen how units are calculated (the user reopened it on 2026-12-05 for bulk goods, logs, rails, beams and pipes: amounts and pay by the ton). At most 2 Automobiles per flat.
- No more than four cranes on a loading platform. (The 30 ft car limit was dropped 2026-12-05: curve limits and each car's figures decide.)
- The hand-crane cycle keeps its smooth, unhurried look: re-anchored by the user 2026-12-05 to 15 s at a 2.9 t lift (13 s on steam), timed along the hoist curve, so a 1 t lift takes 13.8 s.
