---
tags: [combat]
date: 2026-12-20
---
# Fixes: katana sheath, campfire rest, combat tag drain (2026-12-20, unpublished)

## Katana sheath stayed on the back when equipped
- **Cause:** when you spawn, the Katana tool is given twice and the extra copy is thrown away. Its `Equip` script had already welded a second sheath and a hidden blade to the character, and nothing removed them. So there were two sheaths, and only the live tool's hilt hid on equip.
- **Fix (`KuraiSheathFix`):** in each `Equip` script with this pattern, the tool's sheath/blade is destroyed when the tool is destroyed, or when the tool has been out of the game for 1 s (a brief unparent doesn't count). Patched: `JutsuTools.Katana`, `ServerStorage.Katana`, `Tools.StaticTools.Weapons.Katana`, `Omoi Blade`, `Uchiha Sword`, `Masamune`, `Mortal Blades` (`.Equip`).
- **Playtested:** one sheath. Equip hides the hilt and shows the blade; unequip reverses it.
- A first try ("the newest copy replaces older sheaths") deleted the live tool's sheath, so it was replaced by the rule above.

## Campfire rest: animation only
- `ServerScriptService.QoL_Server`: no longer sets `Humanoid.Sit` (which sat or ragdolled the player). It only plays the looped rest animation. Rest still ends on jumping (Jump/Jumping/Freefall state), moving, moving more than 4 studs, damage, or combat.
- Not playtested at a campfire.

## IN COMBAT tag drains with the time left
- The visible tag is `StarterGui.Main.TOGHud.Status.Combat` (the old `Main.Combat` banner is disabled). The label's own text is now **black**, and a red copy on top (`Combat.Fill`) has a `UIGradient` "Drain".
- `TOGHud.Extras` (block `KuraiCombatDrain`) tweens the red part linearly from the time left down to 0. A refreshed tag fills back up. It follows whichever of `Combat` (90 s) / `Combat2` (30 s) expires last.
- `DamageService` stamps `Duration` + `Expires` (server time) attributes on `Combat` and `Combat2` where they're created.
- **Playtested:** a tag with 20 s left of 90 showed about 22% red, draining at 1/90 per second, with a black label and a red fill.

## Combat: only a timed parry stops a combo (owner request, combat patch round 5)
- `Config.stunParryOnly = true`: pressing F while hit-stunned (the `CanBlock`/`TrueBlock` windows) is a **parry attempt only**. If nothing is parried by the end of the parry window (`parryWindow`, default 0.2 s), the guard drops, and the missed-parry lockout (`parryLockout` 0.5 s) stops an immediate re-press while still stunned. Outside hit-stun, blocking is unchanged.
- `Config.comboStunBonus = 0.15`: non-final M1s stun 0.15 s longer (Fists 0.6 → 0.75 s, Katana 0.7 → 0.85 s). The `CanBlock` window grows with it.
- Code: `CombatCore.parryLockedOut` / `CombatCore.blockParried` helpers; `Moves.block` gets the `parryOnly` path; the `Moves.light` stun line.
- **Server-tested:** a free block holds; a block while stunned drops after the 0.2 s window; a re-press during the lockout is refused. **Not yet tested with a real attacker:** that a well-timed parry mid-combo still parries and stops the string (that code path itself is unchanged). Needs a 2-player or dummy playtest.

## Note
- The console shows "[Eclipse Agent] v4.3 Web Edition loaded". This isn't in any place script, so it's probably a Studio plugin. Worth the owner checking that they installed it.
