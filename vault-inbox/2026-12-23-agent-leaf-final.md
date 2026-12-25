# Leaf final fixes (2026-12-23)

Sheet: `world-art/leaf/leaf-final-2026-12-23.jpg`. Per row: column "fixed" in `world-art/leaf/inspection4-2026-12-23.csv`. Saved as version 142, not published. +79 parts (counted from what was added and removed). No scripts, no Lighting.

**Backup:** `ServerStorage.KuraiLeafReplaced_2026-12-23.round6`: `paper`, `iron`, `LanternTops` (academy), two `parapet` (mist arch), `teahouse_Room`, `terrain_northblock` (attribute `Corner`). Moved in place: `OrigPivot` or `OrigCFrame` (rocks), `Lowered` 0.02 (three floors and kerbs).

**New:** `Walls.WaterGateWest` and `WaterGateEast`; roof and gables on `MistRoad.MistPortal`; gables and a rock on `Walls.NorthPortal`; 16 lanterns in `academy2in.LanternTops`; `Scenes.GateOutside` (8 plants and stones).

**Not in the list, found by script and fixed:** east canal end had the same fault; two lanterns and two signs hung 0.8 to 1.0 stud off their eave; a crate floated 2.4; two small same-height floor pairs.
**Scan:** 978 props in 11 prop folders. On water now only the two boats. Greenery, forest, building parts and the other regions were not in the prop scan. 18 string ends, 0 loose (4 rest on roof tiles). Same-height check covers flat block parts only, not meshes.

**Mission office:** nothing was broken. Studio draws local lamps about 4 to 5 s after a camera jump; the inspection pictures were taken before that. Photo rounds indoors: wait 7 s.

**Playtest** (07:47 to 08:00, one, about 12 min; saving and travel gates off, both back on, locks removed)
- Walked: spawn, main street, mission office (light on arrival), board (click registers on the Academy Student slip), first classroom.
- Placed by script, then walked the last part: second classroom, canal, tea house in through the front and out through the back, north gate, mist arch. The road east was walked to x 349.
- Fish rack and tubs stop the player.
- 8 player values the same before and after. The only existing write left in a Studio test is the start-up check key of the Aero data module (`__aero`, `dss_api_check`), not player data.
- The classroom lanterns were changed once more after the test (picture only).

**Frame time: not proven.** Studio stayed at about 12 frames a second (82 ms), also with its window in front, so that is probably Studio's own limit. At the main street: graphics card 11 to 14 ms, heartbeat 1 ms, 1,014 draw calls, 2.24 million triangles. That points to the graphics card and the triangle count as the first limit; needs a test in the real client.

**Open**
- Pathfinding with jumps draws a route through the south wall near (80 to 127, 24240 to 24260); the player got stuck there and did not get through. Matters only for walking figures.
- Rows for the model list are in the report to the coordinator.
