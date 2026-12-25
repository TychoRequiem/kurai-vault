---
tags: [classes]
date: 2026-12-20
---
# Build: shared class-kit foundation (2026-12-20) - `_Kit` + lead changes
Plan: [[plan-kit-shared]]. No playtest done (Edit-mode compile + pure checks only; Edit `require` cache is stale, so hook/Jutsu changes are untested live).

## `ServerScriptService.Kurai.Abilities._Kit` (ModuleScript, 46 exports, no `execute`)
Built as planned: classOf, subOf, passive, gate, mv, modsMult, newState, run, fx, burst, ring, asset, anim, alive, enemies, allies, front, inFront, nearestToAim, lock, push, slide, stunned, teleport, stun, root, slow, inParryWindow, isGuarding, hit, dot, startup, chakra, addChakra, refund, heal, fan, projectile, natureOf, natureHit, track, count, oldest, cleanup.
Deviations / details:
- `Kit.front` uses enemies only (Taijutsu's used everyone). `newState` also sets `S.dmg = ctx.value("damage",0)` (static, no Absorb).
- `Kit.startup` returns the wait time; Flowing skip uses `workspace:GetServerTimeNow()`.
- `Kit.heal`: no HealParticle asset exists, uses `Poof` burst. Returns healed amount (0 = refused).
- `Kit.addChakra` NPC clamp: tries `Chakra.MaxValue`, else current value (no gain above current).
- `Kit.hit` extra: `S.crush`, `o.noCallback` (dot uses it), `o.element` default "None", `boosttai` only for element "Tai".
- `Kit.projectile` returns `{part, dead, stop()}`; no wall raycast.
- Added: `Kit.setBreakHandler(player, fn)` (server side of GenjutsuBreak; fn(player, ...) called when the client fires), `Kit.breakHandlers`.
- Added: regen loop in `_Kit` (1 s tick): Medical `hpRegenBonus` x (MaxHealth/65, /400 if Hunger<=0.4); BattleHealer adds `combatRegenRate` while `PlayerData.InCombat`. Legacy regen is client-side (MiscHandler), tick assumed 1 s - tune if off. Skips `NoRegen`/`Knocked`.
- Kit is required early via `CastingService.init` (starts regen + remote hookup).

## Shared-script changes (backups `ServerStorage.KuraiCombatOld.<Name>_preKits_2026-12-20`; all marked `KuraiClasses 2026-12-20 kits`)
- **S1/S2 `Services.CombatCore`** (L27-60 `kuraiHook`): loads `.hooks` from Taijutsu, Kenjutsu, Ninjutsu, Genjutsu, Medical, Fuinjutsu (pcall each); numbers multiply, `true` wins, nil skipped. Taijutsu result unchanged. New hook `damageMult(attacker, victim, packet)` multiplies `res.damageMult` in `onHit` (right after friendly-fire line, ~L70). Parry posture hook now also gets the parrier as 5th arg: `postureMult(nil, attacker, packet, parrier)` (source stays nil, Taijutsu unchanged).
- **S3 `Kurai.CastingService` `onAbility`**: before the cooldown check, `executor.recast(player, slot, aim, build)` returning `true` = free recast (no chakra/cooldown, exits cast mode). Recast errors are warned, cast continues.
- **S4 `Abilities.Jutsu`** (end of file): `Jutsu.addDefence`, `Jutsu.classDefence(ctx, natureId, D)`; D = `{kind="wall"|"dome", visual, cf, size?, radius, hp, duration, crumble?}`; returns the defence record. Jutsu projectiles then hit/damage it.
- **S5**: created RemoteEvent `ReplicatedStorage.Kurai.Remotes.GenjutsuBreak` (server listener in `_Kit`).
- **S6 `Kurai.StatsService`**: `jutsuCostMult` x(1 - Ninjutsu `jutsuChakraReduction`); new `classCostMult(player, action)` (Fuinjutsu `sealChakraReduction` for Fuinjutsu actions), applied in `CastingService.onAbility` (new `statCall2`). Regen: see `_Kit` above.

## Skipped (Fable / UI)
- LocalScript `StarterPlayer.StarterPlayerScripts.KuraiGenjutsuClient` (X key -> fires GenjutsuBreak; Camera-parented Blur/ColorCorrection effects).
- S7: Diagnose readout (`KuraiDiagnose`), Ward/Sensor alert (`KuraiWardAlert`), Blackout vision circle, Mind's Eye marker, Seal Script seeing Hidden seals.
- Not done: Ninjutsu `firstSignFree` (sign delay), not listed in the shared plan.
