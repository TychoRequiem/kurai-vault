---
tags: [inbox, leaf, world]
---
# Leaf: gate, brush marks, water walking, land outside (Claude, 2026-12-22)

Review: [[CREATIVE-QUEUE]] L6-L8. Earlier part: [[2026-12-22-claude-leaf-halls-and-shops]].

- **Gate and signs:** `Leaf.Walls.gate`; marks painted by `world-art/leaf/marks.py` + `marks_signs.py`. Kit 115502465339613. Images: star 114508771906224, kettle 109127355975430, scroll 74659964138679, gourd 106423759123779, fish 123686735631710, tea leaf 77374777031174.
- **Water walking:** `ServerScriptService.KuraiWaterWalk` (`START_TIER`), `StarterPlayerScripts.KuraiWaterWalkClient`. Terrain water only, so not East's rice terraces or mill pond.
- **Land outside:** `Leaf.Outskirts` (~1,000 parts, colliders in its `Collision` folder), terrain x -448..448, z 24256..25072. Fort model 131643621201438 (`halls.py ruin`).
- **Terrain backups:** `ServerStorage["KuraiTerrainBackup_2026-12-22_south"]` and `..._gatepath`; attribute `PasteCorner` is the `PasteRegion` corner. They cover the old cliff edge only; the land south of it was empty, so clear that too. The two moved cliffs have `KR_PassOld`.
- **Tested in play:** street to the end of the road, fort, lookout ramp, hut, main hall door after the pillar was removed. Water walking with the rank forced on.
- **Not tested:** real rank-up to Chunin, water walking on the new river, other players' view, phone, real frame rate.
- **Test tip:** wait until the character has spawned before moving it; terrain in editor pictures can be outdated, check in play.
