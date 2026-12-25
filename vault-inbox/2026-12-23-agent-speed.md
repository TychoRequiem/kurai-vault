# Speed of the villages: phase 1, read only (2026-12-23)
Phase 1 changed nothing. Phase 2 (below) is applied in Leaf and Sand.

| Measured | Leaf | Sand | Mist |
|---|---|---|---|
| Instances / parts in Workspace | 41,072 / 21,604 | 13,728 / 7,084 | 21,019 / 11,786 |
| Unique MeshIds | 1,096 | 1,103 | 1,149 |
| Triangles in the village folder at full detail | about 12.1 M (388 of 1,025 ids counted; 1,222 parts filled in with 700 each) | about 2.4 M (estimate from 152 ids) | about 2.4 M (estimate from 154 ids) |
| Shadow casters (of those < 2 studs) | 9,255 (966) | 3,011 (227) | 4,517 (802) |
| Lights on / with Shadows | 387 / 0 | 257 / 0 | 378 / 0 |
| Emitters on | 39 | 3 | 43 |
| Half-transparent parts | 72 | 27 | 894 (840 `Model/Branch`) |
| Precise collision (on parts without collision) | 2,195 (11) | 1,354 (1) | 84 (0) |
| Unique colour+normal sets | 45 | 30 | 47 (all four maps) |

- Streaming, all three: on, min 64, target 2000, StreamOutBehavior Default, Integrity Disabled (Integrity read in Mist only).
- Leaf, current camera in Edit (high above the village): 2.03 M triangles, 517 draw calls, 3.0 ms GPU. The shadow counters read 0 in all three, so what shadows cost is not known.
- Leaf triangles: Leaf.Forest 2.20 M, WildEast.Bamboo 1.23 M, WildFalls 0.87 M, WildStump 0.71 M, MapEdge.Ring 0.57 M, WildShrine 0.56 M, WildGorge 0.56 M.
- Textures: of 14 sampled sets in Leaf, 9 are fully 1024, 1 is 512, 4 lack one or two maps. Estimate 150-200 MB for Leaf, not measured.
- ReplicatedStorage (sent to every player; Mist total 12,770 instances): KageCloaks 3,696, JinBeastCage 2,874, SkillTreea 1,718, Assets 1,601. ServerStorage in Mist 113,977: Jutsus 39,610, KuraiLicensed 27,048 (not in the top 10 of Leaf or Sand), KuraiCombatOld 8,500.
- Per-frame scripts (scanned in Mist): 90 scripts match. `KuraiVillageLife` moves at most 24 cloths within 90 studs: fine. `tilting test`` sets RootJoint.C0 every frame next to `Tilt` (Tilt not read). WindService and the fps counter are off.

Dry run (parts or models): Leaf SHADOW 850 (694 kerbs), COLLISION 5,340, TOUCH 843, BAMBOO 159, SLIM 554 models / 2,875 parts. Sand 125 / 1,488 / 10 / 0 / 279 models. Mist 122 / 1,831 / 31 / 0 / 39 models.
(Phase 1 version of the script; it has since been rewritten for measures 4 and 6 only.)

## Phase 2: measures 4 + 6 applied (Leaf v192, Sand v146)
- Leaf: shadow off on 850 parts, box collision on 5,340 meshes (5,337 were Default, 3 Precise). Sand: 125 and 1,488 (all Default). Mist and main untouched.
- Tested first on `Leaf.Scenes` (8 + 20) and `Sand.Details4` (23 + 245): apply, undo, every compared property back, applied again.
- After: same number of parts (21,657 / 7,138), position, size, colour and the other compared properties unchanged; same ray hits (Leaf 300 points / 900 rays, Sand 305 points / 915 rays).
- Pictures: `world-art/speed-2026-12-23.jpg`, 3 spots per village; no pixel in the lower part of the picture (ground) changed clearly, so no shadow was put back.
- GPU in Edit, before -> after, ms: Leaf 4.13 -> 3.87, 2.35 -> 2.87, 2.37 -> 2.57; Sand 2.06 -> 1.99, 1.89 -> 1.73, 1.90 -> 1.61. That is noise: no gain shown. Triangles and draw calls are the same.
- Undo: `ServerStorage["KuraiSpeedUndo_2026-12-23"]` (ObjectValues per old value). Run `tools/speed_2026-12-23.luau`, then `_G.KuraiSpeed("undo")`. No attributes on the parts.
- Not measured: live client, memory, load time, shadow cost (the counter reads 0 in Edit). No playtest. Undo not tried after reopening the place.
