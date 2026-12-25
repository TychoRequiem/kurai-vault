---
tags: [combat]
date: 2026-12-20
---
# Bounty: leaving in combat no longer pays the target

**Done in Studio 2026-12-20, not playtested.** Script: `ServerScriptService.PlayerInteraction.BingoBook.BingoDataHandler`, assassination mission watcher (comment `KuraiP0`).

## What changed
- When a hunter on the mission left the game while in combat, the code set `targetWin = true` and the target got `xpGainTarget`. That line is removed: a hunter leaving now only fails the mission. The target is paid only when they actually win a grip kill (`ChildAdded` on `GripInfo`), unchanged.
- Nil guard on the leaving player's data folder and `InCombat` value (it could error and leave the mission watcher stuck).

## Not done
- If the **target** leaves while in combat, the hunters' mission is marked a success (`fail = not InCombat`). Hunter XP payout is commented out, so nothing is paid today; left as is.
- Leaving the party, joining a party or being kicked still fails the mission with no payout (unchanged).
- `FetchBountyTarget` rate limit and validation (NPCs review): not done. Bounty Hunter NPC is gone and no reward is paid there.

## Apply to
- Roadmap Phase 0 "Bounty: leaving in combat gives the target XP": ✅ (not playtested).
- `systems/npcs-and-missions` known issue 14: fixed.
- Owner question: should a target who combat-logs count as a hunter success (current), a failure, or a cancelled mission with no result? Needs a design choice once hunter rewards are turned on.
- Playtest queue: "2 players, start an assassination mission, fight, hunter leaves mid-combat: target's Experience does not change. Hunter kills target by grip: mission completes."
