---
tags: [map]
date: 2026-12-20
---
# Map stairs, holes, clipping, trees: 2026-12-20b

Everything was done in the Edit DataModel. Studio was in Play mode (another agent's playtest) for most of the session, so nothing could be checked visually. All checks used raycasts and overlap queries. I didn't start or stop play, publish, touch Lighting, edit scripts or write to data stores.

- **Tagging:** every added or changed thing has `KuraiMapFix = "2026-12-20b"`.
- **Removed things** are in `ServerStorage.KuraiMapFixRemoved`. They carry `KuraiMapFix_OrigParent`, `KuraiMapFix_Removed`, and also `KuraiMapFix_Reason` / `KuraiMapFix_Pos` where those apply.
- **Split of the work:** two helper agents did trees (cleanup and tree jumping) and water/props/zones. Their results are in sections 4-7.

## 1. Wooden stairways (all 26 left + 6 removed)

**How each stairway was checked:**
- Every leg end must meet a landing (within 1.5 studs) or the ground.
- A 3x5x3 player box is tested above each leg (centre and both edges, every 5%) and above each landing.
- Both end landings must have ground within ±2.2 studs at their edge.
- Ground cover is sampled around the end landings.
- Posts are cast down to the first solid surface.

**Why earlier scans missed problems:**
- They only tested "bottom step near the ground".
- A ray that starts inside a rock column does not hit it.
- Water parts are collidable floors.

**Posts (all stairways):** posts were a fixed 40 studs. Upper flights had posts hanging in mid-air, and lower ones poked through ground and canopies. 483 posts were resized (469 on the template stairways, 14 on the CliffStairways). They now run from the underside of their leg down to the first solid surface below: the lower flight, a landing, the ground or water, sunk 0.5 studs. The longest is about 515 studs (quarry walls) or 680 (GorgeSteps over the gorge). Old size and CFrame are in `KuraiMapFix_PrevSize` / `KuraiMapFix_PrevCFrame`.

| Stairway | Location (x,z), bottom→top y | Problem | Fix |
|---|---|---|---|
| ValleyStair_12 (Underland) | 15807,4167, -40→173 | The top landing stands in open air. There is no ground within 96 studs at that height, and the nearest is rim wall. A staircase to nowhere. | Removed (bin) |
| ValleyStair_7 | 15876,4698, 40→184 | The top ends in mid-air next to the RimRocks wall | Removed |
| ValleyStair_20 | 15903,4040, -160→-40 | The top ends in mid-air. The nearest -40 ground is 56–120 studs away. | Removed |
| ValleyStair_19 | 11434,7222, 280→640 | All 6 legs are inside `RegionNorth.Border` NoClimb walls (114+66+33 hits). It is shut in a pocket behind a ValleyRock wall. | Removed |
| ValleyStair_13 | 17508,782, 173→297 | Legs 1–2 and the middle landing are inside the `RegionEast.Border` NoClimb wall. No clear spot within 60 studs. | Removed |
| ValleyStair_5 | 15861,3195, -360→-215 | All 3 legs run through the edge of the large top-level `Workspace.Water` box (collidable, rotated 37°). You can't walk it. | Removed (see Open items) |
| Stairway_MistwatchYard (SkyBridges) | 13410,5516, 583→733 | No bottom landing. Leg 1 ends over a 12-stud gap with a 16-stud drop before the Islet1 top. | Added a 24x16 plank walkway at 583 bridging onto the islet (`KuraiMapFix_BottomWalk`) |
| ValleyStair_11 | 16786,4160, -40→293 | The top landing ends 12 studs short of the cliff top, over a chasm | Added a 21-long, 16-wide walkway with rails and posts to the cliff top (`KuraiMapFix_TopWalk`) |
| ValleyStair_4 | 14810,5100, 400→532 | A 5-stud slit between the top landing and the ground | Added a `GapPlank` |
| ValleyStair_21 | 12157,6039, 640→762 | A 4-stud slit beside the top landing on 2 sides (fall hole) | 2 ground-coloured `HoleFill` slabs |
| ValleyStair_1 | 12143,5222, 640→762 | The middle landing and leg ends run under the Mistwall cliff overhang (no headroom) | Moved 36,0,12 (`KuraiMapFix_PrevPivot`). Ends still meet the ground. |
| ValleyStair_18 | 13585,5355, 457→566 | Leg 1 foot and leg 2 top clip into Islet1 rock | Moved 0,0,-6 |
| ValleyStair_22 | 16644,4199, -240→-41 | A rock (115x88x103) cuts into leg 1 foot and the side of leg 3 | Moved 0,0,2. 2 edge samples are still touching (minor). |
| South CliffStairway (12 legs) | 11013,-5428, 198→528 | The even legs clip about 1 stud into the `Workspace.Part` cliff (102 hits) | Moved 1 stud off the cliff. 0 hits now. |
| Stairway_OnsenToGorge | 15866,4276 | A bush in the stair | Bush binned |
| ValleyStair_1 | – | A bush in a post | Bush binned |
| MistwallStairway | 11717,5160, 212→763 | Looked like a void at the bottom. It actually ends on the Mist sea surface (water y211, collidable). | Only posts changed |
| Stairway_GorgeSteps | 16173,4117 | 1 edge sample touches | Only posts changed |
| Stairway_QuarryFace, ValleyStair_2, 3, 6, 8, 9, 10, 14, 15, 16, 17, 23 | see walk-test | Joins, exits and headroom OK | Only posts changed |
| North CliffStairway, PassTrail CliffStairway, South CliffStairway (8 legs) | 9990,7020 / 14236,-296 / 12274,-5514 | OK | Posts trimmed to the first surface |

**Other bridges and ramps:** 79 others were profile-walked along their long axis (bridges, rope bridges, causeway, footbridges, StreamBridge ×9, RiverBridge ×4, ChannelBridge, all `Ramp_*`). No breaks were found. The flagged ones turned out to be torii beams or branches overhead.

## 2. Holes and pockets
- **The screenshot-6 type** is holes in floors that open into the Underland valleys or the hollow space under plateaus. 594 fills went into `Workspace.MapExpansion.KuraiMapFix_20b_HoleFills`, copying the material and colour of the next ground part:
  - **Seams:** 301 slabs fill seam gaps of 4–14 studs between ground tiles where the gap dropped more than 15 studs, with matching ground on the far side.
  - **Plugs:** 291 plugs (5x5) cover leftover holes enclosed on 3–4 sides.
  - **Stair slits:** 2 slabs close the ValleyStair_21 slits.
  - **Skipped:** gaps over water (streams and channels), and anything that would touch stairs, bridges, posts or trees (105 skipped).
- **Main spots:**
  - BambooHollow west 11756,793,8200 (the screenshot-6 hole)
  - Mistwatch Bailey seams around 12100–13130, 5230–6200
  - KeepTier 12650–12690, 5580–5880
  - GorgeLower 16340,293,4180 (a 333-stud drop)
  - Next to the ValleyStair_11/14 tops 16864,293,4130
  - Stonepine quarry benches and canyon floor (x18090–18860, z-2320..-1780)
  - North ShrineHeights 9398,813,9058
  - South RimGate 12332,-6062
  - Pass HillTier2 15110–15180,-1612
- **Dark pockets (screenshot 3):**
  - **Cavities:** a scan found about 850 closed cavities in total. Most are the 25-stud gap between plateau slabs (Bailey 763, BambooHollow West 768) and the tops of the Underland `Columns` below them. You can only get in through floor holes, so the hole fills close them off. A wider pass plugged 55 more entrances, e.g. 11932,801,7568; 12588,772,5232; 13032,773,5332; 14912,545,5032.
  - **The screenshot spot itself** is probably the -360 valley floor inside or under the rotated top-level `Workspace.Water` box (ShaleQuarry, around 15800,3200). The valley there runs into the box's collidable glass face. See Open items.

## 3. Clipping
- **Mistwatch fortress (screenshot 7):**
  - A `Leaf Tower` was 37 parts deep in the curtain wall at 12360,776,6195. It moved 17,0,-17 to flat ground with no overlap.
  - 3 Tree 5 canopies in the wall were binned: 2 new tree-jump trees and 1 old one.
  - All 8 CurtainWall ends meet a tower (checked), so there are no gaps.
- **Posts through ground and canopies (screenshot 5):** fixed by the post resize in section 1. A final overlap test of every stair part against trees and bushes found only the 2 bushes, now binned.
- **Campfires:**
  - `QoL.Campfires.Campfire_Whirlpool_1` (16420,176,-3135) was on a 10° slope. Moved 4 studs to flat ground at 16418,176.8,-3131.
  - `Campfire_Mist_1` (9368,235,5155) was on a 19° slope, with no flat spot within 40 studs. Added a level Concrete pad `MapExpansion.KuraiMapFix_20b_Misc.CampfireBase` (Ø11, top 237.1) and raised the campfire by 1.8.
  - The other 9 QoL campfires and 10 North FirePits are flat (0° and under 1 stud).
- **Trees and props:** see sections 4 and 6.

## 4. Trees (helper agent): cleanup
- **Checked:** all 1642 trees. 433 were flagged: trunk floating or hanging off an edge, trunk in rock, canopy in cliffs, pillars, rim, boulders or buildings, or "canopy with no trunk" where the trunk was buried in rock (87 of those).
- **Fixed:** 276 were moved to clear flat ground on the same terrace (`KuraiMapFix_Moved`, old pivot in `KuraiMapFix_OrigPivot`). 157 were binned.

| Area | Moved | Binned |
|---|---|---|
| Pass | 55 | 15 |
| North | 13 | 14 |
| South | 73 | 26 |
| East | 54 | 18 |
| Northeast | 81 | 84 |

- **Bushes:** 254 bushes that were floating or tilted into rocks were fixed: 148 moved and 106 binned. This includes the screenshot-11 blocks on East HarborBeach around 18348,193,-286.
- **Re-check:** 0 failures among the 1485 trees left.

## 5. Tree jumping (helper agent)
- **How the game decides:** `StarterPlayer.StarterCharacterScripts.Input`, lines 716-731. While airborne, the client fans 61 rays (20 studs long, pitched 0–60° up). A hit counts if the part is Anchored, has Transparency below 1, and is named exactly `Leaves`, `Leafs`, `Branch` or `BranchPart`. Raycasts ignore parts with CanQuery off, so those must stay on. No script change was needed.
- **Added:** 818 trees in 59 chains, cloned from trees already used in each area. Neighbouring trunks are 23–31 studs apart (27 on average), and the lowest leaves are 5–17 studs up.
- **Placement:** trunks stand on flat ground, not in water, at least 6 studs from paths, stairs, bridges, piers, gates and buildings, and pass the clipping test.
- **Jump test:** each tree passed a simulated 61-ray jump cast from the previous tree in its chain.
- **Per area:** North 164 (11 chains), South 159 (12), East 120 (9), Pass 72 (4), Underland 143 (9), Mistwatch 42 (4, 2 later binned for wall clipping), BambooHollow 31 (3), Steamvale 41 (3), ShaleQuarry 46 (4).
- **Folders:** `KuraiTreeJump` under each region (`MapExpansion.KuraiTreeJump` for Pass, and per sub-area for Northeast). Attributes are `KuraiTreeJumpChain` and `KuraiTreeJumpIndex`.

## 6. Islands, piers, props in cliffs (helper agent)
- **Islands (screenshot 9):**
  - The two North lake islands were lowered 6.5 to water +1.5, with everything on them lowered too and a shrine foundation added. The earlier `NorthLakeIslandSteps` were binned.
  - IslandRest and 2 more top-level `Cliffs` islands (15860,-930 / 15930,-640 / 16060,-380) were lowered 3.7–5.75.
  - The East harbor island (18780,-250) was lowered 5.5.
  - The 8 South marsh islands keep their height (the IslandPlanks route still works) and got 130 sloped Slate shore rocks.
  - 64 hidden stone footings were added under the stepping stones.
- **Piers (screenshot 10):** 15 Pier models plus PondDock were rebuilt as 14 straight piers in `MapExpansion.KuraiMapFix_20b/Piers`. Each has:
  - one deck
  - continuous rails
  - posts down to the bed
  - a 12x12 end platform with mooring posts
  - a land end flush with the shore

  The North piers had sat 0.7 below the water with a 9-stud cliff at the land end. They are now at 726.7 with an 8-step stair. The originals are in the bin.
- **Props in cliffs (screenshot 12):** 38 objects were moved clear:
  - North PassTrail torii (10122,7030), moved 9 studs
  - Stonepine gate (17913,-2050)
  - 11 Harbor LanternStands
  - North and Steamvale WaysideShrines
  - 11 stone lanterns that were buried in RimRocks
  - 4 Leaf Towers, the Outpost Greenhouse (moved 56) and others

  1 LanternStand that was fully inside a column was binned. Left alone: 46 fence pieces touching cliffs, 6 Mistwatch towers built into the wall on purpose, 1 bench.

## 7. Zones (helper agent)
- **Before:** 70.6% of walkable sample points (60-stud grid) were inside a zone.
- **After:** 100%.
- **What was added:** 32 fallback tiles at Y 2990–2996, so the specific zones still win. They reuse existing names: Northern Wilds, Eastern Lowlands, Southern Reaches, Northeastern Highlands. There is also a Pass Meadow extension. All are in `Areas.KuraiMapFix_Zones`.
- **No new names**, so `ReplicatedStorage.Location` doesn't need a new entry.

## How to undo
- **Stairways:** move `ValleyStair_5/7/12/13/19/20` back from `ServerStorage.KuraiMapFixRemoved` to the parent in `KuraiMapFix_OrigParent`.
- **Shifted models** (stairs 1, 18, 22, South CliffStairway, Leaf Tower, campfires): `PivotTo` the CFrame stored in `KuraiMapFix_PrevPivot`.
- **Posts:** restore `KuraiMapFix_PrevSize` and `KuraiMapFix_PrevCFrame`.
- **Added parts:** delete
  - `MapExpansion.KuraiMapFix_20b_HoleFills`
  - `MapExpansion.KuraiMapFix_20b_Misc`
  - the `KuraiMapFix_BottomWalk` / `KuraiMapFix_TopWalk` folders and `GapPlank` inside the stair models
  - the helpers' `MapExpansion.KuraiMapFix_20b`
  - the `KuraiTreeJump` folders
  - the new parts in `Areas.KuraiMapFix_Zones` (they have `KuraiMapFix_Note`)
- **Helper moves:** `KuraiMapFix_PrevCFrame` / `KuraiMapFix_OrigPivot`, and `KuraiMapFix_Lowered` (the drop) on the islands.
- **Anything else:** search for the attribute `KuraiMapFix` with value `2026-12-20b`.

## Open items (not fixed)
- **ShaleQuarry water box.** The top-level `Workspace.Water` (15471,-365,2977, 1455x301x828, rotated 37°, collidable, opaque) belongs to the original map. Underland valley floors at -360 run into and under it, and ValleyStair_5 crossed its face (removed).
  - **Effect:** the valley in that corner meets a blue glass wall, which is probably the screenshot-3 pocket.
  - **Owner's choice:** shrink or move that water box, or wall the valley off there. I didn't change an original-map water part.
- **ValleyStair_13 / 19 removed.** The 173 floor near 17490,850 and the 280 floor near 11440,7160 may now have no stair access. If players need them, the stairs must be rebuilt somewhere clear of the Border walls.
- **The remaining ~850 closed cavities** under the plateaus are only closed off, not filled.
- **Visual check needed.** None of this was checked by eye or by walking, because Studio stayed in Play mode.

## Walk-test list
1. Stairway_MistwatchYard: from the Islet1 top (13422,584,5410) north onto the new walkway, then up to the yard (13402,734,5575).
2. ValleyStair_11: from the bottom (16697,-39,4176) to the top, then across the new walkway to the cliff top (16881,294,4098).
3. ValleyStair_21: the top landing (12157,763,5975). Walk off its north and east edges; there should be no slit.
4. ValleyStair_4: the top (14810,533,5031); gap plank on the +z side.
5. ValleyStair_1 at its new position (12176,~700,5234): headroom under the Mistwall.
6. ValleyStair_18 (13590,~510,5349) and ValleyStair_22 (16640,-140,4202): no rock in the walkway.
7. South CliffStairway (11013,198→528,-5428): the even flights no longer scrape the cliff.
8. Look along any long stair (ValleyStair_15 at 16015,4129, QuarryFace at 16762,2883): posts reach the ground or the flight below, and none hang or poke through.
9. Holes: BambooHollow 11756,794,8200; GorgeLower 16340,294,4180; Mistwatch Bailey seams around 12200,764,5968. You should not be able to fall through.
10. Mistwatch wall: Leaf Tower near 12377,776,6178 is clear of the wall.
11. Campfires: 16418,177,-3131 and 9368,237,5155.
12. Tree-jump chains:
    - North 9185,736,7543
    - South 12400,499,-6549
    - East 16726,303,-138
    - Pass 15424,419,-627
    - Underland 12173,643,6243
    - Steamvale 15308,536,5029
    - Shale 16696,296,4074
    - Bamboo 11880,796,7893
    - Mistwatch 12669,806,5837
13. Islands, piers and props:
    - North island 8966,727,7888 → 8905,728,7906
    - IslandRest 15818,398,-943
    - Harbor pier 18518,185,80 → 18628,185,80
    - North pier stairs 9152,734,7862
    - PassTrail torii 10122,226,7021
