---
type: open-items
status: claimed
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/multiplayer]
created: 2026-12-09
---

# Multiplayer – Open Items

Topic note: [[06-Production/Working Record/Topics/Multiplayer|Multiplayer]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*"Open now" was drafted in the 2026-12-09 restructure; the owning chat confirms it on its next claim.*

- Open rows in the Pending log, "Multiplayer": empty dedicated servers; returning players; ghost train details; crew pay and XP by proximity; bunks outside companies; switch races; host permission list; chat and moderation; industry points and player count; calendar tied to the host; local profile trust.
- Sessions and matchmaking (blank).
- Networking note not edited since the fold-in beyond its topology line.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-12: D17 (joining rules for the two-client test; readiness handoff). **The code side and part of the rules are decided** (the user, in the Technical design chat, T9; Decision Log; [[05-Technical/Networking|Networking]], "Sessions and matchmaking"): players find the server through the Steam server list, a friend invite, or right-clicking a friend in Steam to join their game, with direct connect as a debug fallback; on joining, the game build version and every pack's ID, pack version and format version must match the server's exactly, or the join is refused with a message naming what differs. Still yours: what a returning driver finds (the ghost train's details), and whether the exact-match rule is relaxed later. Found by the Technical design chat.
- 2026-12-12: D17 (what a returning driver finds). **Decided by the user in the Technical design chat** (T11; Decision Log; [[05-Technical/Data and Save Systems|Data and Save Systems]], "Save data"): a returning player starts on the train they were last on if it still exists and has not moved since they left, or at their last spot on foot if it is still clear; otherwise at the spawn platform. Also the user's: **a later multiplayer feature shares maps** both in game and through the Workshop already discussed; the save carries its pack list and format version so it can stand alone. Still yours: what a ghost train shows, and how map sharing works. Found by the Technical design chat.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From "Open items by branch"

**Selected for discussion (2026-12-06, second chat): Multiplayer.** Mostly game design (the rules players meet: sessions and joining, join and leave, ownership and co-op in play, caboose bunks as fast travel); the replication and authority code stays with Technical design. Starts from 02-Design/Multiplayer and Social Design and 05-Technical/Networking, the Multiplayer row below and the Pending log. Decided 2026-12-06: single player pauses and runs a local server that a toggle turns multiplayer; new joiners get a free starter and $2,000; a dropped driver's train runs on as a ghost train until someone takes it over; caboose bunk rules; anyone can throw a switch, never under a moving train. Open items: Pending log, "Multiplayer".

### From the branch table, "Open items it inherits"

Row heading: **Multiplayer ◀ SELECTED (2026-12-06)**

Caboose bunks as fast travel to a friend's train (Freight cars, 2026-12-06; travel rules decided here 2026-12-06). Much is already decided (Multiplayer and Social Design, 2026-11-29 on): 16 players on player-hosted servers, host permission sets, ownership, companies, co-op driving rules, profile unlocks, shared industry progress; player presence is set in the One-Pager (on-foot character, god mode, first-person cab, entering an engine) plus the focus model (2026-12-05). Networking (05-Technical) has the authority model, replication and bandwidth. Networking's topology now says dedicated servers from day 1, player-hosted (updated 2026-12-06; Decision Log). Decided 2026-12-06: single player pauses and runs a local server switchable to multiplayer by a toggle; new joiners get a free starter and $2,000; ghost trains; caboose bunk rules; anyone throws switches, never under a moving train. Open (Pending log, "Multiplayer"): empty dedicated servers; returning players; ghost train details; crew pay and XP by proximity; bunks outside companies; switch races; host permission list; chat and moderation; industry points without the remainder lost; calendar tied to the host; local profile trust; sessions and matchmaking (blank). Roadmap order: first, with Technical design

### From "Not finished in the fold-in"

| Item | State |
|---|---|
| Networking | Not edited; shared industry progress (global crane tiers, the global steam unlock) is now cross-referenced in Multiplayer and Social Design |
