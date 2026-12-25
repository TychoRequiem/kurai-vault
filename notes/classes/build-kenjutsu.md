---
tags: [classes]
date: 2026-12-20
---
# Build: Kenjutsu kit (2026-12-20)
Plan: [[plan-kit-kenjutsu]]. `Abilities.Kenjutsu` replaced (589 lines, compiles; no playtest). Backup: `ServerStorage.KuraiCombatOld.Kenjutsu_placeholder_2026-12-20`.
## Code
- `execute`: needs a held Tool with `WeaponStats.has` (and no `KuraiDisarmed`), else `Kit.refund(0.5, 1s)`. Scaling: HeavyBlade=Strength, BladeDancer=Dexterity, else STR_WEAPONS table, else Dexterity. Runs `Kit.run`. Packet typee Sharp (Blunt for names containing "Rod").
- Shared: `setup` (S.onLanded: momentum count, Bleed `Kit.dot`, Infused `Kit.natureHit`, Disarm), `feint` (target guarding/parry window at end of startup: cancel, refund half, 1 s CD), `deliver` (Guard Break/Thrust posture x on guarding targets, Momentum, Double repeat 0.25 s later at x0.6), Flowing sets `KuraiFlowingUntil`.
- Actions: DrawCut (Kit.slide + stop at front), Thrust (inFront line), SpinSlash, Riposte (Taijutsu Counter pattern with Moves.block on the weapon name; counter anim KatanaCounter), Disarm (Effects.KuraiDisarmed + re-unequip watch, refresh only), BladeThrow (unequip, Handle clone projectile, flies back, re-equip; failsafe timer), BladeDance (blink behind up to 3 targets), Cleave (0.45 s wind-up, red ring, unblockable/unparryable), WireTrap (thin neon Part, max 2, Heartbeat segment check, `Kit.root` bind, snaps).
- Volley replaces any non-Riposte/Throw/Wire move with a 5-kunai fan (ServerStorage.Assets.Kunai MeshPart).
- Hooks: `damageMult` (+15% armed combat hits; resets Momentum of a hit Kenjutsu player), `postureMult` (+20% when Kenjutsu parrier holds weapon, source nil; HeavyBlade receiver blocking x0.75).
## Deviations
- Blade Throw hides the weapon by unequipping it (not transparency); wire is a Part not a Beam.
- Feint checks once at end of startup (`cancelWindow` unused). Blade Dance ignores walls (direct CFrame blink).
- Double/Volley `damageMult` assumed to be multiplied into `ctx.value("damage")`; code divides it back out for the first hit.
- Blade Dancer passive (30% faster hits after parry), Tool Master passive, Heavy Blade finisher guard-break: not wired.
## Needs
- Playtest checklist from the plan; confirm sword packet typee and `ctx.aim` presence; Moves.block weapon module name.
