---
tags: [combat]
date: 2026-12-20
---
# Jutsu mouse position validated on the server

**Done in Studio 2026-12-20, not playtested.** Script: `ServerScriptService.Functions.GetMouseInfo` (comment `KuraiP0`). Every jutsu, summon and turret that reads `ServerFunctions.GetMouseInfo(player)` goes through it (about 50 callers), so no jutsu script was edited.

## What changed
- The client's reply is now type-checked: `Ray` origin and direction, target point and boolean. Non-finite numbers or wrong types are dropped.
- The camera ray origin must be within 150 studs of the caster's root part (max camera zoom is 128). If not, the ray starts at the caster and aims at the client's point (or straight ahead if that is bad too).
- The aim point and any raycast hit are clamped to **400 studs** from the caster's root part. A forged far-away position now lands at the 400 stud limit.
- `InvokeClient` is wrapped in `pcall`. A client that errors or leaves no longer breaks the jutsu script; it aims straight ahead.
- Returns nil values if the caster has no `HumanoidRootPart` (a jutsu fired while dead). `Lizard Turret` handles that.
- Bots (non-Player callers) are unchanged.

## Not done
- Each jutsu's own range limits (`rangeMax`, `maxrange`) are untouched. They now check an honest point, but the target is still the camera ray, not a line-of-sight check.
- The Aim packet's nil `maxrange`/`minrange` and the jutsu-core error handling (jutsu review items 2, 7) are open.
- Jutsus that never call `GetMouseInfo` (client-sent positions in their own remote) were not audited; see `archive/reviews/remote-audit.md`.

## Apply to
- Roadmap Phase 0 "Jutsu range uses the client's mouse position": ✅ (not playtested).
- `systems/jutsu` known issues: mark mouse validation fixed; note the 400 stud cap.
- Owner question: is 400 studs right as a global cap? Tailed Beast Bomb and Lightning Judgement may want longer. Raise `MAX_RANGE` at the top of `GetMouseInfo` if so.
- Playtest queue: "Cast a ranged jutsu at the horizon, at a far wall and at a nearby target: it fires and lands at most 400 studs away. Jutsus that aim by mouse (Lightning Judgement, Tailed Beast Bomb, Kunai Strike) still hit where you point. Lizard Turret still fires."
