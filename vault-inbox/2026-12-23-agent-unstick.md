---
tags: [inbox, leaf, movement, bug]
---
# Stuck in a tree after dash / tree jump (agent, 2026-12-23)

- **Cause (reproduced):** the old aim put the landing point against or inside the trunk: body overlapped bark on 4,712 of 6,086 landings (77%, all 7 branch masters, starts aimed at the trunk). Physics usually pushes you out; in play 6 of 236 old jumps stayed stuck, two of them in `jumper_c`, one in the owner's own tree. Bark meshes are hollow for collisions, so you can stand inside one.
- **Dash:** 150 dashes into forks (dummies, 70 studs/s for 0.4 s): 0 stuck, 27 slow to get out. The gates dash (teleport) was not tested.
- **Fix A** `ReplicatedStorage.Kurai.TreeJumpAim`: lands only where the body fits and no trunk is in the way; slides outward or takes the next branch. Overlaps 0 of 5,675; 7% fewer landings when aiming straight at a trunk. In play 0 of 214 stuck. 2.7 ms per press (was 1.6).
- **Fix B** new `StarterCharacterScripts.KuraiUnstick`: looks 4x a second, moves a wedged player to a free spot after about 1 s. Trees only. Off while stunned, ragdolled, carried, attacking, blocking, casting, sitting, or with a body mover (dash, zipline, grab).
- **Fix B test:** dummies placed in the trunk or fork: without 19 of 96 stuck, with 0 of the same 96, 1 of 288 in all (`jumper_b`, pocket between the roots). Real character in the owner's tree free in 1.0-1.3 s; with Stunned it stayed put.
- **False alarms:** 0 of 40 against walls (first version of the script), 3 of 65 when walking at a trunk.
- **Collision meshes unchanged.** `Input` not edited and needs no change.
- **Saved:** Leaf version 150. Main has the same two scripts (same checksum), NOT saved, not played.
- **Undo:** put back `ServerStorage.KuraiCombatOld["TreeJumpAim_unstick_2026-12-23"]` and delete `KuraiUnstick`, in both places.
- **Not tested:** dash with gates, real fights, zipline, real grabs, main, Sand, Mist.