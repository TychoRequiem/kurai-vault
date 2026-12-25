# Sand, looking round MIDDLE and WEST (item 50): hall square, tea house, clinic, dojo, puppet house, training ring, shops

Sand (98054327347819), edit mode, saved v182, not published, no playtest. Picture: `progress/villages/sand-look-west.jpg`.

**Undo.** Originals: `ServerStorage.KuraiCombatOld.SandLook2_2026-12-25` (+ `_meshtool`, the mesh editing tool, not used by the game). Moved: `OrigPivot`. New mesh: `SandCheckMesh` = old MeshId, `SandLook2Size`, `SandLook2CF` = old size and place. New rugs: `SandCheckNew`; old rug parts hidden or cut out of the mesh.

**Fixed** (62 parts got a new mesh, uploaded to the group)
- **Wall stairs (2):** steps stuck out under the side walls. **Shutters (6):** wall came through the window, moved out.
- **Great hall:** 2 wall lamps, throne lamp, book shelf, star rug and wall map were half inside the tower walls; two pillars stuck out as spikes, now inside the wall with their 2 collision blocks; flags on the sand map invisible from behind.
- **Clinic:** 2 beds and a screen stood in the round wall. **Dojo:** outer wall came through above the panelling; sand texture ran to a point. **Doors of dojo, tea house, clinic:** open corners beside the arch closed; doorways still free (ray test).
- **Tea house:** sign hung through the balcony beam. **Paper shop:** pot stood on a post. **Puppets:** faces floated in front of angular heads. **Brick yard (5):** mud pit was empty.
- **Rugs (7 houses, also the arms and cloth shops):** plain with corners, now round with star and border. **Lanterns (26) in 13 houses:** angular, now ribbed like the hall. Pots, cups, kettle and hearth rounder.

**Open**
- Light through walls, orange outside: tea house, round the back (2470, 24155) and the front windows (2440, 24190). Lighting not touched.
- Rope on the training rocks has a flat grey piece, e.g. (2350, 23986): `MODEL-BACKLOG.md` 43. Pots on the shelves still angular. Shelf in the tea house has a narrow gap. Plain signs at the tea house and dojo.
- Not looked at: back of the dojo and puppet house, west edge (x under 2340) only from the street, upper floors, closed houses, night, campfire (2475, 24010; only shows by script). Not tested in play: new meshes, moved pillar blocks.