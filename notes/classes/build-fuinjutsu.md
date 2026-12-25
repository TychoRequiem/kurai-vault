---
tags: [classes]
date: 2026-12-20
---
# Build: Fuinjutsu kit (2026-12-20)
Plan: [[plan-kit-fuinjutsu]]. `Abilities.Fuinjutsu` (696 lines, compile-checked, NOT playtested). Backup: `ServerStorage.KuraiCombatOld.Fuinjutsu_placeholder_2026-12-20`.

## Parts (all via `Kit.run`, jutsu damage scaling)
- **Seal Tag**: own `throw` loop (raycast + enemy check, tag asset). Enemy -> tag follows it, blast after 1.5 s (x0.6 Tag Specialist). Surface/ground -> tracked "tag" mine (arm 0.5 s, trigger 4 studs, 0.1 s loop), 30 s life. Delayed -> fuse 2 s instead of mine.
- **Binding / Chakra / Lock Seal**: fast tag shot; first enemy hit gets root (cap 2.5 s) / `ChakraSealed` (cap 4 s, no re-apply while active, Seal Master drains 40 chakra) / Lock (latest-started `KuraiCD_*` key except gap key `Jutsu`, `CastingService.startCooldown`, never shortens; NPC = root 0.5 s; cap 12 s). Delayed = 2 s ground trap at aim (kinds bind/other).
- **Storage Seal**: first backpack Tool with `WeaponStats.has` -> EquipTool + Poof; none -> refund.
- **Ward**: gold ring, 40 s, 0.25 s scan, alert = player attr `KuraiWardAlert` JSON {dx,dz,dist,t} + `Tap` sound (5 s per intruder). Sensor widens to 40 and also alerts from tags.
- **Release**: nearest non-ally class object within 15 of aim -> destroy (+defence hp=0); else clears own ChakraSealed/KuraiGenjutsu/Kurai-marked Speed/Jump; nothing -> refund.
- **Tag Barrage**: 5 tags `Kit.fan`, burst on contact/end (Delayed: stick + fuse on surfaces).
- **Barrier**: wall 16x12x1.5 facing you, or Area = 12 panel dome; ForceField, collides; HP x pm (+50% Barrier Master); registered through `Jutsu.classDefence` (pcall) so jutsu hit it; 0.25 s monitor syncs HP attr / destroys.
- Modifiers: Area (radius 10, x0.8) / Chain (20, x0.7) / Lasting / Hidden (`hide`) / Quick (windup x0.5, pm 0.8) / Potent via `S.pm`. Absorb/Reflect = warn once, no effect.
- Caps tag 5 (+3), ward 2, bind 2, barrier 1, other 1; oldest evicted; life <= 90; loops destroy on caster death or class change; Kit cleans on death/leave.

## Deviations
- Area/Chain powerMult NOT folded into `S.pm` (else first target also x0.7); applied only to area/chain victims.
- Seal Script chakra -15% is S6 (StatsService), so no refund hack. Lock cap 12 s (mine). No Chain Bind beams. Dome is 12 panels (hollow), not a sphere.
- No `recast` (plan: auto trigger); S3 now exists if re-press detonation wanted. `M.hooks = {}` (no hook needed).
## Needs
Client: show `KuraiWardAlert`, Seal Script sees Hidden (S7). Verify `Jutsu.classDefence` accepts a Model/Part visual and `CombatCore.addTimed` ChakraSealed blocks casting. Playtest checklist in plan.
