---
type: reference
status: active
stage: concept
solo-essential: true
tags: [gdd/index, gdd/reference]
created: 2026-12-09
---

# Conventions

How the vault is laid out, how notes are named and which templates to use. Agreed with the user on 2026-12-09. Where chat output goes, and the user's standing rules, are in [[06-Production/Working Record/Working Rules|Working Rules]]; what each Working Record file holds is in the [[06-Production/Working Record/Folder Guide|Folder Guide]]. This note links to them and does not repeat them.

The folders marked "new" below do not exist yet; each is made with its first note. The moves and renames that brought the vault in line with this note were carried out on 2026-12-09; what was done and what is still open is in [[06-Production/Working Record/Audit|Audit]], "Move plan, 2026-12-09".

## Rules

1. **Each fact lives in one note.** Link to it instead of restating it.
2. **Edit only the notes your topic owns.** Log a problem found elsewhere in the owning topic's Open Items file (`Working Record/Open Items/`), under "Found by other chats". Which topic owns a note or a section: the Scope line of each topic note, and Folder Guide, "Where decided content lives". If no topic owns it, ask the user.
3. **Read [[06-Production/Working Record/Start Here|Start Here]] first,** then open only the notes you need. Technical and build chats read [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]] instead (decided 2026-12-10).
4. **Keep the `stage` and `solo-essential` frontmatter on every note** (see "Frontmatter" below).
5. **Create a new note only if no existing note covers the subject.** Add it to [[00-Index/00 Home|00 Home]].
6. **If a doc and the prototype disagree, flag it.** Then update the doc or cut the feature.
7. **If two docs disagree and nothing is prototyped, ask the user.** Record the answer in the [[06-Production/Decision Log|Decision Log]].
8. **Never put game-specific content in `Templates/`.**
9. **Take a snapshot before each round of changes,** so a change can be rolled back in the middle of a session. How: Working Rules; where: [[06-Production/Version History/Version History|Version History]]. Make no other backup or copy of a file.
10. **Start Here and Start Here – Technical change in two ways only:** marking a topic claimed or released, or adding a new topic row for work that needs its own chat. Nothing else goes in either.

## Folder structure

| Folder | Holds |
|---|---|
| `00-Index/` | 00 Home (the list of every design note), this note, Examples and References |
| `01-Concept/` | The pitch, the pillars, the player, and the dated research on rivals |
| `02-Design/` | How the game plays: the GDD hub, Core Loop, Mechanics, Progression and Economy and the other design notes |
| `02-Design/Systems/` | One note per system, listed in Systems Index |
| `03-Content/` | The data pages listed in Content Lists, and the world and map notes |
| `04-Presentation/` | UI, art, audio, localization |
| `05-Technical/` | The Technical Design Document and its companion notes |
| `06-Production/` | Scope and Roadmap, the prototype scope notes, the logs and registers, the Decision Log and its CSV files |
| `06-Production/Experiments/` (new) | One dated note per experiment, each with a row in the Prototype Log |
| `06-Production/Playtests/` (new) | One dated note per playtest session, each with a row in Playtest Plan and Log |
| `06-Production/Version History/` | The snapshot zips and the note that lists them |
| `06-Production/Working Record/` | Start Here, Start Here – Technical, Working Rules, the Folder Guide and the record of how values were reached. Its subfolders (Topics, Open Items, Handoffs, Archive, Scripts, Sources) are described in the Folder Guide |
| `06-Production/Working Record/Drafts/` | Working papers whose decided content is already in the design notes |
| `07-Business/` | Market, money, legal, store page and launch |
| `Archive/` | Superseded design text and retired templates. Not searched or used unless the user says so (Working Rules) |
| `Sources/` | The scanned books and catalogues. Not used unless the user says so (Working Rules) |
| `Templates/` | The templates listed below, and nothing about this game |

A new folder is made only when its first note is. Scripts live only in `Working Record/Scripts/`, transcriptions only in `Working Record/Sources/`.

## Naming

| Kind | File name | Example |
|---|---|---|
| Design note, data page, research note | Plain words that match the note's title. No date, no chat name | `Cargo Values.md` |
| System note | The system's name | `Braking.md` |
| Topic note | The topic exactly as its Start Here row has it, in sentence case (Cargo Mini Game keeps its capitals) | `Wear and damage.md` |
| Open Items file | `<Topic> - Open Items` | `Wear and damage - Open Items.md` |
| Handoff | `Handoff - <Subject>`; the sending and receiving topics go in the `from` and `for` frontmatter | `Handoff - Unloading cranes.md` |
| Experiment | `YYYY-MM-DD <Subject>` | `2027-01-14 Hand-driving feel.md` |
| Playtest session | `YYYY-MM-DD Playtest - <tester or group>` | `2027-03-02 Playtest - two friends.md` |
| Archived note | `<Original name> - superseded YYYY-MM-DD`, the date it stopped being current | `Cargo Values - price tiers superseded 2026-12-07.md` |
| Snapshot | `YYYY-MM-DD HHMM before <change>.zip`, Detroit time | `2026-12-09 1515 before conventions and templates.zip` |
| Source transcription | Lower case with underscores: `<publisher>_<year>_<what>.md` | `porter_1908_tables.md` |
| Page image | `<book>_<year>_p<page>_<what>.png` | `cbd_1906_p16_coupler_side_clearance.png` |
| Script | Lower case with underscores, named for what it calculates or changes; a one-off edit script ends in `_patch.py`; the scripts of one job share a folder, `<job>_YYYY-MM-DD/` if the job is dated | `curve_limits.py`, `calc_audit_2026-12-09/` |
| Spreadsheet (CSV) | The name of the note that describes it | `Decision Log.csv` |

- **Separator:** a file name uses a hyphen with a space each side. The title inside the note may use an en dash.
- **Spelling:** American, as decided on 2026-12-09 (Working Record/Decisions, decision 8).
- **A rename** updates every link to the note. Only Start Here and Start Here – Technical have claude.ai project mirrors (Working Rules, the mirror rule).
- **In-game data IDs** (the names the build uses for goods, industries and engines) are not covered here. They belong to the Technical design topic.

## Links

- Link with the full path and a short name: `[[03-Content/Cargo Values|Cargo Values]]`. Inside a table, write the bar as `\|`.
- Point at a section by naming its heading after the link, for example: Mechanics, "E2c".
- Name a script, CSV file or folder in backticks with its path from the vault root. These are not links.
- In a template, write a placeholder as plain text. A link to a note that does not exist creates an empty note when clicked.

## Frontmatter

Every note starts with these six fields, in this order:

| Field | Value |
|---|---|
| `type` | The kind of note. Topic notes, Open Items files, handoffs and other Working Record notes: Working Rules, "Frontmatter and tags". Other kinds: the table below, or the same as the other notes in the folder |
| `status` | `draft` (being written), `active` (in use and kept current), `open` / `claimed` / `done` (topic notes and Open Items files, in step with Start Here or Start Here – Technical), `planned` (an experiment not yet run), `superseded` (an archived note) |
| `stage` | The stage of the project the note is first needed in. Values in use: `concept`, `pre-production`, `prototype`, `production`, `polish`, `live` |
| `solo-essential` | `true` if a solo developer needs the note, `false` if it is only worth adding as the project grows. 00 Home's stars follow it |
| `tags` | The `gdd/…` family: the folder's tag, the kind's tag and the area tag the related design notes use |
| `created` | The date the note was created, YYYY-MM-DD. Not `date` |

A handoff adds `from` and `for`. An experiment adds `build` and `timebox`. A playtest session adds `build` and `tester`.

| Kind | type | stage | solo-essential | tags |
|---|---|---|---|---|
| Topic note, Open Items file, handoff | as in Working Rules | pre-production | true | as in Working Rules |
| Other Working Record note, source transcription | working-record | pre-production | false | gdd/production, gdd/working-record |
| System note | system | prototype | false | gdd/design, gdd/system, plus the area tag |
| Data page | content | production | true | gdd/content, gdd/data |
| Research note | concept (business in `07-Business/`) | pre-production | false | gdd/concept or gdd/business, plus the area tag |
| Experiment | experiment | prototype | true | gdd/production, gdd/prototype |
| Archived note | archive | as the note it came from | false | the original's tags, plus gdd/archive |
| Playtest session | playtest | prototype | false | gdd/production, gdd/playtest |

The `stage` and `solo-essential` values in this table are the templates' defaults. Change them on a note they do not fit.

## Templates

Start a note of one of these kinds from its template. A kind with no template copies the shape of the other notes in its folder.

| Template | Use it for | Save the note in |
|---|---|---|
| [[Templates/Topic Note\|Topic Note]] | A new topic row's note | `06-Production/Working Record/Topics/` |
| [[Templates/Open Items\|Open Items]] | The same topic's list of what is left | `06-Production/Working Record/Open Items/` |
| [[Templates/Handoff\|Handoff]] | What one chat hands another | `06-Production/Working Record/Handoffs/` |
| [[Templates/Data Page\|Data Page]] | A page of tables listed in Content Lists | `03-Content/` |
| [[Templates/System Design Doc\|System Design Doc]] | One system, listed in Systems Index | `02-Design/Systems/` |
| [[Templates/Research Note\|Research Note]] | Dated research on rivals, the market or history | `01-Concept/`, or `07-Business/` for market and money |
| [[Templates/Source Transcription\|Source Transcription]] | The tables or pages read from one source | `06-Production/Working Record/Sources/` |
| [[Templates/Experiment\|Experiment]] | One prototype question and its result | `06-Production/Experiments/` |
| [[Templates/Playtest Session\|Playtest Session]] | One session with one tester or group | `06-Production/Playtests/` |

The stock Decision and Level templates do not fit this game. They were retired to `Archive/Templates/` on 2026-12-09 (move plan, M-08); do not start notes from them. Decisions go in the Decision Log's CSV files (Working Rules).
