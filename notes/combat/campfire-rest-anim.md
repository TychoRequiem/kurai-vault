---
tags: [combat]
date: 2026-12-20
---
# Campfire rest animation (2026-12-20)

The owner asked for an animation while resting at a campfire. Before, resting only set `Humanoid.Sit`, so the player got Roblox's default sit pose.

Change (`ServerScriptService.QoL_Server`, `KuraiQoL 2026-12-20`): resting now plays `ReplicatedStorage.DefaultAnims.Sit` (falls back to `SageMeditate`), looped, Action priority, fading in and out over 0.3 s. It stops whenever resting stops (jump, move, damage, combat, full stop). It's the game's own existing animation, no new one. `DefaultAnims.Sit` wasn't used anywhere before, so its exact look is unverified. If it looks wrong, switch to `SageMeditate` (cross-legged meditation).

Playtest: "press E at a campfire → sitting animation plays while healing; jumping/moving stops it cleanly".
