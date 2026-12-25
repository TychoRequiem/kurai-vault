# Map inspection (read-only), 2026-12-20

## Summary for the user
- Nothing in the place was changed. Lighting untouched. Only the camera and StarterGui toggles were used for captures, and both are restored.
- **Performance is fine.** 0 unanchored parts. Biggest single piece is under 600 studs. Part counts: North 33k, East 42k, South 39k, Northeast 68k. Tiny props are not casting shadows. Around 13k tiny props still collide (South 5.2k, East 3.2k, North 2.9k, Northeast 1.7k).
- **Biggest real problem is Northeast: 10,346 "clips".** Almost all are `Part` inside `Rocks` in the Underland and Mistwatch cliffs. It is likely noise from stacked rock chunks, but it needs a sample check before anyone cleans it up.
- **Cliff stairways look unconnected at the top.** 3 of the 4 (North, South, original PassTrail) have no ground beyond the top step. All 4 have their bottom step 13 to 38 studs above the ground below. This matches the known 44-stud drop at PassMeadow. Walk-test these first.
- **South is cut off from the rest at grid level.** It is a separate walkable island at Z -5450 / -5550, with a 300-stud cliff step. It only joins through the PassTrail stairways above, so those stairways must work.
- **Water has no collidable bed in 25 of 66 big water parts.** That includes the original lake (15950,-655) and several South river segments. Players who swim there may fall into the void. Verify.
- **"Wilderness" is shown across North, East, South and most of Northeast.** Only Mist (the Mistwatch area) has a zone, so these regions have no location names or music.
- **Look:** North and South read well at player height. Overview shots are hazy because of the Atmosphere (not touched). Northeast and the original map look sparse and flat at player height: a big empty grass floor with few props. East has a good rice-field look.
- **Not found:** voids inside any region's ground, an unplanned gap in the border at wall height, spawns without ground (the only 9 spawns are at the old map's (-60,40,-73)).

Method note: grid raycasts at 50-stud steps. Findings marked "verify" need a quick walk-test.

---

## RegionNorth
1. **Cliff stairway, top end** at (9906,765,7005) has no ground beyond the top step. The bottom step at (10004,258,7030) is 39 studs above the ground below. Likely unusable. Fix: extend a landing at the top and a ramp or lower step at the bottom. Verify first.
2. **Lake island is cut off.** The PixelShrine, LakeCrossing and lanterns around (8905,733,7906) are on a 2-cell island. FLOAT also reports 4 rocks hovering 22 studs above the lake (8815,723,8147), (9147,723,8035), (9035,723,8141), (8736,723,8141). Fix: lower the rocks to the water as stepping stones, or add a bridge.
3. **Lake (8925,7900), 450x500, has no bank on 3 of 8 sides** (verify). Add a bank or a wall to hide the edge.
4. **CLIP 39.** Trees through buildings at (9012,812,8800), (9910,818,7373), (9840,813,7356), (11021,875,8963), (10918,825,7909). Rocks through piers and ruins at (9146,726,7997), (9146,725,7869), (8881,726,8141), (9645,763,7968), (9644,764,7931). Fix: nudge or delete the trees and rocks.
5. **DUP 293.** Mostly the same Wood beam doubled in Portirate gates (9615,768,7616), (11050,848,9011) and corner fence Posts (9644,764,7442). Z-fighting flicker is minor. Fix: delete one of each pair.
6. **GROW 28** (plants into MistBuilding at (10740,795,7556), (10700,795,7556)). Fine.
7. **Wall:** no gap found other than the deliberate one at X 11240-11520, Z 8005. Nothing to fix.
8. 2,946 tiny props with collision on (lower priority).

## RegionEast
1. **Water with no bank or bank lower than water.** Examples: 1000x52 river (17100,-750), top 296; 230x52 (17785,-750) and (18085,-750); 33x38 pond (16529,-750), where 6/8 sample points are lower than the water; and the 520x1760 sea (18750,-375), where 4/8 points have no bank. Verify. Add banks or lower the edge.
2. **Bridges.** Four RiverBridges at (18050,-736), (17349,-756), (17750,-744), (18379,-759) have a 3-9 stud mismatch at the ends. Probably walkable, so check.
3. **CLIP 32.** Trees through gates, overlook and the terrace shrine at (17692,307,144), (16748,419,-190), (18034,362,431), (17297,337,109). Rocks and boulders into BeachLife, TerraceEdges and FarmLife at (18468,187,-268), (18493,187,-334), (17884,262,441), (17602,262,-941), (18119,220,-71). Fix: move them.
4. **DUP 819**, almost all the Fence rail "Part" doubled, e.g. (17896,261,222-342) every 8 studs. Fix: delete the duplicate rail.
5. **FLOAT:** Boulders 1.8 studs high at (18409,175,-749). Minor.
6. **Connectivity:** all East POIs are in the same walkable component as the original map. Good. The East slot is deliberate and was not flagged.
7. **Look:** TerraceHamlet, RiceFields and Harbor look good. The FishingCamp is plausible, with a dark wall behind it. Check the SupplyStacks wall in front of the player.

## RegionSouth
1. **Cliff stairways, 2 of them:** (12207,530,-5517) has no ground at the top, and its bottom is 19 studs high. The other one, (10981,527,-5425), has a good top but its bottom step is 13 studs above the ground. These are the only links to the pass area (Z -5450/-5550 gap, 300-stud step). Verify. Without them South is an island.
2. **LeafBuilding floats 8.5 studs** at (12884,504,-6334), (11299,432,-7300), (12895,504,-6490), (10909,464,-6899), (12480,409,-7911), (13013,464,-7255), (11616,432,-8015), (11420,464,-6749). The identical gap means one shared prefab with a deep foundation, so probably fine. Verify. Also PixelShrine 2.2 at (12738,503,-6415) and (10500,522,-6420), and "Obstcle" 4.0 at (10827,492,-6246).
3. **Water with no bed (verify):** 11 river or pond segments, e.g. (11812,-7950), (12098,-7760) (303x40), (11967,-7596) (40x368), (11000,-6800) (44x400), (11000,-6402) (44x395), (12820,-7592). Plunge (13049,-7000) and (13090,-7000) sit above lower banks. Fix: add a bed or a floor, or kill-brick protection.
4. **Void:** 49 of 3,306 grid cells at X 10200-10800, Z -8400 to -8200 (south edge). Check that this is outside the border.
5. **Opening in the north wall** around angle 80-104 degrees from the centre, about X 11300-12100, Z -5400. Probably the deliberate pass; confirm. At 300 studs above the ground, 97 rays escape, so the wall may be lower than the terrain in places (not walkable-relevant).
6. **CLIP 349 (the most of any region):** boulders and rocks inside FarmPlot (11095,457,-6674), (11095,459,-6651); BankStones into the Pier and CaveMouth (12743,456,-6977), (11944,400,-7427); rocks into fences, lanterns, crates, Ruins (12398,460,-7244), (12591,462,-7299), (12583,497,-6268), (11396,488,-6350). Fix: sweep and cull.
7. **DUP 70:** ColorCrate "Center" tripled at (15390,418,-498). Also Wood in Portirate gates at (12847,574,-5975), etc.
8. 5,161 tiny colliding props. Highest count (lower priority).
9. **Look:** the overview is dense with trees, so the buildings are hard to read from above. At ground level it looks good.

## RegionNortheast (67.5k parts)
1. **CLIP 10,346 and GROW 679.** First hits are Part x Rocks in Mistwatch (12862,805,5947), (12968,807,5606), (12684,802,5661), plus Tree x Rocks (12879,763,5223), (12502,764,6317) and Tree x MistwatchKeep (12804,828,5730). Mostly rock chunks overlapping. Sample before any cleanup. A tool-assisted cull of the Trees only is the useful part.
2. **FLOAT 190.** The listed hits repeat (only 6 distinct). GateLintel is 22.9 studs above ground at (12085,786,5545), GateBeam 23.4 at (12561,786,6298), and ScaffoldDeck 16-25 at (16960,317..351,3789/3850). These are probably gates and scaffolds spanning gaps (false positives), but the 23-stud clearance means the gates may be too tall or unsupported. Verify.
3. **Connectivity:** several separate walkable pockets, e.g. X 13500-15800/Z 4050-6100, X 12100-14150/Z 4550-7200, X 16350-17800/Z 1050-4900. Closest breaks to the main map: 50-stud steps of 120-300 studs (13600,5350 to 13600,5400) and a 600-stud gap at (17750,450-1050) to East/Top. Valley stairways (23) and ramps (6) in `Connections` were not scanned individually because their names did not match; run a dedicated pass next.
4. **Walls:** the `Boundary` wall pieces are only 6-10 studs high, 1,244 parts. If those are the only wall, players can climb or jump over them. Verify. The regional overview rays escaped at 300 studs above the ground at 326-352 degrees, so the wall may not reach that high on the south-east side.
5. **Look:** the overviews are the haziest. At player height it is a big empty green floor with a few bamboo stalks and acacia trees, which is very sparse (the known "sparse valleys"). Needs scatter props, rocks and path wear. Edges2/Edges3 player shots end inside the Underland cliff walls.
6. Performance: 1.7k tiny colliding props. Low.

## Original top-level folders (Ground, Trees, Outpost, Shrine, Camp, PassTrail, PointsOfInterest)
1. **PassTrail CliffStairway** at (14218,450,-205): bottom step at y37 is 37 studs above the ground at y2, and nothing is beyond the top at y450. This is the original link. Verify.
2. **IslandRest (15879,405,-808) and Overlook (16091,684,-637)** are walkable pockets separate from the main component (2-cell islands). Probably reachable only by climbing or a bridge. Check.
3. **Water with no bed:** the original lake 500x1010 at (15950,-655), top 396, plus (15925,-1300) and (15925,-1470) at top 456. Verify. The river corridor (the "44-stud drop") at PassMeadow X 14420, Z 260-380 is not re-scanned here.
4. **CLIP 10:** Trees through Ruins (15860,462,-1555), Gates (14737,540,-928), (15467,525,-925), Boulders into TrainingGround (14890,452,3), PixelShrine parts at (15063,545,-1432), Pier x Pier (15803,396,-380), Path x CliffStairway (14214,1,-226).
5. **FLOAT:** LeafBuilding 8.5 studs at (15249,424,-480), (15255,424,-270). Same prefab issue as South.
6. **DUP 7:** Portirate Wood beams (15063,545,-1432), (15087,545,-1432).
7. **Look:** Gates and Outpost player shots are good. Overview shots are blocked by the terrain. The WaysideShrine overhead shot is almost black (dark ground under a canopy).

## Cross-cutting (gameplay data)
- **Workspace.Areas:** only the `Mist` zone (11999,2392,5448, 2048 square) covers the Northeast. There are no zones for North (X 8100-11850, Z 6900-9800), East, South, or the rest of Northeast, so players there are labelled "Wilderness". The zone is found by a ray up from the player (`StarterGui.AreaGui.LocationMain`), so each new zone is a flat 2048x1x2048 Part above the map. Names must exist in `ReplicatedStorage.Location`.
- **Spawns:** 9 SpawnLocations, all at (-66..-54,40,-79..-67) at the old map. None are in the new regions, so there is no problem to fix.
- **Performance:** no unanchored parts anywhere. No large meshes or unions over 600 studs. Lights and emitters: North 282, South 171, East 89, Northeast 51.

## Skipped or limited
- Full path-continuity scan along every Trail (918 candidate Path parts) was not run; only stairways with 2 or more parts (8) were checked. The "Connections" valley stairways/ramps should be checked in the fix pass.
- Wall-continuity check used rays from the centre (the endpoint test was too noisy and was dropped).
- Overview images are hazy because of the Atmosphere (not touched). One look-review was done for all 16 sheets (3 per region, 4 for Northeast).
- Captures: `progress/inspect/{north,east,south,northeast,toplevel}/sheet-*.jpg`. Scan lists were short enough to put in this file, so no scan.md files were written.
