# People for the Sand and the Mist (npc3, 2026-12-23)

Picture: `world-art/npc/npc-sand-mist-2026-12-23.jpg`. System: [[2026-12-22-agent-npc-system]]. `KuraiFlags.NPCSystem` is still false.

**In main (18519811112), `ServerScriptService.KuraiNPC`**
- `SandPlan` (new): 32 people. 9 stalls, healer, tea house, 4 guards, board, teacher, 2 pupils, 2 genin, caravan (master, trader, loader), water carrier, dyer, wall mender, sweeper, old people, 2 children.
- `MistPlan` (new): 33 people. 6 shops, tea room, smith, healer, market, 4 guards, board, teacher, 2 pupils, 2 genin, fisher, 2 net menders, boatman, boatbuilder, ferry, lighthouse keeper, washing, 2 children, old Tane.
- `Looks`: a person in a plan can have own clothes (`Wear`). Backup `ServerStorage.KuraiCombatOld.KuraiNPCLooks_npc3_2026-12-23`.
- `Extras` (new): `SunScarf` (one new model, 2,728 triangles: model 117732941246180, mesh 132598334177669, texture 94798815570883; source `world-art/npc/src/headscarf.py`) and `StrawHat` (copy of the one in Accessories2).
- Undo: delete the two plans and `Extras`, put the `Looks` backup back.

**Checked by script**
| | Sand | Mist |
|---|---|---|
| Looks built without errors | 32 of 32 | 33 of 33 |
| Flak below chunin | none | none |
| Outdoor spots with 3 studs free | 70 of 71 (`cloth_stand` 1.6, behind the stall) | 75 of 78 (three doors, 2 to 5 studs from the ground map); `net_b` failed first and was moved to a measured spot |
| Longest walk from spawn | 597 studs | 1,047 studs |
| Standing within 3 studs of each other, whole day | nobody | nobody |
| Most people within 165 studs of one person | 20 | 16 |
| Pose and move, 20 heaviest looks, mean of 60 rounds | 0.67 ms | 0.59 ms |

The cost was timed in Edit and covers only the pose and moving the parts. It is not the same measurement as the Leaf's 1.3 ms frame cost.
The day (nobody too close, most in view) was simulated on flat ground in main, not on the village ground.

**Not proven**
- No playtest: walking, talking and shops with these people were not seen in play.
- `world-art/sand/npc-into-sand.luau` and `world-art/mist/npc-into-mist.luau` were not run. The parts that differ from the Leaf script compile; the whole files were not compiled.
- The Mist people were only looked at in main, not in the Mist.

**Before the move**
- The owner publishes the packages Assets and PlayerInteraction, and they are updated in both places. The Sand has no KuraiCreator yet.
- `NPCSystem` does not exist in the Sand and the Mist; step 3 of the scripts makes it, false.
- Mist: the isle and the high quarter cannot be reached on foot in the ground map, so nobody lives there.
- Stand-ins in the Sand were deleted; the Sand was not saved by me.
