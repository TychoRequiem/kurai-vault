# Sand check, round 1: scan (item 50)

Sand (98054327347819), edit mode, not published. Before: v169, saved: v172. Picture: `progress/villages/sand-scan-fixes.jpg`. The area-by-area looking round has not started.

| Scan (3,500 visible parts, 790 objects) | Before | After |
|---|---|---|
| Kinds without texture | 172 | 108 (cliffs in Roblox sand, bronze, spices, dark openings: on purpose) |
| Floating | 6 + 1 cart | 6, false alarm (window frames in stair walls) |
| Sunken / doubled | 0 / 0 | 0 / 0 |
| Same height, can flicker | 29 pairs | 18, none seen flickering (nails in boards, rugs, shrine floor) |
| No collision / invisible posts | 1 / 4 | 0 / 0 |

**Fixed, with undo**
- `pane` 98 -> Glass, `iron` + `trough_iron` 211 -> Metal, `paper` 129 -> KR_Linen; were flat plastic. Undo: attribute `SandCheckOld` = material|variant|colour|reflectance|transparency.
- 5 old white plates under the goods of the craft table (`MineStuff.Sand.Craft`): invisible, still there for the script. Undo: `SandCheckOld`.
- Emblem on the village side of the gate (`Landmarks.mark`) hung half below its banner: up 3.5. Cart (3128, 24043) stood askew on a slope: now (3126, 24033). 10 of 25 shop mats up 0.035. Undo: `OrigPivot`.
- 4 invisible posts of the old shade cloth (3152, 24040): in `ServerStorage.KuraiCombatOld.SandCheck_2026-12-25`. 4 posts of the training ring (2455, 23988) now solid: new blocks have `SandCheckNew`.

**For the looking round** (seen in passing)
- Gate (3031, 324, 24000): lower edge of the two side banners sticks into the beam.
- Shop (2414, 23937) and tea house (2462, 24172): round rugs are plain, with corners. Weapon shop (2887, 23964) and hall (2600, 24000): wood grain runs to a point on barrel lids and small tables.
- Not visited: west (x under 2400), north and south rows, roofs and bridges, clinic, dojo, puppet house, pass (3358, 24088), land beyond the exit.

**Open:** glass, metal and paper seen in 5 places by day, not at night. Cart, ring posts and craft table not tested in play. The scan cannot see one-sided faces, holes or props stuck in walls. Far outside Sand, not moved: .welds, KamuiDimension, Scrolls, SharkStomach, SkillTreea, SpawnBox, Train (144 parts).
