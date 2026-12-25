# Mist check, round 1: scan (item 50)

**BROKEN OFF at 19:34: Studio was closed by hand on this PC while I was working (log: normal close, no crash).** Mist (118521070278340), started from v155, no `save_place` done by me. The edits below were made in the Team Create session; whether they were kept is **not checked**.

**First thing to do when Mist is open again**
1. `game.StarterGui.ShowDevelopmentGui = true` (I had turned it off for pictures and could not put it back).
2. Count parts in `KuraiMist.pillar` and `KuraiMist.edge` with attribute `MistCheckOld`: should be 22 + 58. If 0, the edits are lost and the place is as in v155.
3. Three LoadMenu scripts were open at about 19:24 with a search for "no camping" (`ServerScriptService.KuraiPlayers.LoadMenu` and two copies in KuraiCombatOld). Not mine, I did not touch them. A save of Mist also saves whatever was changed there.

| Scan (3,627 visible parts, 1,407 to 1,478 objects) | Before | After |
|---|---|---|
| Without texture | 281 parts, 45 kinds (real ones below) | not fixed yet |
| Floating | 34 | 0 real among those looked at; rest see open |
| Sunken / doubled / loose (unanchored) | 0 / 0 / 0 | same |
| Exactly same height, visible side | 31 pairs | 4 looked at, none flickers |
| Rock stopping or carrying players over 2 studs from what you see | 998 spots | 244 |
| Other invisible obstacles (1,872 blocks) | 19 suspects | false alarm: bridge piers inside thicker stone |
| Holes you can fall through (189,000 reachable spots) | 0 | 0 |

**Fixed (one kind): rock with too wide invisible collision.** All 11 rock pillars and 29 of the 58 cliffs (those a player can touch): `CollisionFidelity` Default -> PreciseConvexDecomposition, 80 parts, through `CreateMeshPartAsync` + `ApplyMesh` (setting the property alone changes nothing). Example (6349, 311, 23772): you stood on air between pillar and side rock. Look unchanged (one pillar compared before/after). Undo: same way back with Default; attribute `MistCheckOld`. The remaining 244 lie at 4 cliffs, about 2 studs, e.g. (5468, 313, 23910).

**Found, not fixed yet**
- Flat plastic: `shore.lily` 20 leaves + 20 flowers; `harbour.market.pane` (6204, 308, 23986) and `clinic2.vegg` (6162, 317, 23932); `hall.dusk`, `dojo_f.ink`, `hall.water` (not looked at). `KuraiOldFunctional.HAIRCUT.Head` (5705, 309, 23952). The 39 `Body` (Slate), bronze, straw, panes and 22 price plates have a Roblox material: probably on purpose.
- Bridges: stone around the arches (y 300 to 316) has no collision, a swimmer can go into it. Not a clear safe fix.
- Pier (6391, 306, 23893): a cliff slab lies over the deck, grass grows through the boards.
- Dojo, about (5804, 309, 24194): red cushion sits in the foot of a post.
- Partly in cliffs: pines (5602, 309, 24438), (5672, 308, 24486), (5718, 311, 24531); shrubs (5516, 308, 24353), (5469, 308, 23997). About 15 boulders, reeds and ferns are completely inside cliffs: can go in the lighter round.
- To look at, measured only: logs (5504, 308, 24118) and (5503, 308, 24083), 1.4 to 1.8 above ground; plants (5882, 306, 24395), (5584, 303, 24001); goods Katana (6182, 310, 24129), (6202, 310, 24131), Flak (6190, 310, 24127), 0.4 to 0.8.
- White strips in the sky between far cliffs, seen from (6218, 312, 23925) to the north-west: sky or hole, not judged.

**False alarms:** lilies and boats are on water; notice tags hang; trees "above nothing" stand in the ground; planter trees stand in soil; hall base and stair boxes were errors of my test.

**25 heaviest kinds** (triangles; village total 3.19M visible, limit 1.9M; nothing changed)

| Kind | Copies | Each | Total | Size |
|---|---|---|---|---|
| edge.cliff_c slate | 22 | 6,457 | 142,054 | 222x245x93 |
| bamboo cane | 30 | 4,200 | 126,000 | 10x22x11 |
| house_b timber | 14 | 7,644 | 107,016 | 30x43x29 |
| edge.cliff_b slate | 21 | 5,043 | 105,903 | 105x99x56 |
| forest.cyp_a leaves | 54 | 1,610 | 86,940 | 13x34x12 |
| edge.cliff_a slate | 15 | 5,323 | 79,845 | 334x342x152 |
| life.stone | 49 | 1,490 | 73,010 | 3x2x3 |
| life.rack2 fishrack | 12 | 6,048 | 72,576 | 8x6x3 |
| life.rockpale | 65 | 1,080 | 70,200 | 9x6x6 |
| forest.cyp_b leaves | 49 | 1,364 | 66,836 | 13x34x12 |
| pine_c bark | 45 | 1,356 | 61,020 | 5x10x4 |
| pine_b bark | 37 | 1,510 | 55,870 | 18x23x13 |
| tower_c timber | 5 | 10,092 | 50,460 | 28x67x29 |
| bamboo leaves | 30 | 1,666 | 49,980 | 13x17x14 |
| house_e timber | 7 | 7,044 | 49,308 | 42x35x27 |
| docksteps steps_jetty | 21 | 2,102 | 44,142 | 5x11x7 |
| stall_b vegetables | 3 | 14,344 | 43,032 | 8x8x6 |
| market fishtable | 8 | 5,360 | 42,880 | 8x0x3 |
| pine_c leaves | 45 | 892 | 40,140 | 8x6x7 |
| pine_b leaves | 37 | 1,054 | 38,998 | 27x15x20 |
| tradebench counter | 6 | 6,174 | 37,044 | 12x4x3 |
| pine_a bark | 24 | 1,510 | 36,240 | 16x32x14 |
| life.coil ropecoil | 8 | 4,486 | 35,888 | 3x1x5 |
| house_f timber | 6 | 5,964 | 35,784 | 42x32x24 |
| netrack rope | 8 | 3,840 | 30,720 | 12x5x3 |

**Not done:** the fixes above, second full scan, picture `progress/villages/mist-scan-fixes.jpg`, save. **Not checked:** interiors, walls you can walk through (the test was starting when Studio closed), the collision in play, night, one mesh without permission to read.

Method worth keeping: `AssetService:CreateEditableMeshAsync` gives the true triangles of all meshes in 2 minutes, so what you see can be compared with what is solid.
