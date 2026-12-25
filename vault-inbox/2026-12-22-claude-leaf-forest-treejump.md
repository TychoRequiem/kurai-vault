---
tags: [inbox, leaf, world, movement]
---
# Leaf: giant forest and tree jumping (Claude, 2026-12-22)

Review: [[CREATIVE-QUEUE]] L9. Earlier part: [[2026-12-22-claude-leaf-gate-water-outskirts]].

- **Forest:** `Leaf.Forest` (about 2,300 parts): `Valley` and `Ring` (270 giant/jump trees), `Cliffs`, `Village` (13), `Floor` (plants). Clearing centres (z minus 24000) are in its `Clearings` attribute: 7 of 42 studs radius in the valley, 4 of 27 around the walls.
- **Trees:** `world-art/leaf/forest.py lift export`, kit 135016776995283, masters in `KuraiLeafKit.Masters`. Parts named `Branch` are the jump targets, in 3 tiers. The lowest tier starts around 11 studs so it stays out of fights.
- **Tree jump:** new `ReplicatedStorage.Kurai.TreeJumpAim` picks the branch and steers launches around trunks; `StarterCharacterScripts.Input` uses it (tag KuraiForest) and accepts a press up to .35 s early. Launch speed and height unchanged; still off in combat.
- **Backups:** `KuraiCombatOld["Input_treejump_2026-12-22"]`; in `ServerStorage["KuraiLeafReplaced_2026-12-22"]`: `outskirts_trees_old`, `forest_masters_low_branches`.
- **Tested in play:** two jump runs in the final forest (3 jumps each, no damage), road and East road walked. Fort walk stopped on the fort's own rubble, no tree there.
- **Room to fight:** an 18-stud wide fight fits on 41% of valley floor spots (30% before the branches were raised); what is left is trunks.
- **Not tested:** a real fight in the forest, phone or slow PC, tree jumping around the walls since the thinning.
