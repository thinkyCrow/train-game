---
type: production
status: active
stage: prototype
solo-essential: true
tags: [gdd/production, gdd/working-record, gdd/index, gdd/technical]
created: 2026-12-10
---

# Working Record – Start Here – Technical

For chats that decide how the game is built, or that build it. Design chats use [[06-Production/Working Record/Start Here|Start Here]]. The vault is at `N:\RailroadGame\Design`; attached to a chat, it appears as the folder `Design`. The Unreal project is at `N:\RailroadGame\Game\RailroadGame`; attached to a chat, it appears under the folder `Game`.

1. Pick one Open row. Change its Status to Claimed and put the date in the Date column.
2. Read the row's note and what it links to, and check for its Handoff and Open Items files. Then read the design notes the work needs, across topics. Edit only the notes your own topic owns.
3. The design notes are the authority for every value and rule. Do not change one in code or data. Where the design is missing something, or the build disagrees with it, hand it to the owning topic (a handoff, linked from that topic's note). Use a stand-in only if the user agrees, and label it as one.
4. Code, config and assets go in the Unreal project. The vault gets decisions (the design note and the Decision Log), results (the Prototype Log, or an Experiment note for a bigger test) and your Open Items file. Make a git commit only when the user asks.
5. When you finish, set Status to Done (put the date in the Date column) or Open (clear the Date column), and add one line of notes to the row's note, under Log.
6. If you find work that needs its own chat, add a row with a link to the note that holds the details. Check first that no row here or in Start Here covers it.
7. Only claim or release rows, or add a new row. Do not add anything else to this file.
8. Do not use anything in the vault's root `Sources` folder unless the user tells you to.

Each row is one line. Details belong in the linked note. "Waits on" names what must be settled before the work can go ahead.

| Topic | Note | Waits on | Status | Date |
|---|---|---|---|---|
| Technical design | [[06-Production/Working Record/Topics/Technical design\|Technical design]] | – | Claimed | 2026-12-12 |
| Prototype 1 | [[06-Production/Working Record/Topics/Prototype 1\|Prototype 1]] | Technical design (T1–T12); [[06-Production/Working Record/Handoffs/Handoff - Prototype 1 readiness\|Handoff - Prototype 1 readiness]] | Claimed | 2026-12-13 |
| Train solver | [[06-Production/Working Record/Topics/Train solver\|Train solver]] | Technical design (T2, T5, T7) | Open |  |
| Track and test oval | [[06-Production/Working Record/Topics/Track and test oval\|Track and test oval]] | Technical design (T6); Roadmap (D7) | Claimed | 2026-12-10 |
| Terrain and map generation | [[06-Production/Working Record/Topics/Terrain and map generation\|Terrain and map generation]] | Map and world design (map size; whether players generate maps in the game) | Open |  |
| Train and track contract | [[06-Production/Working Record/Topics/Train and track contract\|Train and track contract]] | – | Done | 2026-12-12 |
