---
type: topic
status: done
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/topic, gdd/technical]
created: 2026-12-12
---

# Train and track contract

**Kind:** Technical

**Scope:** How the Train system and the Track system meet without either naming the other (decided 2026-12-12: Train is not tied to a track system). What a train asks of "a track" (the questions and the shape of a position on rails), where that contract is declared, which side keeps a train's path through switches, and who joins a train system to a track system in a game. It decides no track shapes or file fields: those are with [[06-Production/Working Record/Topics/Track and test oval|Track and test oval]]. It decides nothing inside the solver: that is with [[06-Production/Working Record/Topics/Train solver|Train solver]]. The module list, layers and dependency rules are with [[06-Production/Working Record/Topics/Technical design|Technical design]]. Decisions are written to the Technical Design Document under a heading of their own and to the Decision Log.

**Needed by:** Prototype 1 (checkpoint 1a): the Train solver and the track system are both built against it.

## Start reading

- [[05-Technical/Technical Design Document|Technical Design Document]], "Architecture overview" (the three layers) and "Major modules" (the module list; the bullets "Train is not tied to a track system" and "How the modules depend on each other")
- Technical Design Document, "Track data model": rows Position, Moving along, Entering a segment, Train path, Swappable, Lookup and Ground height
- Technical Design Document, "Train physics": rows Core, Clock and Clients
- [[05-Technical/Networking|Networking]], "Replication" and "Message schema (draft)": a train's lead position on the wire
- [[06-Production/Working Record/Open Items/Train solver - Open Items|Train solver – Open Items]] and [[06-Production/Working Record/Open Items/Track and test oval - Open Items|Track and test oval – Open Items]]

## Handoffs

- None yet.

## Open items

- [[06-Production/Working Record/Open Items/Train and track contract - Open Items|Train and track contract – Open Items]]

## Rules

- [[06-Production/Working Record/Start Here - Technical|Start Here – Technical]]
- [[06-Production/Working Record/Working Rules|Working Rules]]
- [[00-Index/Conventions|Conventions]]

## Log

One dated line each time the topic is claimed or released.

- 2026-12-12: note created by the Technical design chat on the user's word; not yet claimed.
- 2026-12-12: claimed. The contract is settled here with the user, one decision at a time, toward Prototype 1.
- 2026-12-12: done. The contract is decided with the user and written into the Technical Design Document ("Train and track contract") and the Decision Log: the outline, the position, four questions and the rules for asking, the train path, the wire form, the Unreal hand-over and the test track. The header in `CrowCore` is the Track and test oval chat's to write and the test track the Train solver chat's. Left, not decided: the user's idea of a numbering helper for unnumbered track (Open Items).
