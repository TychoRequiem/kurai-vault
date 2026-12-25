# Region: Leaf (first new region)
**Where:** `Workspace.KuraiRegions.Leaf`, centre (0, 300, 24000), ground y = 300, 900 x 900 studs, own Terrain inside that box only. Old map, scripts, UI and Lighting untouched.

**What:** walled village in the old Leaf style (cream plaster, maroon/navy bands, drum towers with tiered roofs, flat blocks with water tanks, canal with capped walls, utility poles). South gate, main street with 4 shops, market square, mission office (walk-in), academy (walk-in) + training yard, canal with 3 bridges, 4 empty plots, forest, cliffs. Landmark: **the Fallen Elder**, a storm-felled giant tree that rooted again at both ends and arches over the square, with a bell and one lantern per missing traveller.
**Exits:** East Road ends at a closed toll gate in a pass; North Pass ends in a dark tunnel. Both signposted.

**Folders:** Buildings, Walls, Ground, Nature, Props, Lights, Collision (invisible simple blocks; meshes do not collide), Markers, Plots.
**Kit:** `ServerStorage.KuraiLeafKit` (Masters = clean pieces to clone; SrcHelper / SrcTerrain = StringValues with the build code). Sources: `world-art/leaf/` (tex.py, lib.py, houses.py, env.py, export.py).
**MaterialVariants added:** KR_Cobble, KR_Dirt, KR_MossRock, KR_Timber, KR_Plaster. No global material override.
**Assets (group 10611047):** kit models 119846618330733, 101136920611399, 92333249484476, 120341339392903, 126036877322158. One spare image upload: KR_old_timber_color (first upload test, unused).

**Markers:** Spawn_Leaf x6, MissionBoard, TrainingBoard, Shop_1-5, NPC_1-10 (1 = mission clerk, 2 = academy teacher), Mission_Delivery / Gather / Patrol / Escort / Defend / Hunt / Rescue / Training, Exit_East, Exit_North, Plot_1-4.
