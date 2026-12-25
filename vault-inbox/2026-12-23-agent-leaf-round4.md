# Leaf round 4 (2026-12-23)

Sheet: `world-art/leaf/leaf-round4-2026-12-23.jpg`. Per row: column "fixed" in `world-art/leaf/inspection3-2026-12-23.csv`.

**Backup:** `ServerStorage.KuraiLeafReplaced_2026-12-23.round4`: moved items have `OrigPath`, copies `Copy`, terrain regions `terrain_north/pass/mist4/village` have `Corner`. Things moved in place have `OrigPivot`/`OrigScale` (7 trees, 1 bush, 2 shrubs, washing line), `OrigBrightness` (3 academy lights), `OrigW` (waterfall), `OrigText` (2 labels).

**New (all under `workspace.KuraiRegions.Leaf`):**
- `Scenes`: SchoolGarden, HallDelivery, WellYard, CanalMooring, TeaCorner, LowPlanting (50 plants and stones). Existing models only, no figures, standing room left.
- `Walls.NorthPortal`: rooftile, roofbeam, roofwall, bracket, brace. East gate and east pass: `doorplank` doors.
- `Landmarks.terrace.quoins`: corner stones. The hall terrace had an open slit at its outer corners (found this round, not on the list).
- `Buildings.academy.academy2in.LanternTops`; waterfall `LipRocks` and three strands.
- Terrain: grass beside the north arch, sand path to the east pass, mist road through to the arch, trodden earth inside the walls.

**Measured after the last edit:** 99 new or moved models, 0 floating; all solid except the mooring rope and lantern cords (on purpose). Reachable from spawn on a walking grid: 33/33 markers (shops included), 44/44 mission spots, both boards, north gate, five places, classroom. Parts 18,118 -> 18,400 (+1.6%). Grass 25% -> 12.4% of open ground (before the low planting). Tree crowns through roofs or walls over 0.5 stud: 0.

**Playtest:** (06:12-06:20, one; saving and travel gates off, both back on, lock removed.) Walked with pathfinding at raised speed: the five places, plaza, north gate into the tunnel, east gate, east road, east pass, mist road to the arch: all reached. Sat down in a classroom seat. Ran against the new props in the five places, 66 runs, no pass-through; not tested: one crate in the delivery scene (no room), boat, toys, small clutter, low planting. Player values at the end the same as after loading. Console: only missing or unapproved asset ids, no script errors in the client log.
**Found by the test and fixed:** a pocket inside the workbench model where the player got stuck (invisible `solid` block in all 5 workbenches; canal to garden and back walked again after the fix). Fixed after the test and only looked at: earth bulging through the north tunnel wall (backup `terrain_northarch`), sand through the lowest step of the mist arch.

**Open:**
- Server log not read separately, live store not read back, frame rate not measured, other players not tested.
- `StarterGui.SkillTree` has the text "Great Fire Annihilation" in 5 hidden templates (HoverCategory, HoverInfo, HoverInfo2, HoverInfoo, CategoryInfo); "Kaguya" is still a clan value in `StarterCharacterScripts.AppearanceHandler`. Not changed.
- Not done: no townspeople (own system), mission office and tea-house rooms still bare (row 18). East edge rock (row 16) unchanged: no smearing seen from the walkable side.
- Capture tip: terrain and lights draw at low detail just after a camera jump; wait 4 s (7 s indoors) before judging.
