---
type: design
status: draft
stage: pre-production
solo-essential: false
tags: [gdd/design, gdd/multiplayer]
created: 2026-11-26
---

# Multiplayer and Social Design

## Mode
- [x] Single player: **can pause** (decided 2026-12-06, user). **Runs a local server**, set to single player, that a **setting toggle** turns into a multiplayer server without restarting (decided 2026-12-06, user's idea; see Networking, Topology).
- [x] Co-op (online), **in the first release** (**required for 1.0**, decided 2026-12-04)
- [ ] Competitive
- [ ] Asynchronous / shared world
- [ ] Persistent world / MMO-lite

## Hosting
**Servers are hosted by players.** **Maximum 16 players.** They are **dedicated servers** that players run themselves, Minecraft-style, from day 1 (decided 2026-12-04; see Networking, Topology).

- **Track belongs to the world** (decided 2026-11-29): once laid, any player can modify it, unless the multiplayer settings say otherwise.
- **Host permissions** (decided 2026-11-29): when setting up a multiplayer game, the host can create **permission sets**, e.g. enabling or disabling placing and removing track, buying and selling rolling stock, and whether other players can use stock they don't own.

If a console release happens, the game should be **cross-platform** (further down the road).

**Lag and physics (decided 2026-12-05, Operation and physics chat):** the physics runs on a **fixed clock** (fixed-size steps of game time, not tied to how fast frames render), so a frame hitch catches up with normal-sized steps instead of one giant step; and **the host alone decides derailments** (and other physics checks) and tells every player, so a player's lag can delay seeing a derailment but cannot cause or cancel one. **Reminder:** stretching the wheel-climb 50 ms hold to each player's network round-trip time was considered and turned down: it would give laggy players more forgiving physics than others, could be exploited with a deliberately slow connection, and would make derailments feel random as ping changes. The 50 ms is measured in game time, so it already covers a dropped frame whatever the connection.

## What carries between games
| Carries over (player profile) | Stays with the game |
|---|---|
| **Unlocks** (the right to buy engines and rolling stock) | Trains, rolling stock, cash |

A player shouldn't have to re-unlock the ability to buy everything each time they join a new game.

## Player profiles
- At minimum **stored locally**.
- **Protected**, but without heavy validation. If someone finds a way to unlock everything (console commands, etc.), that's acceptable; a creative mode allows it anyway.

## Driving in co-op
Each player can drive their own train. While a player has **entered** an engine (playing from the train's view rather than the character's), other players can't use its on-board controls (regulator, reverser, brake); they can still **fire the engine** and work the **hand brakes** on the cars (decided 2026-11-29).

## Ownership (decided 2026-11-29)
- **The buyer owns a purchase:** bought with a player's money, the player owns it; bought with company money, the company owns it.
- **Resale money goes back to the account that paid**, so no one can enrich themselves with someone else's purchases.
- **Free use:** engines and cars that no one has entered can be used by anyone: driven, coupled, uncoupled and moved. This also stops anyone blocking a track with a parked car. Host permissions can restrict this.
- **Deliveries pay the player who delivers.** To revisit once companies are fleshed out.
- **Lending is informal:** an owner can simply let another player take an engine and cars. Only ownership is tracked.
- **When a player leaves,** only their character leaves; their stock stays where it is. A train they were driving keeps running as a **ghost train** (see "Joining and leaving").
- **Showing ownership:** a small plate on the engine or car, or a label when looking at it: "[Stock name] / Owner: [Player name]".

## Joining and leaving (decided 2026-12-06, user)
- **New players** joining a game for the first time get the same start as a new game: **a free starter engine (pick one of the four) and $2,000** (see Progression and Economy).
- **Dropping out while driving:** the train **keeps running** on whatever settings it had, as a **ghost train**, until someone takes it over. (It no longer counts as entered, so the free-use rule lets anyone climb in.) What it shows, and what happens when its driver comes back, are open (Pending log, "Multiplayer").
- **Open:** what a returning player gets back and where they appear; whether a dedicated server keeps the world running while nobody is on.

## Fast travel: caboose bunks (decided 2026-12-06, user's ideas)
- Bunks are a fast-travel point to a friend's train (Freight cars chat, 2026-12-06), and **only a caboose has them**: a train without a caboose has **no caboose features**, apart from those already placed elsewhere (the waybill copy in the engine cab).
- **The owner can turn fast travel to their caboose on or off.**
- **No cooldown.**
- **If the owner is in a company, only members of that company can travel to it** (stops low-effort sabotage).
- Open: the rule when the owner is in no company, and who sets the toggle on a company-owned caboose (Pending log).

## Switches (decided 2026-12-06, user)
- **Anyone can throw a switch.**
- **A switch with a moving train on it does not move** (matches Networking's client pre-check, which refuses a throw with a train on the switch).
- Open: how two players throwing the same switch at once is settled; whether a parked train on the points blocks a throw too (Pending log).

## Companies
- A way for players to **pool their money**. No stock market.
- **Founding (decided 2026-11-29):** anyone can found a company at any time, free.
- **Membership:** **opt-in, by invite**; **one company per player at a time**; no size limit beyond the server's player limit (unless the host sets one).
- **Roles (decided 2026-11-29):** **founder** (everything), **officer** (spend company money, buy and sell company stock, invite), **member** (use stock, contribute). The founder picks the officers.
- **Payout share (decided 2026-11-29):** **set by the company**; joining means agreeing to share that much of every delivery payout. A $100 delivery at a 20% share pays $80 to the player and $20 to the company. Fractions round **up for the player, down for the company** ($15 at 50%: $8 and $7).
  - The payout display **shows both parts in different colors**, like split damage numbers in an RPG, so players see why they got less than expected.
- **No withdrawals** while a member. Company money only goes to company purchases.
- **Stakes and leaving (decided 2026-11-29):** each member's **stake** grows with their company cut of every delivery; shares are stakes ÷ total stakes. **Whenever a member leaves, the company settles up:** its **cash** balance is paid out by share (stock stays with the company), the leaver takes theirs, and each remaining member chooses how much to **put back**. What they put back becomes their new stake (keep it all → 0% share). No one gains from another member leaving, and no one is penalized for leaving money in.
  - **Offline members:** their payout **stays in the company by default**. If the company dissolves while they're offline, they receive their payout the next time they log in.
  - **Rounding:** payouts **round down to whole dollars**, so the total never exceeds the balance; the leftover fractions disappear (at most about $15 in a 16-member company), the cost of doing business.
  - **Leaving and rejoining** to cash out is possible; the invite requirement covers it. Host settings can **disallow rejoining the same company** or set a **rejoin cooldown** (default 15 minutes).
  - **If the founder leaves, the company dissolves.**
- **Dissolving (decided 2026-11-29):** company stock goes on the shop's **used stock tab**, where any player can buy it at resale value (unlocks apply). Stock not bought within **one in-game season (15 minutes)** becomes **abandoned and ownerless**: anyone can use it, no one can sell it. Remaining cash is split among the last members by contribution share. **Single player:** the player simply takes ownership of the company's stock.
- **Branding:** company **name, colors and logo**.
- **Ownership plate:** shows the owner and the **purchase date** on the in-game calendar (see Mechanics).
- **Single player:** companies are optional and just offer custom branding.
- **Host permissions:** enable or disable companies; how many companies; whether joining a company is **mandatory** (creating one if needed); whether companies can be left; whether they can be dissolved; maximum players per company; whether players can rejoin the same company, and a rejoin cooldown (default 15 minutes).

## Sharing
A higher-level player can share engines and cars with a player who hasn't unlocked them yet. Unlocks only affect buying, not use. Borrowed trains and rolling stock can't be sold by the borrower.

## Modding
The game should be **mod friendly**: players can add their own **engines**, **rolling stock**, and **gameplay features/systems**.

## Open questions
| Question | Status |
|---|---|
| Does a dedicated server keep the world running (trains, industries, calendar) while nobody is on? | Open (user unsure, 2026-12-06) |
| Returning players: what they get back, and where they appear | Open |
| Ghost trains: how they're shown; what happens when the driver reconnects | Open |
| Sharing pay and XP when more than one player works a train (proximity-based profit sharing, user's idea) | Open: to look at |
| Caboose bunks when the owner is in no company; the toggle on company-owned cabooses | Open |
| Switch races: two players throwing the same switch at once; parked trains on the points | Open |
| Host permission list (draft in the Pending log); which settings change mid-game | Open |
| Text and voice chat, and moderation | Open |
| Industry points without losing the remainder when players join or leave (user: scale instead of reset) | Open |
| Calendar tied to the host rather than the highest level on the server (user leaning) | Open |
| Local profiles: trust on player-run servers (user: may need rethinking) | Open |

Details: Pending Decisions Log, "Multiplayer".

Related: [[Game Projects/Railroad Game/02-Design/Progression and Economy|Progression and Economy]], [[Game Projects/Railroad Game/05-Technical/Networking|Networking]]

## Shared industry progress (cross-reference, added 2026-12-03)
Decided in [[Game Projects/Railroad Game/02-Design/Mechanics|Mechanics]] (E2b) and [[Game Projects/Railroad Game/02-Design/Progression and Economy|Progression and Economy]]; repeated here because it is shared by everyone in a session:
- **Platform crane tiers are global:** one industry level for every industry on the map, earned with industry points (1 per unit delivered). In multiplayer, 1 industry point is earned per N individual points (N = players in the game); when a player joins or leaves, the remainder is lost and the count restarts.
- **Steam is unlocked for everyone** when the first unit of Coal is produced by any player (decided 2026-12-02). After that, Coal delivered to any industry speeds up its cranes or its pump.
- **Oil-rack spouts follow the crane tiers** (2 / 2 / 3 / 4), so a group can reach oil before all four spouts are open.

