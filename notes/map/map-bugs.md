---
tags: [map]
date: 2026-12-20
---
# Map bugs, 2026-12-20

Source: `archive/reviews/map-inspection.md`. Edit mode only, no playtest, Lighting untouched, nothing published, no scripts edited except one `ReplicatedStorage.Location` entry. New things carry attribute `KuraiMapFix = "2026-12-20"`.

## What changed
1. **Floating parts: all false positives, no change.** The scanner measured from the centre of a model's bounding box.
   - Northeast gates (`GateLintel` (12085,790,5545), `GateBeam` (12561,788,6299)) are arch lintels between two gate towers whose bases sit on the ground. The 23 studs is the passage under the arch.
   - ScaffoldDecks (16960,318/335/352,3790-3850) are three tiers on 69-tall poles standing on the quarry floor (y293) around the Colossus statue.
   - The rest of the Northeast "Part floats" hits are rock chunks inside the Mistwatch cliffs (rock above rock).
   - North "rocks hovering" (8815,725,8148), (9147,725,8035), (9035,725,8142), (8736,725,8141) sit exactly on the lake surface (water top y725.1). They are part of the LakeCrossing stepping stones. Water is `CanCollide`, so they can be walked on.
2. **North lake island (PixelShrine, 8905,733,7906).** The island (x8857-8953, z7858-7942, top y733) was connected by LakeCrossing stones (top y726.4), but the step up was 6.6 studs. Added 3 half-height rock steps (Slate, top y729.7) at the stone joins: (8958,7888), (8897,7949), (8859,7857). Folder `MapExpansion.KuraiMapFix_Extras.NorthLakeIslandSteps`.
3. **South LeafBuilding "8.5 up": false positive.** All 20 LeafBuildings have their real lowest part 0.3 below the ground. The model bounding box was wrong because the parts are rotated. Two real floats are fixed: `PixelShrine` at (12738,507,-6416) and (10500,526,-6420) were 2.2 up and were lowered by 2.2. The old Y is in attribute `KuraiMapFix_PrevY`. "Obstcle" is fine (-0.1).
4. **Northeast `Boundary`: no change.** The 6-10 stud high parts are `BridgeGuards` (18 bridge side rails, 2 wide, 6-10 tall). The real walls are `OuterWalls` (156, 80-2019 tall) and `RimRocks` (1052, 210-283 tall), all `NoClimb`. The attribute `WallPass` is not set on them like it is in the other regions' `Border`. I did not add it, as I don't know what reads it. No full wall-continuity check was possible (see Not done).
5. **South south edge, 49 empty cells (X10200-10800, Z-8400..-8200): not a hole.** They lie outside the region. South's `Border` NoClimb wall (4 stacked pieces, y-203 to 972) closes z-8100 to -8150. 100 sideways rays at 4 heights from z-7700 across x10000-11000 all hit `Border`.
6. **PassMeadow west drop (X14400, Z200-392):** the meadow (top y448) sits next to the original `Map.Part` rock (top y414), a 34-stud drop. Added a Slate wedge ramp 192 long by 62 wide, rising y414 to 448, plus 3 boulders at its foot: `KuraiMapFix_Extras.PassMeadowWestSlope`. Ray check: y414 at x14330-14340 rising to y448 at x14400.
7. **Duplicates removed: 1101 parts**, moved (not destroyed) to `ServerStorage.KuraiMapFixRemoved/<Region>_dups`. A duplicate means the same class, size, CFrame, material, colour and transparency. By region: East 768, North 256, South 66, Northeast 10, `MapExpansion.Water` 1. What remains in DUP counts are pairs with a different colour or rotation (not exact copies).
8. **Clipping:** trees, bamboo, bushes, plants, foliage and loose rocks that cut into man-made structures (buildings, gates, fences, lanterns, ruins, piers, crates and so on) were moved to `ServerStorage.KuraiMapFixRemoved/<Region>_clipping*`. 144 objects and 44 single parts of large boulder/grass groups. Rocks into rocks, trees into rocks or cliff edges, and prop-into-prop overlaps were left alone. In the Northeast, the 10k "Part x Rocks" hits are rock chunks inside rock groups. A sample of the current 362 hits shows rock into rock, bush into rock, crate into crate and the like, so these were not touched.
9. **Areas leftovers:**
   - The two old `Mist` parts in `Workspace.Areas.Model` ((12000,2393,5448) and (8120,2393,3484)) are now `Anchored = true` (attribute `KuraiMapFix_PrevAnchored`).
   - `ReplicatedStorage.Location` got `["Mist"]` with a placeholder line (comment `-- KuraiMapFix 2026-12-20`).
   - The `The Outpost` zone was 2048x2048 over the whole of South. It is now 550x250 at (12475,2200,-5725), covering the Outpost buildings at the top of the pass stairway. Old values are in attributes `KuraiMapFix_PrevCFrame` / `KuraiMapFix_PrevSize`. The rest of South now reads "Southern Reaches".
10. **Performance:**
    - Collision off on 19,328 tiny props. A tiny prop is a part of 2.5 studs or less in every direction. Excluded: `Ground`, `Border`, `Cliffs`, `Paths`, `Water`, `Connections`, `PassTrail`, names with Stair, Floor, Wall, Step, Path, Bridge, Plank, Door, Gate, Ramp, Ledge, Deck, Pier, Beam, Rail, plus seats, truss, spawns and parts with a ClickDetector or ProximityPrompt. By region: South 8199, East 3560, North 3409, Northeast 2747, `PointsOfInterest` 993, `Outpost` 202, `Shrine` 186, `Camp` 32.
    - `CanTouch` and `CanQuery` off on 9,650 of those that are plants (name or ancestor Foliage, Grass, Flower, Leaf, Reed, Pebble, Bush, Plant and so on).
    - `CastShadow` off on 30 tiny parts. Almost all were already off.
11. **ShaleQuarry glass strips (y-215): no change.** 136 strips named `Water` form a collidable lagoon surface. 112 have `LagoonBed` 15 studs below. 9 long strips on the west edge ((16072-16090, -215, 3600-3680), 350-384 long) hover 100-144 studs above the deep valley floor. They sit inside the quarry rim wall and only reach the quay at y-213, so this is a lagoon edge over the deep valley, not a hole to the void. Left as is.
12. **Northeast sparse valleys:** 968 clutter objects placed on 326 sparse `Underland.ValleyFloor` cells (60-stud cells with 4 or fewer props in the surrounding 180x180). Cloned from the area's own `Underland.Detail` models: Tall Grass 312, Flowers 236, Plant 217, Rock 141 (scaled to 40%), Bush 62. Away from paths, stairs, water and structures, no collision on plants. Ground check: 0 of 968 off the ground. Folder `KuraiMapFix_Extras.NortheastClutter`.

## Clipscan before and after
| Region | CLIP | GROW | FLOAT | DUP |
|---|---|---|---|---|
| North | 17 to 9 | 20 to 2 | 4 to 4 (false) | 293 to 37 |
| East | 22 to 9 | 10 to 4 | 1 to 1 | 819 to 56 |
| South | 122 to 96 | 16 to 8 | 9 to 9 (false) | 70 to 9 |
| Northeast | 369 to 362 | 165 to 157 | 190 to 190 (false) | 3 to 3 |

(FLOAT hits are the false positives from items 1 and 3. The old counts of 10,346 for the Northeast were hits per part. The scanner now counts per object.)

## How to undo
- Added things: delete `Workspace.MapExpansion.KuraiMapFix_Extras` (island steps, PassMeadow slope, Northeast clutter). Earlier: `KuraiMapFix_WaterBanks`, `Workspace.Areas.KuraiMapFix_Zones`.
- Removed duplicates and clipping objects: parts in `ServerStorage.KuraiMapFixRemoved`. Each has attribute `KuraiMapFix_OrigParent` (full name of the old parent). Move them back with `item.Parent = <resolved path>`.
- Tiny props: every part touched has tag `KuraiMapFix_Perf` (shadow: `KuraiMapFix_PerfShadow`). Set `CanCollide`, `CanTouch`, `CanQuery`, `CastShadow` back to true on tagged parts (they were all true before).
- Lowered PixelShrines: add `KuraiMapFix_PrevY` back (raise by 2.2). `Mist` parts: set Anchored false. Outpost zone: restore from the two attributes. `Location`: delete the `["Mist"]` line.
- Anything else: search for the attribute `KuraiMapFix`.

## Not done
- **Northeast wall continuity** was not proven. Grid rays from valley level hit the cliff tops (the cast starts above the rim), so the result was unusable. `OuterWalls` and `RimRocks` exist all around, but a walk of the rim is still needed.
- **Northeast connectivity pockets** and the valley stairways/ramps (`Underland.ValleyStairs`/`ValleyRamps`) were not walk-checked. That needs a playtest.
- **`WallPass` attribute** is missing on Northeast walls (see item 4).
- **Other old zones** (`Sand`, `Stone`, `Cloud` in `Workspace.Areas.Model`, 15 parts at y1521-6771) are also `Anchored = false`. I only fixed `Mist` as asked, since the live game may handle them another way.
- **ShaleQuarry hovering lagoon strips** (item 11) and East boulders (18409,175,-749) were left.
- Rocks-into-rocks and trees into cliff/ledge geometry were left on purpose.
- The scanner has no valid Y-gap test for rotated models (the cause of the false floats). Do not trust FLOAT lines without a true lowest-part check.

## Playtest
- [ ] North lake: walk LakeCrossing stones to the island and up onto it from all three joins (8958,7888), (8897,7949), (8859,7857) without jumping badly.
- [ ] PassMeadow west slope (14340-14400, 200-392): walk up from the original-map side; the boulders do not block.
- [ ] South PixelShrines at (12738,-6416) and (10500,-6420) sit on the ground.
- [ ] Walk the whole Northeast rim and try to climb or jump out at the bridge ends (BridgeGuards) and the edges.
- [ ] Look at Northeast valley floors: the added grass, rocks and bushes look natural and do not block paths.
- [ ] Tiny props: walking through grass, flowers and candles does not stop you, and nothing visible fell through or lost its hitbox that mattered (fence rails, stairs).
- [ ] Zones: banner "Mist" on the Mist boxes, and the smaller Outpost zone near the pass top ((12475,-5725)).
- [ ] Check that the `Mist` zone parts did not fall.
