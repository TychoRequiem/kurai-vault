---
tags: [agent, leaf]
date: 2026-12-23
---
# Leaf, round three

Sheet: `world-art/leaf/leaf-round3-2026-12-23.jpg` · Leaf v126 · CSV column "after round 3"

- **Built:** `Leaf.GateSquare`; `Walls.NorthPortal`; `MistRoad.MistPortal/Lining/Floor`; `East.Pass.PassTunnel/PassDoor`; `Special.hallsteps`; `Landmarks.tower.hallskirt` (skirting and ceiling rail, second floor); `WallLane` (props) and a sand path along the inside of the wall; `HouseDetail.wallbox` x4; `Paths.SeamBand` x2.
- **Undo:** `ServerStorage.KuraiLeafReplaced_2026-12-23` (attribute OrigPath; terrain with attribute Corner). Moved models carry OrigPivot, recoloured log ends OrigColor. The last small terrain cut behind the east pass doors has no copy newer than `terrain_eastpass`.
- **Seen, nothing changed:** academy, noodle, weapon, tea, cloth, inn, bath, herb house, hall ground floor, WildEast (3 views), map edge (3 views).
- **Checks after the last edit:** parts 18,118 (was 17,824, +1.6%, including anything the missions agent added); 835 village models tested for solidity, 59 hits were low planters/clutter below the test ray, those do have collision; 300 trees, crowns on trunks, 1 trunk about 0.6 above terrain at (255,23602), left; 10 interiors no open roof or floor; 23,632 edge rays, 0 open; walk graph 99,021 points, 2 points outside at (960,24075-24080), a ray running exactly along the seam of two invisible walls. Floating check: only my new models and the wall planting (170), 0 floating.
- **Playtest (04:32, one):** saving and travel gates off, both back on, lock removed. South gate, mist tunnel, north tunnel, hall stairs: all points reached, also at normal speed after Play; east pass reached before Play only. Dash (Q) and double jump at the wall: no pass-through at the one place tried. Resting at the hearth starts. Player values identical before and after in the session.
- **Not proven:** that the hearth itself heals (health jumps to full everywhere in this test, probably `ClassService`); climbing over the wall elsewhere; frame rate; the stored player data was not read back. On the wall path 37 of 48 points were reached in a straight line; the other 11 were not looked at one by one (houses, trees, graveyard, river and climbing wall stand there).
- **During the test** the scripts named in WORKBOARD at 04:08 could still post webhooks; not blocked.