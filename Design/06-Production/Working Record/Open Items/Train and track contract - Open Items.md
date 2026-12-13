---
type: open-items
status: done
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/technical]
created: 2026-12-12
---

# Train and track contract – Open Items

Topic note: [[06-Production/Working Record/Topics/Train and track contract|Train and track contract]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*Drafted 2026-12-12 by the Technical design chat; taken up by this topic's chat on claiming it the same day. Decided so far (the user, 2026-12-12; Decision Log; [[05-Technical/Technical Design Document|Technical Design Document]], "Train and track contract"): `CrowTrainCore` and `CrowTrain` do not name `CrowTrackCore` or `CrowTrack`, so each can be used without the other; the outline (the contract is declared in `CrowCore`, `CrowTrackCore` answers, `CrowTrainCore` asks, the game module joins them); the shape of a position on rails (a piece number, a distance from the piece's start and a facing, readable by the train); the three questions (what the track is like here; where here is in the world; move from here by this distance); answers given as the vehicle faces; the two "here" questions take a whole train's positions in one call; a found or not-found mark on every answer; `CrowTrainCore` keeps each train's path and sends it to clients with its own packing, and the contract gains a fourth question, "how long is this piece?"; the lead position on the wire has one fixed form packed by the Train library (32-bit piece number, 32-bit whole millimetres, a facing bit); in Unreal the game module hands the track to `CrowTrain` through a per-world hook; the test track is a line of pieces kept in `CrowTrain`'s `CoreTests`. Right is positive and left negative for curvature and bank. The six items the user set for this topic are settled, and the topic was set to Done on 2026-12-12. The header in `CrowCore` is the Track and test oval chat's to write; the test track is the Train solver chat's. What is below is for other chats to answer, or is an idea not decided.*

- **A note for the Train solver. Suggestion (this chat), not decided:** a train asks once in each 60-a-second step, not in each substep, so the cost of asking through a contract stays too small to count. Left for that chat in its Open Items; remove this line once it answers.
- **Idea, not decided (the user, 2026-12-12):** ship something with the plugin so a buyer whose track is not numbered can still use Train. **Suggestion (this chat):** a small helper that keeps a list of the buyer's track pieces and uses each one's place in the list as its piece number; the contract and the shape of a position do not change.
- Where a vehicle's position point sits (middle or coupler face) is the Train solver's; the "on the switch" test depends on it.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.
