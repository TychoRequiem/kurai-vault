---
tags: [agent, leaf, map]
date: 2026-12-23
---
# Leaf paths repaired (2026-12-23)
Picture: `world-art/leaf/paths-2026-12-23.jpg`. Leaf only, not published. First in v206, use v214 (not v209: saved during a write of the indoor agent).

| Fault | before | after |
|---|---|---|
| Bare edges paving/sand | 167 places, 638 studs | 3 places, 6 studs |
| Curbs through each other / free ends / loose | 44 / 175 / 26 | 0 / 3 / 0 found |
| Seams without a joint stone | 99, 813 studs | 2, 3 studs |
| Paving in paving at the same height | 30 | 2 (0.1 stud wide, city gate) |
| Curb across a door | 7 shop fronts found | 0 at 34 door paths |

- **Built:** 15 stone meshes in Blender (`world-art/leaf/kerbkit/`, asset 97479565876458, `ServerStorage.KuraiKerbKit`); 10 of them are used. 1,264 stones in `Leaf.Paths.KerbStones`, box collision.
- **Changed:** paving levelled and trimmed (`OrigCFrame`/`OrigSize`), `Plot_1.PlotGround`, 1 new DoorPath (`PathFixNew`), about 60 props moved off curbs (`PathFix`, mostly with `OrigPivot`), 7 door paths widened.
- **Parts:** 22,184 now; about +551 (+2.5%), calculated from added and removed.
- **Townspeople's map:** `KuraiNPCPeople.Ground`, cells under moved props closed. 257 of 257 walks found outside play; the indoor agent saw 20 townspeople at once in play.
- **Undo:** `ServerStorage["KuraiPathsOld_2026-12-23"]` (714 parts, `OrigParent`), `KuraiCombatOld["KuraiNPCGround_paths_2026-12-23"]`, the attributes above.
- **Open:** 2 bare studs at each cgate post (x -206.4 / -199.6, z 24012) and 2 at (-19.7, 24134.8); the well's stone ring touches the corner curb of Plot_4; steps of 0.5-0.74 at some buildings are the buildings' own.