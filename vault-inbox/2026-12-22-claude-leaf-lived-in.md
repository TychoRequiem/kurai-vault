# Leaf inside the walls: solid, lived in, bigger classrooms (Claude, 2026-12-22)
Picture: `world-art/leaf/leaf-village-lived-in-2026-12-22.jpg`. Place: Leaf (108793610032865), checked in Edit only, not in play.
- **Solid:** every drawn wall, roof, window and prop is solid itself (PreciseConvexDecomposition), the mountain Default. 71 old invisible boxes that stuck out are CanCollide off (attribute `OffForMesh`); small gaps are filled with invisible blocks in `Collision.Patch`. While Studio recalculates a mesh it draws a white box (goes away by itself).
- **Tester:** `ServerStorage.KuraiSolidTest` (loadstring it): compares what is drawn with what stops a player. `T.outside(building,1.5)`, `T.reach` + `T.look` (inside), `T.out(model,step,maxY)`. Run it after changing a building.
- **Eight areas around the village:** name zones in `Workspace.Areas.KuraiMapFix_Zones` (attribute `KuraiLeafGrid`), texts in `ReplicatedStorage.Location`.
- **Academy v2:** 96 x 37, two rooms with 18 desks places each, 36 `Seat`s in `Leaf.AcademySeats`, new colliders in `Collision.Halls`. Source `world-art/leaf/halls.py`.
- **Gate:** `Leaf.GateYard`, road parts `GateRoad`/`GateKerb`/`RoadStone` in `Leaf.Paths`, ground levelled x -44..44, z 24268..24312.
- **Life:** `Leaf.Life` (yards), `Leaf.Squares` (carts, tea seats, animals), `Lights.LifeFX` (smoke, steam, embers). Models: `KuraiLeafKit.LifeMasters`, source `world-art/leaf/life.py`.
- **Movement:** `StarterPlayerScripts.KuraiVillageLife` (source `places/village_life_client.luau`): 24 nearest cloths, birds fly off. Client only.
- **Undo:** everything replaced is in `ServerStorage.KuraiLeafReplaced_2026-12-22` with attribute `WasIn`; before all this = place version 5.
- **Open:** villagers (wait for the clothing set), play check of seats and collisions.
