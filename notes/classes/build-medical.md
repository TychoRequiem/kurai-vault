---
date: 2026-12-20
tags: [build, kit, medical]
updated: 2026-12-20
---
# Build: Medical kit (2026-12-20)
Plan: [[plan-kit-medical]]. Shared helper: [[build-kit-shared]]. Module: `ServerScriptService.Kurai.Abilities.Medical` (~358 lines). Backup: `ServerStorage.KuraiCombatOld.Medical_placeholder_2026-12-20`. Compile-checked only, no playtest.

## What each part does in code
- **Mystic Palm**: picks a squadmate nearest the aim within reach (or self); channel = channelTime / speed, 4 pulses of heal (x power x jutsu mult, x1.25 self if Battle Healer). Stops on stun or leaving reach. Lingering: no channel, 5 ticks 1 s apart at 110% total. Area: every squadmate + self in radius 14.
- **Chakra Scalpel**: front enemy (Area: all enemies in radius). Guarded target also takes 30% chip hit (unblockable). Mods applied on landed hits.
- **Chakra Fist**: front enemy, posture 20, knockback 50 with Fling; Combat Medic scales off Strength.
- **Purify**: nearest squadmate or self; removes Bleed/Burn/PoisonProc/KuraiBleed/KuraiPoison and Kurai-marked Speed/Jump (not Stunned).
- **Revive**: knocked squadmate in reach; 2 s channel; clears Knocked, sets HP to MaxHealth x min(1, 0.4 x power).
- **Chakra Transfer**: moves min(60 x power, own chakra) to a squadmate; you lose what they actually gain; refunds if nothing moved or target is self.
- **Diagnose**: nearest enemy to aim in front (range 20); caster attr `KuraiDiagnose` = JSON {name, hp %, statuses, untilT}, cleared after 10 s.
- **Poison Mist**: aim clamped to 20 studs; `Hidden Mist.Mist` clone tracked with kind "mist" (max 1, replaces oldest); 1 s loop dots enemies in radius 12, stacks capped.
- **Rebirth**: heals self (x1.25 Battle Healer); pushes enemies in radius 14 (kb 20/0.25 s, 0 damage, posture 5).
- **Mods on attack hits**: Numbing slow, Severing attr `KuraiSeveredUntil`, Toxic poison (cap 3 PoisonMaster else 1), Drain self-heal 30%, Lingering extends slow/dot to 5 s. Area/Quick/Potent via S.powerMult/S.speedMult; Reach via Kit.mv range.
- **Safety**: all heals go through `healSafe` (squadmates/self only, not Knocked, finite Health and MaxHealth, Kit.heal clamps to MaxHealth). Revive sets HP with the same guards.
- **Passives**: Medical Knowledge (+10% received, +25% regen) and Battle Healer regen are in `_Kit`. Battle Healer self +25% is in the kit.

## Deviations from the plan
- No `M.hooks`: Poison Master resist needs a way to tag poison ticks (Kit.dot passes no packet fields), and Combat Medic posture regen is in CombatCore. Both left for the lead.
- Area's 0.7 is applied only via its `powerMult` (already in S.powerMult), not twice.
- Kit.dot still ticks after Purify: Purify removes the tag and stacks, not the running ticks.
- Chip uses `ctx.value("chipFrac", 0.3)`; `chipFrac` is not in ClassData yet.
- Chakra Fist and Scalpel: Strength scaling only for Combat Medic.

## Needs
- Revive: destroying `Effects.Knocked` is a guess. The real knock-clear path was not found; verify it in playtest.
- Lead: Severing consumer (M1 x0.75, speed x0.8) reads `KuraiSeveredUntil`; Combat Medic posture-regen hook; Poison Master resist.
- ClassData: add `chipFrac` 0.3 to Med_ChakraScalpel if you want it tunable.
- Playtest checklist in the plan still open.
