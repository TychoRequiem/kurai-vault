# Leaf indoors: floors, invisible collision, stairs (2026-12-23)
Leaf v214 saved, not published. Sheet: `world-art\leaf\indoors-2026-12-23.jpg`. Check script for Sand and Mist: `tools\walkscan_indoors.luau` (compares solid with visible triangles).

**Hokage's office**
- `tower.grand.stone` filled the hall at 317.6 (floor 315.04); `grand.timber` blocked the top of the stairs; `grand.plaster` filled the whole upper floor. Collision off on these, `grand.trim`, `in_hall.*` and part of `kagehallin.*`; boxes for the furniture, one ramp for the stairs.
- Stone rim cut open across the door (mesh 97040024613447), two doorsteps removed, flat stone threshold, carpet runs through.
- Stairs lead to the landing and the leader's room (both already existed).

**Others:** inn, bath, tea, cloth, herb: collision of the `in_*` timber/trim meshes off, simple boxes instead. Academy: 28 invisible cubes removed. 3 invisible PropCol without an object removed. `tf_shelter`: precise collision.

**Undo:** `ServerStorage["KuraiWalkFix_2026-12-23"]` (OldValues, RemovedParts, attributes How and Added).

**Played (one test, about 3 min):** street, front door, hall, round the desk, up, leader's room, down; academy classroom. Feet 0.08 to 0.13 below the solid floor everywhere on the flat.

**Follow-up (later the same day, v214):**
- Stone plinth reaches the ground all round the main building and both side towers (meshes 78596407009562 and 127607242219607); 0 red strips by rays every 3 degrees.
- Townspeople were never broken: 37 loaded, 20 drawn at once (`MaxShown`). The first test counted Humanoids, and these people have none.
- Bath house and inn: `shop3.timber` collision off, boxes for floor, counter and porch posts. Played: both doors straight, from left, from right and past the post, plus the tea house; all reached.
- Invisible walls: precise collision on 15 `*_detail.timber` (alley at (28, 24162) included) and 31 graveyard/woodpile/rack meshes; 6 market stalls block only at the table. Checked by rays; the graveyard, woodpile, rack and stall changes were made after the playtest.
**Open:** the street scan also hit small invisible boxes round carts, benches and posts (`Collision.PropCol`, mostly 2 to 7 studs) and the bridge and stair rails; not looked at one by one. Trees left alone.
