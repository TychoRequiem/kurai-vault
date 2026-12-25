---
tags: [classes]
date: 2026-12-20
---
# Class UI build (2026-12-20): StarterGui.KuraiClassUI

All class UI lives in one ScreenGui. Nothing else was edited (no Lighting, no other scripts).

## What's built (paths)
- `StarterGui.KuraiClassUI` (ScreenGui: ResetOnSpawn false, IgnoreGuiInset true, DisplayOrder 6). Attributes: `SequenceY` (0.56, height of the casting row), `MenuKey` ("K").
- `KuraiClassUI.View` (ModuleScript): builds and updates everything at runtime, presentation only. Uses `ReplicatedStorage.TOGStyle` for textures (falls back to plain colours if missing).
- `KuraiClassUI.Controller` (LocalScript): wires the contract to View, owns input and state.
- `KuraiClassUI.LearnedSound` (Sound, **empty SoundId**): plays on a learned moment once the owner puts a soft sound in it.
- Runtime children created by View: `Sequence`, `Cooldowns`, `JutsuCooldowns`, `Thought`, `Training`. They do not exist in Edit.

## The switch
Controller does nothing (builds no UI) unless `ReplicatedStorage.KuraiFlags.ClassesEnabled` is true or `RunService:IsStudio()`. It watches the flag, so turning it on or off live works. Everything outside its own ScreenGui is reached with timeouts and `ChildAdded`, so missing pieces never error.

## How each piece reads the contract
1. **Casting sequence (centre, caster only)**: `ClientSignals.SequenceChanged(active, kind, keys)`. One tile per element of `keys` ("61" shows as one wider tile `6 1`), small diamonds between parts, gold tile for `kind == "class"` (G/V/C). Empty and active shows a pulsing diamond only. Never lists abilities.
   `ClientSignals.CastResult(ok, reason)`: gold lift and fade on success, red shake on failure or wrong sign. Reason codes are turned into short lines under the row (`chakra` "Not enough chakra", `cooldown` "Not ready yet", `sealed`, `incomplete`, `not built`); `wrong`, `busy`, `too fast` and similar show no text. Unknown codes show as sent.
2. **Cooldowns (bottom left)**: every player attribute starting `KuraiCD_` (via `AttributeChanged`, no fixed key list) with `KuraiCDLen_<same key>`, on `workspace:GetServerTimeNow()`. G/V/C (and any other short key) are square tiles in a row that drain and vanish with a small gold flash. Keys `Jutsu_<identity>` are slim bars stacked above the tiles, labelled with the identity words only ("Fire Ball Large"; number-only tokens are dropped). Missing length falls back to the time left when first seen. Setting the attribute to nil or a past time clears it.
3. **Learned moment (lower middle)**: `ClientSignals.Learned(partId, source)`. One italic line that fades in and out, plus an attribution line when `source.who` exists. Name comes from ClassData (Parts, Subclasses, Classes, utilities, Jutsu forms). If `source` is nil it uses the part's `unlock.source`. Wording by `source.kind`: teacher, scroll, insight, exam, lesson, default. A content agent can pass `source.line = "... {name} ..."` for custom words. Lines queue, no popups.
4. **Training screen (the builder)**: opens with K, closes with K, Esc or the "Rise" button.
   - Opens only when: not in combat (`Character.Effects.Combat` / `Combat2` absent), not in casting mode, and player attribute `KuraiCanTrain` is true. If the attribute does not exist: allowed in Studio; in a live server it follows `canEdit` from `GetClassInfo`.
   - Closes by itself when combat starts, `KuraiCanTrain` turns false, casting starts, or the character dies or respawns.
   - `Remotes.GetClassInfo` is called on each open (5 s timeout). A player with no class and no parts gets nothing at all: no window, no hint. Pressing K away from a training place shows one thought line ("I cannot settle my mind here...") only for players who have a class or parts.
   - Shows class, subclass, rank, class passive, utility (if learned), three slots G/V/C, and the owned parts split into Actions (pick one) and Modifiers (up to `Rules.maxModifiers.base`, or `maxModifiers` if the server adds it to the info). Jutsu parts (`values.jutsuSlot`) and parts of another class are left out because the server refuses them.
   - Clashing or over-limit modifiers are greyed with the reason. Each slot and the summary show combined base chakra (`chakra` summed) and cooldown (`cooldown` + `cooldownAdd`).
   - "Practise" calls `Remotes.SetBuild(slot, actionId, modIds)` (8 s timeout). "Set aside" sends a nil action to clear the slot. Server reasons are shown in in-world words (`incompatible` "Those do not fit together.", `already equipped`, `too many modifiers`, `not learned`, `wrong class`, `in combat`, `not at a training place`); unknown reasons show as sent.
   - Weapon and fighting style: a "coming soon" card only.
   - Look: TOG window (dark, cube and line textures) with scroll rollers on both ends, Balthazar headings, dim backdrop, modal so the mouse is free.

## Screen sizes
Each root has a UIScale from the viewport (HUD parts 0.7 to 1.15, window always fits). Cooldowns move above the hotbar, then turn into a column, then go above the TOG HUD as the screen narrows. The casting row moves up on short screens so it never meets the learned line.

## What was checked (no playtest used)
- Edit captures with mock data at 1425x804: casting row, cooldown tiles and jutsu bars, learned line, training screen. No overlap with the TOG health HUD, hotbar, FPS label or Squad panel. Mocks removed, `ShowDevelopmentGui` back off.
- View exercised in Edit with animations on (sequence changes, wrong sign, cast results, cooldown finish, thought queue, viewport sizes 1920x1080 down to 640x360): no errors.
- Controller run in Edit against a mocked player, mocked remotes and copies of the signals, with the real ClassData: cooldown attributes, jutsu bars, sequence and results, learned line, K gating, empty player sees nothing, pick parts, save ok, save refused, save erroring, auto close on `KuraiCanTrain = false`, hint, reopen, Esc. All passed.

## Still needs a real playtest
- The Controller has never run in a real client. First thing to confirm: no errors in the client output on join.
- K and the mouse: that the cursor is free while the window is open with shift lock or first person, and that K does not clash with anything else in play.
- Order and timing of `SequenceChanged` and `CastResult` as KuraiCasting really fires them (the flash and shake are tolerant of either order, but only tested with mocks).
- Cooldown tiles against real server attributes, and the per-jutsu key format once it exists.
- The look in motion: fades, the learned line over bright scenery, text sizes on a small laptop screen.
- Touch and gamepad: there is no button to open the training screen without a keyboard yet.

## Needs from others
- Owner: a soft sound id for `KuraiClassUI.LearnedSound` (optional). None was guessed.
- Framework: nothing blocking. Optional: add `maxModifiers` to the `GetClassInfo` result so the talent limit (4) shows; today the UI shows the base limit and the server would still accept more.
- Content agents: `Learned` sources with `kind` and `who` (or a custom `line`) give the best wording.
