---
date: 2026-12-20
tags: [build, class-kit, ninjutsu]
updated: 2026-12-20
---
# Build: Ninjutsu class kit (2026-12-20)
Plan: [[plan-kit-ninjutsu]] · shared: [[build-kit-shared]]. Edit-mode compile check only, no playtest.

## Code: `ServerScriptService.Kurai.Abilities.Ninjutsu` (ModuleScript, ~171 lines, header `-- KuraiClasses 2026-12-20: Ninjutsu kit`)
- `Nin_BodyFlicker`: DashW anim; startup `(0.1 + 0.15 if Heavy) / speed`; aim dir (`ctx.aim`); `Kit.teleport` distance `25 x power`; smoke puffs at both ends; ring at start (nature colour if Infused); Infused hits enemies within 6 x size with `Kit.natureHit`.
- `Nin_ChakraPulse`: LightningStomp (fallback Smash), `Kit.lock` 0.4, startup `0.2 / speed`; ring radius `12 x size`; `Kit.hit` damage `12 x power` (posture same), stun 0.5, horizontal push `25/0.25`; Infused adds `Kit.natureHit`.
- `Nin_ChakraShield`: startup `0.15 / speed` (my choice, plan gives none); FourSymbolsSeal (fallback KatanaBlock); neon part 8 x size x 7 x 1, 4 studs ahead, followed by Heartbeat, tracked for duration. Soak: `HealthChanged` gives back up to `min(drop, left, hpAtCast - hp)`, pool = `absorb x power`. Break or timeout = fade, BlockBreak fx, Infused nature hit around it. If `Jutsu.classDefence` exists it also registers the wall (lazy pcall require).
- `M.execute(ctx)`: dispatches via `A[actionId]`, unknown ids (incl. jutsu-slot ids) warn and return; `Kit.run(A, ctx, {tag="nin", jutsu=true})`.
- Modifiers are read via `ctx.modsHave` / `Kit.mv` / S.powerMult, speedMult, sizeMult (Quick, Heavy, Wide, Infused).
- No `M.hooks`, no `recast` (plan has no class-kit passives).

## Deviations / interpretations
- Infused Pulse: `Kit.hit` for damage and push, then `Kit.natureHit` extra on the same target (natureHit has no knockback).
- Shield width is 8 x size; height stays 7 (plan says "width x size").
- Shield soak pool and Jutsu wall pool are separate (wall absorbs jutsu, soak absorbs direct damage).
- `JutsuFlip` cast anim from the placeholder was dropped (plan does not list one).
- Shield infused burst happens on break and on timeout.

## Needs / not verified
- Edit `require` cache is stale: hook-free kit untested live; Jutsu.classDefence path untested.
- Backup: `ServerStorage.KuraiCombatOld.Ninjutsu_placeholder_2026-12-20` (ModuleScript clone).
- Playtest checklist: see plan (Flicker wall stop, Heavy ~35 studs, Pulse+Wide, Pulse+Infused burn, Shield soak).
- No `_Kit` or ClassData changes needed.
