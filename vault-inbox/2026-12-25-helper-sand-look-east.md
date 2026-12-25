# Sand, looking round EAST (item 50): pass, camp, gate, main street

Sand (98054327347819), edit mode, saved v176, not published, no playtest. Picture: `progress/villages/sand-look-east.jpg`.

**Undo.** Originals: `ServerStorage.KuraiCombatOld.SandLook1_2026-12-25`. Moved: `PivotTo(OrigPivot)` (collision blocks: `CFrame`). New mesh: attribute `SandCheckMesh` = old MeshId, old part in the folder. Iron colour: `SandLookColour`. Lanterns: `SandLookVariant`, tag `NightLantern`. Ground: `Terrain:PasteRegion(Terrain_terraceStep, Vector3int16.new(712,73,6018), true)`. Script: `KuraiCombatOld.DayNightCycle_SandLook1_2026-12-25`.

**Fixed**
- **Lanterns:** new material `KR_LanternPaper` (KR_Linen + glow). 114 outside switch at 18:00 and 6:00 through a few lines in the existing `KuraiWorld.Map.Day/Night Cycle` (runs only at the change); 13 inside always glow. Notice boards excluded.
- **Meshes, all 112 copies in Sand** (uploaded to the group): lids of barrels, tub, stump, tables and rugs; stretched wall piece beside every shop door; shelf backs in 3 kitchens; rear posts of the 2 camp shelters; side banners of the gate free of the beam. Flaps of 9 saddle bags were wood, now cloth.
- **Moved (15):** stair (2810, 24053) out of the shop wall, with its 2 collision blocks; oven (2743, 23973) off a pole, with its block; banners (2897, 24020), (2836, 24036); jars before a door (2853, 24080); jars, bags, baskets, barrels, a rock stuck in other things.
- **Iron** (211): bright blue in the shade since round 1, now 66564a. **Buried doorstep** (2856, 24082) dug free.

**Open**
- Light of kitchen fires and campfire shines through walls: orange patch outside, e.g. (2835, 24046), (2925, 24060). Lighting not touched.
- Gate, village side: tiny red corner beside the gold band of the side banners. Quench tub has a wooden top, no water (`MODEL-BACKLOG.md`).
- Not tested in play: night switch (tested by running its code in edit mode: 0 lit by day, 114 at night), moved stair, new meshes underfoot.
- Not looked at: end of the Mist tunnel (black), well (3196, 24048) from close by, roof terraces and rope bridges, high cliff ledges, camp behind the tents. Closed houses not tested for rooms.
- If the picture turns empty: the Studio window was minimised.
