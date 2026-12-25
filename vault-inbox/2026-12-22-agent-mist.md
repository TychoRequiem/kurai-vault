# Mist village, first full version (agent, 2026-12-22)

Place: 12222026_3 (118521070278340). Sources: `world-art/mist/`. Ledger: `world-art/mist/ledger-2026-12-22.csv`. After a compaction read `WORKBOARD.md`, this note and the ledger.

**State: full village built, place version 35, not published.** Picture: `world-art/mist/mist-village-2026-12-22.jpg`, per area `world-art/mist/mist-areas-2026-12-22.jpg`. Sources: `world-art/mist/*.py`.
Undo: version 3 (before anything), 11 (before the approved removal of the Leaf/Sand/East copies), 12 (after it), 22 (before the last rocks), 24 (before the collision fix), 27 (before the bridges), 28 (before the texture renewal). Do not go back to 29 to 34: automatic saves made during playtest 2, saving and gates may be off in them.

**Areas** (all looked at from several sides; faults and fixes in the ledger)
- Hall and terrace: round hall with 4 doors, fire, mark; open strip under the roof closed; doors were sealed by a coarse collision shape, fixed in version 25.
- Streets, high quarter, isle, harbour, terrace: 40 houses, 7 towers, shop, tea room, clinic, training hall, smithy, market, boat shed. Houses without a room are solid.
- Water: steps and ladders everywhere; 14,663 water cells checked, furthest way out 120 studs.
- Forest, shore, gorge, cliffs: 8 tree types pass `check_tree`; cliffs closed; `NoClimb` ring from 80 below to 480 above the water, 0 gaps; highest reachable place 46.
- Bridges and pier: 2 bridges and the pier stopped 3 to 5 studs before the quay, lengthened. Walk test without jumping: all 68 buildings, shrines and wells reached.
- Outside buildings: lighthouse, hut, landing shelter, 3 shrines: all KEEP (reasons in the ledger).

**Numbers**: 4,349 parts, 1,333 of them invisible collision (Sand 3,511); about 1.86 million triangles (calculated from the measured 2.06 million minus the lighter cliffs; Sand 1.85 million). Stand-ins 0. 575 ledger rows; 4 of the 40-stud cells are in no picture, all inside the cliff.

**Playtest 1** (01:18 to 01:29, version 24): arrival on the plaza ok; gate, smithy, dojo and gorge to shrine walked; swimming out by steps ok; 12 runs with jumps at the edge, 0 escapes; interior light warm; no script errors from the map. Found: hall doors sealed (fixed). Player data: saved position (3 copies) and hunger had changed; I wrote those 4 fields back to the live store once (01:30). Claude checked it at 01:43: equal to the versions of 21:53 and 00:53. Rule since then: agents never write to the live store. Gates were on; one run started about 100 studs from the gorge gate, no teleport.
**Playtest 2**: (01:46 to 01:55, version 28; gates and `SaveInStudio` off for the test, both back on, saved record unchanged). Walked: hall inside, west and north door, smithy, training hall, landing over the pier, east covered bridge, lighthouse, plaza. Not finished by the walking script (caught on bollards and parapets at corners, 1 to 3 studs from the target point): high quarter, clinic, shop, tea room, old street, wooden bridge, west covered bridge, hut. These passed only the body-size and walk checks in the edit view.
**Open**: the 3D view of this Studio window went black at about 01:38, in edit and in play; the place data is complete, reopening the window should help. So nothing after that is seen in a picture: version 35 renewed all 2,651 texture sets from 13 fresh masters because Roblox had refused some uploads (0 mismatches, 0 refusals afterwards), but look at it once. Frame rate not measurable (9 to 10 fps in a background window). The area name "Mist" was not seen in game.

**For the framework (not edited by me)**
- `KuraiTravel` region: `Mist = { Name = "Mist Village", Min = Vector3.new(4900,280,23300), Max = Vector3.new(7100,5000,24900) }`; optional `HomeByVillage` entry for Mist; arrival parts named "Mist" in Leaf and Sand; `PlaceRole` "Mist" here (now "All").
- Here: `KuraiArrivals.Leaf` and `.Sand` at the gorge, gate `KuraiTravelGates.MistGorge` (was `SandCanyon`; To Leaf, From Mist). 63 `ClanSpawn` parts moved to the plaza.

**Changed outside my own folder**: one invisible zone part `Areas.KuraiMapFix_Zones.Mist` (shows the existing area name "Mist" instead of "Wilderness"); Lighting values, Atmosphere, sky, clouds, water look, grass length (old values and children in `ServerStorage.KuraiLightingBackup_2026-12-22_mist`).

**Old-map leftovers, listed, not deleted** (descendants): KuraiOldFunctional 4,246, Map 1,045, Train 450, MissionBoard 1,008, Missions 566, Shops 240, Areas 82, TrainingBoard 270, MineStuff 86, NPCS 124, QoL 188, SkillTreea 1,317, Hiruko 63, KamuiDimension 445, .welds 74, SpawnBox at the old origin, `LeafEastPass`, empty `KuraiRegions`, loose models (Coal, Iron, Headbands, KageChair, ExperimentTube, ExperimentTable, SharkStomach).

**Rules added during the night**
- Playtest: one per finished, saved round, by the section "Playtests" in `WORKBOARD.md` (lock `tools\playtest.lock`, player data noted before, put back, compared).
- Outside buildings (owner): "any outside buildings that are not strictly for the village need to be appraised for whether they fit with the build." Few, each with a reason, village style, joined to a path or jetty, no copies side by side; ledger type `outside building` with KEEP / RESTYLE / REMOVE after looking at a picture. In doubt: nature.

- Camera (owner): "move the camera to where theyre working at all times and take screenshots for context per area from multiple angles". Before AND after each area, same positions: 4 sides at eye height, one from above, one from further away, inside if there is one. A ledger row is only done with both sets looked at. `CameraType` stays `Fixed`.
- Every Blender, texture or render run through `tools\heavy.ps1` (queue, waits for 0.6 GB free), textures one per process. The owner opened and named the place ("Mist Village"): don't open or close it.

**Decisions**
- Sea and canals are Terrain water: `KuraiWaterWalk` works on terrain water only.

## Tree rule (coordinator, 22 Dec; applies to every tree type in Mist)
Leaf's giant_c has a floating crown (trunk 1.4 studs short), giant_a and giant_d are suspect: do not take these meshes over. Per tree type, checked by script (`check_tree`) BEFORE any copy is placed: trunk runs well into the top crown; every separate leaf clump has a branch at least 2 studs into it; no flat sawn-off ends in sight; no loose leaf cards beside the crown.