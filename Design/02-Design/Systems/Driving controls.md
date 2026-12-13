---
type: system
status: draft
stage: prototype
solo-essential: true
tags: [gdd/design, gdd/system, gdd/mechanics]
created: 2026-12-09
---

# Driving controls

Listed in [[02-Design/Systems Index|Systems Index]]. Moved here from [[02-Design/Mechanics|Mechanics]] on 2026-12-09 (section A1), text unchanged; the headings keep their Mechanics letters, so a reference such as "Mechanics, A1" still leads here through the table in Mechanics. Sections marked **decided** are settled; *suggestion*, *option*, *candidate* or *research* are not.

## A1. Driving controls
- **Controls:** regulator, reverser, brake.
- **Regulator and reverser (decided 2026-12-03; force model for playtesting):** the **regulator** sets the steam pressure reaching the cylinders; the **reverser** sets direction and **cutoff** (how much of each piston stroke takes steam). **Cutoff matters:** it shapes the engine's force and its live steam demand (full gear for starting, notching up at speed; running out of steam comes from demand against the boiler). Reverser braking stays as decided (A1b).
  - **Difficulty:** on **cozy** the reverser feels like a direction control only (cutoff handled automatically). A **cutoff assist** helps players learn how the two levers interact (setting is a slider or toggle like the other assists).
  - **What the player sees (decided 2026-12-03):** the reverser reads **0–100% in each direction** (center = 0) and moves smoothly in **1% steps** on every engine; no notches and no separate screw reverser. The **regulator** works the same way: 0–100% in 1% steps. Underneath, the lever maps linearly to the engine's real cutoff: 100% shown = that engine's full-gear cutoff (about 75–85%), 50% shown = half of it.
  - **Principle (decided 2026-12-03):** player-facing controls are a **simplified view of the detailed model underneath**, aimed at the typical player. Advanced options that expose more of the real behavior (e.g. notched Johnson-bar quadrants) can come later for players who want the challenge.
  - **Operation and the pace model:** an abstraction on top of the pace model, not a rewrite of it: good operation (sensible cutoff and regulator for the speed and load) gives up to about **+10% fuel and water life**, poor operation up to about **−10%**. The firebox's condition scales the effect toward the penalty side within these limits (C1, fire-side scaling, decided 2026-12-06). **Judged by steam per horsepower-hour** (playtest default): averaging near Cole's 27 lb earns the +10%, mostly full gear (about 45–53 lb) the −10%, in between scaled.
  - **Force model (decided 2026-12-03, values for playtesting; Scripts/cutoff.py):**
    1. **Lever → cutoff:** cutoff = lever % × the engine's **full-gear cutoff**: **85% for every engine** (decided 2026-12-05; was an 80% placeholder; *Railway Mechanical Engineer* 1923 lists 85% for a Walschaert-gear engine and describes the usual tractive-effort formula as for about 90%; no per-engine figures found; Working Record/Sources/cutoff_and_steam_rate_sources.md).
    2. **Push from cutoff** (share of full-gear push; steam expanding after cutoff): lever 10% 34%, 20% 53%, 30% 68%, 40% 78%, 50% 87%, 60% 93%, 70% 97%, 80% 99%, 100% 100% (curve c × (1 + ln(1/c)), normalized to full gear).
    3. **Regulator** scales steam-chest pressure, and with it the push, in proportion (half open, half the push).
    4. **Speed:** push never exceeds rated tractive effort × **Cole's speed factor** (Engine Data), the same curve as before.
    5. **Steam use** = indicated horsepower × steam per horsepower-hour: **27 lb** (Cole) up to about 25–30% lever, rising with later cutoff (about 35 lb at 50%, 44 lb at 75%, 55 lb at 100% with the 85% full-gear cutoff). **Checked against period tests (2026-12-05):** the 27 lb floor matches the Illinois 1909 Baldwin 2-8-0 tests' minimum (27.2); the mid-range sits inside their 27–35 lb spread; beyond 56% cutoff there is no test data (theory only, used briefly when starting). **Compound (K-27, checked 2026-12-04, Scripts/k27_check.py):** the same model, with steam use × its recorded water economy factor **0.87**. Result: about 5% less pull than its 1907–09 simple rebuild at every speed (25,703 against 27,022 lbf; adhesion-limited at 25,000 lb when starting), the same practical, integrity and top speeds (same stroke and drivers), about 15% more sustained horsepower from the same boiler (1,120 against 970 hp), and the edge shows where the boiler limits, e.g. its yardstick train (253 t) holds 16.5 mph on 2% against 15.0 without the factor. Nothing in the model breaks for a compound.
    6. **Running out of steam:** when steam use exceeds the boiler's Cole output, boiler pressure falls and the push falls with it.
    - **Property:** at full gear and a wide-open regulator the push equals today's tractive effort, and a perfectly driven engine performs exactly like the hauling benchmarks and speeds; poor driving only gets less from the same engine. Example (C-19, 153 t, 1% grade): notched up to 25% it holds 25 mph on just under its full boiler output; left in full gear it needs nearly twice the steam and sags to about 17–18 mph.
- **Multiple engines in one train (decided 2026-11-29):** a toggle switches between **independent control** and **linked control** of the regulator, reverser and brakes.
  - **Double-heading and helpers (decided 2026-12-03):** **only the controls link.** Each engine keeps its own fire, water and boiler, and the player walks between engines to fire them (the long top-up intervals leave room for it; no automatic firing of the second engine, so driving does not become a click-fest). In co-op a second player can fire the other engine.
  - **Linked control** sets the **same lever percentage** (regulator and reverser) on every linked engine and is only possible while the engines are **coupled into the same train**. **Direction follows the train:** an engine facing the other way gets its reverser set to the matching opposite side (lead engine forward 100% → backward-facing engine reverse 100%), so linked engines always push the same way. **Unlinked**, each reverser is independent and engines can fight each other. **Brakes (2026-12-04):** each engine's own brake slider links with the others; the Air Brake works through the shared pipe on every engine whether linked or not (A1b, brake controls).
  - **Helpers can be anywhere in the train** (front, middle or rear, linked or independent); the per-car physics decides how well it works (load sharing, coupler strain and break-in-two, buckling when pushing on curves, slips and steam per engine).
  - **Mixing engine types is allowed** (e.g. a strong geared engine helping a rod engine up a steep grade), with a **warning**: on linking engines whose practical speeds differ, the game explains that the slower engine may be overdriven and wear fast, and a cue shows when any linked engine nears its practical speed. Presentation belongs to the UI work.
- **Two ways to operate:**
  - Manipulate the knobs and levers inside the model of the train.
  - Press a key to enter the vehicle and drive with keys.
- **Each player drives one train at a time.** There are no routes.
- **Co-op:** each player can drive their own train. While a player is in control of an engine (having "entered" it), other players can't manipulate its controls from their character view. They can still **fire the engine** and operate the **handbrakes on the rolling stock** (decided 2026-11-29; matches Multiplayer and Social Design).
- **Status:** partly decided
