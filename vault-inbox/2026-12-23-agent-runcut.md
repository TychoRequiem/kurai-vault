# Running sword slash (2026-12-23)

**Live in main (v978, saved, not published): the old sprint cut.** The new slash (version A) is in the place but switched off. B and C were not made. No clip was recorded.

## Owner, while testing
- "run m1 doesnt look good at al", "or first m1"
- "but the animations are good, its just the welding on the tool doesnt make sense nor does the type of animation of the katana"
- "why am i stabbing downwards with a katana on final hit", "or any hit, katana is for slicing"

Not known: whether they saw the old or the new sprint cut.

## Why A is off
The sword turns inside the fist. Angle between blade and forearm: 90 degrees in all of cut 1, 2 and 4, but 26 > 39 > 52 > 71 in the slash. The first check only covered contact, jumps and feet. The run hold also sits differently from the guard (78 degrees, handle rolled a quarter turn).

## Katana cuts, measured (tip direction: along the blade = stab, across = slice)
| Cut | At 0.2 s | Verdict |
|---|---|---|
| 1 `Katana0` | along 0.51, edge 0.68 | slice with some thrust |
| 2 `Katana1` | along 0.01, edge 0.97 | clean slice |
| 3 `Katana2` | along 0.55, edge 0.40 | more thrust than slice |
| 4 `Katana3` | along 0.43, edge 0.85 | slice |
| 5 `Katana4` | along 0.71, blade 0.59 down, tip 0.1 above the ground until 0.4 s | the downward stab |

## Next round
1. New `Katana4`, then `Katana2`: slices, contact at the same time (0.2 s).
2. Slash A again with the blade fixed at 90 degrees across the fist, the arm and body do the turning. Same for the run hold, if the owner agrees (they asked for the blade to point right).
3. Add "blade angle in the fist" and "tip along the blade" to the checker.

## Switch and undo
- New slash on: remove attribute `RunCutOld` from `ReplicatedStorage.DefaultAnims`. Off: set it to true.
- Ids: `RunSlashL` 77916133789509, `RunSlashR` 107845381712756 (left / right foot). Old: `Katana0` 114554841638320 + `SwordRunCut` 104528538528243, unchanged.
- Scripts (tag KuraiRunCut): CombatCore (`runSlash`, `runTail`), CombatCore.Moves, Input, Animate.R6. Backups `ServerStorage.KuraiCombatOld.<Name>_runcut_2026-12-23b`.
- Source: `animations-r6/runcut/` (`slash.luau`, `film.luau`, `load.ps1`).

## Also active with the switch off
Input: the run hold stops when a cut starts. Before, `SwordRunOut` (run to guard) started in the middle of the cut and took the arms. Seen in the playtest, gone afterwards.

## With the switch on
- After the slash the sprint goes on while W is held. Before, every attack ended the sprint. Speed during the cut is unchanged (10). This is a change in how combat moves: the owner decides.
- Played in Studio at 12 frames a second: slash > sprint > slash > cut 2 > dash, no script errors seen. Block and jump only simulated. The last line in Input (stops the slash on time) was tested as a test hook, not in the script itself.
- Open: a click just after the sprint is back can still give the normal cut 2.

## Live data
The first start of the playtest ran with saving ON (my check failed and the start went on). At 07:28 the owner's record got position 0, health 9999999, chakra 0. A later save at 07:29:12, not from my tests, has health 150, chakra 250, position in Leaf, no lock. I wrote nothing by hand. Good older version: 23 Dec 01:32:43, id `08DF5DEE75BFF404.0000000197.08DF6094A4265D76.01`. Later tests ran with saving off.
