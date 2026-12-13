---
type: open-items
status: claimed
stage: pre-production
solo-essential: true
tags: [gdd/production, gdd/open-items, gdd/ui, gdd/controls, gdd/accessibility]
created: 2026-12-09
---

# Accessibility, UI and controls – Open Items

Topic note: [[06-Production/Working Record/Topics/Accessibility, UI and controls|Accessibility, UI and controls]]. This is the short list of what is left for the topic. The wording and detail of undecided items stay in the Pending Decisions Log sections linked from the topic note. When an item is decided, write it to the design note and the Decision Log, then remove it here.

## Open now

*"Open now" was drafted in the 2026-12-09 restructure; the owning chat confirms it on its next claim.*

- Nothing decided yet in its chat. Everything in the scope above is open.
- Display units: gallons and pounds as the default display, to confirm.
- Focus model inputs and panel layouts.
- Screens handed on by other chats: memorial death tally, caboose desk, waybill and cupola, growth screens and the Wanted board, wear warnings and the early / middle / late label.

## Found by other chats

Problems other chats found in the notes this topic owns ([[00-Index/Conventions|Conventions]], rule 2). One dated line each: the note and heading, what is wrong, and which chat found it. The owning chat fixes or answers each one, then removes the line.

- 2026-12-09: Pending Decisions Log, "Handed on by the Freight cars chat (2026-12-06)", row "Memorial death tally (decided 2026-12-06)": marked decided, but it still holds where the tally sits on the memorial screen and how it reads. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-09: Pending Decisions Log, "Handed on by the Freight cars chat (2026-12-06)", row "Caboose desk, waybill and cupola screens (decided 2026-12-06, user's ideas)": marked decided, but it still holds the layout, the inputs and how the highlights look. Settle what is left or restate it as an open row, so the decided part can leave the log (Audit, W-01). Found by Vault organization.
- 2026-12-10: switch throwing. The user's leaning, said in the Track and test oval chat and **not decided**: a switch's throw animation should not play on the acting player's screen until the server confirms the throw. Networking, "Authority model" (decided 2026-11-29), says the opposite for actions in general: the animation plays at once, counts only when the server confirms, and reverses if refused. To settle with the user, with whoever keeps that Networking rule (Technical design; Multiplayer). The track data model does not depend on the answer. Found by the Track and test oval chat.
- 2026-12-11: the track build UI. The user called it "a separate chat" in the Track building and terrain chat; whether that is this topic or a new one is the user's to say. Decided there (Track, D1, "The track tool"; Decision Log, 2026-12-11) and needing inputs and screens from whoever takes it: two clicks to place with no button held; a target on every open track end; a ghost track; freehand and precision modes with their readouts and settable values; left or right set by where the player is looking (changed later the same day from a toggle), toggles for setting the radius in feet or in degrees of curve, for a locked radius in place of the minimum radius, and for parallel offset. The user's ideas, **not decided**: a hotkey to center the curve adjustment, and a button to change its step size. Found by the Track building and terrain chat.
- 2026-12-11: switch throwing. Three-way switches are in the game (the user's decision in the Track building and terrain chat; Decision Log; Track, D1), so a switch can have three settings to choose between, not only two; the track data stores the setting as a leg number. How a player picks among three, at the switch, from the cab and on the map, is yours. Found by the Track building and terrain chat.
- 2026-12-11: Braking, brake controls and hand brakes (D2's inputs). Decided by the user in the Operation and physics chat: a tender's hand brake is its own control, independent of the engine's Brakes slider; in prototype 1 switching focus to each car is left out, so a car's hand brake is set only by walking to the car and turning its brake wheel, from within interaction range (the player need not be on the car). The tender counts as a car: its wheel is at the front of the tender, a turn and a step or two from the footplate. Needed: an on-foot interaction for a brake wheel, used for the tender and the cars alike. Found by the Operation and physics chat.
- 2026-12-11: lever and wheel controls (D2). Decided by the user in the Operation and physics chat (Decision Log): levers move with a forward and back mouse motion and wheels turn with a left and right mouse motion, both activated by click-and-hold, with mouse sensitivity configurable for levers and wheels independently. **Wheel motion window** (the same evening): while the click is held, one full left or right motion moves a wheel at most 50 percentage points either way from where it was when the click began (from 0%: -50 to +50; from 25%: -25 to +75), within the control's range; the window slides only when the player lets go. A hand brake's rate in play comes from how fast the player turns its wheel (Braking). For this topic to write into its notes. Found by the Operation and physics chat.
- 2026-12-11: the pressure gauge (D2). Decided by the user in the Operation and physics chat (Decision Log; Firebox, steam and water, A2b): the gauge carries a mark at the minimum moving pressure, 30% of rated (*Eureka* 36 psi); it is a mark only, not a cut-off. Found by the Operation and physics chat.
- 2026-12-12: "Open now", Display units. **Decided by the user in the Technical design chat (Decision Log; Technical Design Document, "Units"):** the display is imperial or metric, chosen by a setting; the data files are metric and the UI converts. Which is the default (the gallons-and-pounds proposal) is still yours, D14. Found by the Technical design chat.

## Carried over from Start Here (2026-12-09)

Moved here unchanged when Start Here was cut down. It is history and is mostly decided; the Decision Log and the design notes are the authority. Nothing below needs action unless it is also listed under "Open now".

### From "Open items by branch"

**Selected for discussion (2026-12-06, fifth chat): Accessibility, UI and controls.** Game design (UX: what the player sees and touches). Holds cab controls and their keyboard, controller and Steam Deck layouts (every cab control also usable by direct grab, for VR later; brake sliders already decided in Operation and physics); the switch-throwing methods (cab, on foot, map click) and the switch heads-up (market gap #3); the occupancy indicator display at switches (gap #10); HUD presets and a minimal HUD, no information by color alone, colorblind palettes (gap #4); full rebinding; the in-world catalogue, shop and encyclopedia generated from game data (gap #1); the tutorial; payout display; customization screens (idea 12's stain and text slots, when Presentation and customization settles them); focus model inputs and panel layouts; display units (gallons and pounds as the default, to confirm); the memorial site screen (idea 13) and the car view's weight and volume readout. The input system, UI framework and rebinding code stay with Technical design; the difficulty presets stay with Difficulty dial and settings. Starts from the Accessibility, UI and controls row below, the Pending log (focus model inputs, display units, "Handed on by the Freight cars chat"), *Loading and Unloading – How It Plays* (Mechanics E2c), 06-Production/Prototype 1 Scope (cab controls needed for the first build) and the market gap list in *Brainstorm Record – Ideas Only*. Nothing decided yet.

### From the branch table, "Open items it inherits"

Row heading: **Accessibility, UI and controls ◀ SELECTED (2026-12-06, fifth chat)**

Game design (UX); input system and UI code stay with Technical design. Accessibility, UI-UX Design and Controls notes are blank templates. Controls: keyboard, controller and Steam Deck layouts, cab controls (brake sliders decided in Operation and physics), every cab control also usable by direct grab (for VR later), the switch-throwing methods. HUD presets and minimal HUD, no information by color alone, colorblind palettes, full rebinding, controller and Steam Deck readability; switch heads-up and map switching (gap #3); occupancy indicator display (gap #10); in-world catalogue, shop and encyclopedia generated from game data (gap #1); tutorial (from "Ideas, not scheduled"); payout display; customization screens; focus model inputs and panel layouts (Pending log); display units (gallons and pounds as the default display, to confirm; Pending log); Accessibility note (blank); Localization later. Roadmap order: starts during prototype 2; done before the demo
