---
tags: [ops]
status: current
updated: 2026-12-20
---
# Playtest queue

Changes made in Studio that still need a playtest. Run them one at a time, and only when no other agent is capturing or playtesting. When a test passes, move its row to "Passed" with the date.

## Waiting
| Added | What changed | How to test | Notes |
|---|---|---|---|
| 2026-12-20 | Name picker (`PlayerInteraction.ChooseName` + `NamePicker.LocalScript`): runs in Studio, locks an existing name, gender comes from the selected overlay, Enter submits on mobile too, server rejects blank/"Not Chosen"/double submits | Needs an account with no name or no gender. Studio saves to live data: **ask the owner** before clearing the gender on their character. Check: picker shows above the load menu; pick gender only → name kept; character loads; no errors | |
| 2026-12-20 | `StreamingTargetRadius` 3000 → 2000 | Walk to the far edge of a region; check land streams in before you reach it; check the load-menu spawn still finds ground | |
| 2026-12-20 | Deleted `StarterCharacterScripts.Client` (never ran) | Spawn; console shows no new errors; sprint/dash/swim still work | |
| 2026-12-20 | Respawn cooldown enforced on the server | The remote did nothing in the earlier test; find what triggers it | Carried over |
| 2026-12-20 | Handsign training rate limit | Needs the minigame running | Carried over |
| 2026-12-20 | Stun after removing `require(14791768057)` | Get stunned in combat; check the stun applies and ends | Carried over |
| 2026-12-20 | Wallet Swipe hardening | Needs 2 players (Studio "2 players" test) | Carried over |
| 2026-12-20 | Admin panel: Teleport, Respawn, Rejuvenate, Wipe, Spawn Dummy, Stats Set | Wipe/Stats Set touch live data: ask first | Carried over |

## Passed
| Date | What |
|---|---|
