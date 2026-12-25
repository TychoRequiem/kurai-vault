# Stone Village, first version (2026-12-23)
Place 73611000959865, version 25 (undo: version 2). Not published, not playtested. Sheet `world-art/stone/stone-round1-2026-12-23.jpg`, ledger `world-art/stone/ledger-2026-12-23.csv`.

- **In Studio:** `workspace.KuraiRegions.Stone`, kit `ServerStorage.KuraiStoneKit` (module Build). Origin = world 8750,300,24000.
- **Measured:** 6,508 parts, about 1.8M triangles, 41 lights without shadows, 7 interiors, 52 houses, all house doors, all moved working spots and the travel gate reached by a walk simulation from the arrival spot, 0 stuck places found, edge closed (NoClimb 480 high, highest roof 160).
- **Moved:** 169 objects, old positions in `ServerStorage["KuraiStoneReplaced_2026-12-23"].OldPlaces`. Old kitchen parts hidden (attribute `StoneOldT`), 15 metal trash cans and 2 click blocks hidden behind barrels and stone blocks.
- **Rebuild warning:** late fixes (moved houses, goods, cookhouse, recolours, shoulder colliders) were made in the place, not in `dress.py`; do not run `B.place` for Buildings, Props or Nature without redoing them.

## Open
- KuraiTravel (main): `Stone = {Name="Stone Village", Min=Vector3.new(7600,280,23100), Max=Vector3.new(9900,5000,24900)}`, home entry, arrival part "Stone" in Leaf, PlaceRole "Stone". Until then the HUD says "Wilderness".
- `ReplicatedStorage.KuraiSymbols` missing here; marks carry tag `VillageSymbol` and the picture directly.
- Mission board shows Genin, Chuunin, Jounin (framework). Shared missions spawn at old map coordinates. Shop plate patch (KuraiCounters, KuraiBoards) from main not in this place. Kitchen has no ClickDetector in Edit.
- White Scarf and Fishing Rod items broken as in Mist and Sand. LeafEastPass gate, loose Iron/Coal x15 and TrainingGround models left where they were.

## Round 2: Stone no longer looks like Sand
Place version 36. Sheet `world-art/stone/stone-round2-2026-12-23.jpg` (top rows Sand next to Stone).

- **Numbers:** 6,288 parts, about 1.87M triangles, 43,410 walk cells, all 7,287 water cells have a way out.
- **Undo:** version 25, or `ServerStorage["KuraiStoneReplaced_2026-12-23"]` (`WarmLook`, `GroundWarm`, `LowGround`).
- **When merging into main:** terrain colours, water colour, Lighting and the material override `KuraiStoneGravel` (Asphalt) count for the whole place, not only for Stone.
- **Scripts:** `tex_rock.py`, `s_yard.py`, `s_lamps.py`, `s_gorge.py`, `s_merge.py`, `sheet2.py` in `world-art/stone/`.

## Round 3: polishing (2026-12-24)
Sheet `progress/villages/stone-round3-2026-12-24.jpg`, ledger `world-art/stone/ledger-2026-12-24.csv`.

- **Numbers:** 6,326 parts, about 1.896M triangles (limit 1.9M: full), 42 lights. Walk, floating and edge checks ok; not playtested.
- **Undo:** version 36, or `ServerStorage["KuraiStoneReplaced_2026-12-23"]`: `Round2Curbs`, `Round2Buttresses`, `LowGround_r3` (ground before the tracks).
- **When merging into main:** terrain colour Mud = (75,63,57) is used for the worn tracks and counts for the whole place (old value in the attribute `r3_MudColorBefore` on Terrain).
- **Scripts:** `s_edge2.py`, `s_fix3.py` (run with `14,26,90,99,163`), `sheet3.py`.
