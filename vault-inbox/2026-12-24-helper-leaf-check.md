# Leaf check (item 50), Helper C

Leaf Studio only, edit mode, nothing published. Originals: `ServerStorage.KuraiLeafCheck_2026-12-24`. Everything moved carries attribute `OrigPivot`.
**Undo all moves of this round:** for each object below `PivotTo(GetAttribute("OrigPivot"))`. (Other objects in Leaf carry `OrigPivot` from older rounds: do not reset those blindly.)

## Open points (done)
| What | Fault | Fix |
|---|---|---|
| `Leaf.GateSquare.Kerb` (9) | sunk in the raised grass | up 0.03 to 0.55, one smooth line; copies in `GateSquareKerbs` |
| `Special.acafloor.wood`, `Scenes.MissionOffice.runnerEdge` (2) | tops 0.01 apart, can flicker from afar | up 0.03 |
| `WildEast.bamboo_a/b/c` (159) | leaves without texture, one bright green | leaf material SmoothPlastic -> Wood (grain reads as leaf veins), 5 leaf tints and 5 cane tints per clump. Old: bleaf 709a3a SmoothPlastic, cane 7e9642; samples in `Bamboo_originals` |
| `Outskirts.p_barrel`, `p_crate`, `p_fence` + 2 `Collision.PropCol` | lay on the river bed | barrel and crate on the bank by the boat (-104, 24558), fence joined to the other piece (-138, 24562); copies in `Outskirts_riverbank` |
| `reeds.reedhead`, all 318 copies in every region of this place | brown heads floated above the stems (fault in the model) | down 0.32 x scale; sample `reeds` |

**8 raised stones** (`Scenes.LowPlanting.rock_e`): looked at 3 so far, natural.

## Old objects of other villages far outside Leaf: who uses them (nothing moved)
Checked by name in enabled scripts, so a script that finds them another way is missed.
- **Used:** MissionBoard, TrainingBoard, Train (QoL_Server, MissionQueueSystem), Shops (QoL_Server, EconomyManager), SkillTreea (SkillTree), KamuiDimension (InsertKamui), Areas (Look, ApartmentHandler, Location, MiscHandler), PublicKitchens (ApartmentHandler), NPCS (DialogMain, TagHumanoid), Coal / Iron / Sell Ore / MineStuff (MineHandler), Scrolls (Position), Ziplines, OrochiGate 1 to 3 (SoundOpener, AkatsukiOpener, EconomyGui), Start, Katana, Water, Missions, Misc, Gates, KuraiArrivals, KuraiTravelGates.
- **No script names them:** Map (576 parts), QoL folder (117), ExperimentTube x6, ExperimentTable x4, Wooden Ladder x3, KageChair x6, Dummy x3, Hiruko, SharkStomach, SpawnBox, .welds, comber1, EXPTHINGY x7, CurseMark3, target, Headband models x29, HANDSIGNEXP x6, KetsuryuganGen, Spawns, SoundPart x2, SPAWNBOX, FarmStuff, TenroSlash, Rod. Candidates to clear, owner decides.

## Areas

### 1. Gate, inside and outside (z 24225 to 24345), done
Looked at: outside, inside, above, guard hut, both wall lanes.
**Undo for this section:** moved objects have `LeafCheckPivot` (position just before my move) or `OrigPivot`; changed materials have `LeafCheckOld` = `Material|Variant|hex`; new parts have `LeafCheckNew`.
- `woodpile.tile` (24, all of Leaf): one-sided roof, invisible from eye level. DoubleSided on (attribute `LeafCheckDoubleSided`, old value false).
- `iron` (152 meshes, all of Leaf): looked bright blue in the shade. 545862 -> 4a4744.
- `cloth`, `cloth2`, `trimcloth` (128): plain -> KR_Linen, as the rest of the village already has.
- `foil` in `jars` and `clutter` (62): plain white plastic -> plaster-like pottery (Concrete, KR_Plaster, d8d0c0).
- Both guard huts: blank notes now carry writing (4 parts `writing`, the writing of the notice board reused).
- `Nature.bush` stood in front of the notice board by the gate: moved behind it (29.5, 24275.5).
- Shrubs growing through barrels, crates, woodpiles, signposts, garden beds, the well and so on: 36 in the whole village moved 1 to 9 studs to free ground (`Greenery`, `WallGreen`, `Nature`, `GateYard`, `GateSquare`, `Scenes.GateOutside`). One could not move: `Greenery.shrub` (-231, 23879) in a woodpile. Looked at: the ones by the gate and the signpost (66, 23898); the rest not yet.
- **Open, needs Blender:** gate tower boards leave a wedge-shaped gap beside the slanted posts (`Walls.gate.timber`), you can see through it.

### 2. Main street and alleys (z 24130 to 24225), done
Looked at: street both sides, herb, weapon, tea and noodle shop inside, both alleys, roofs from above.
- `Buildings.*.pane` (36 meshes, all houses): flat navy plastic -> dark Glass with a slight reflection (34383a, Reflectance 0.06). `LeafCheckOld` ends in the old reflectance (`refl0`).
- `stall.foil` (6): jars were bare metal -> glazed pottery (Concrete, KR_Plaster, a9b8ae).
- `Props.p_barrel` + `Collision.PropCol` stood in the lane (-55.6, 24141.6): now beside the other barrel (-62.6, 24136.9), `LeafCheckPivot`.

### 3. Square with the big root (z 24020 to 24130), done
Looked at: all four sides, above, both yards beside the root, mission office inside.
- `teaseat.cloth2` (6): white umbrella ring hovered above the cloth, down 0.06 (cups go with it). `OrigPivot`.
- Looked wrong, is fine: rings in the paving (separate heights, no flicker), lantern cords (reach the bark), roots beside the washing lines.

## Still open
- Raised stones: 4 of 8 looked at. Moved shrubs: 5 of 36 looked at from close by, the rest only measured (free of props, on the ground).
- Upper floors of the shops: not checked. Whole-village material changes were judged in areas 1 to 3 only.
- Next areas: shops and drums north of the square (z 23970 to 24020), academy, canal, tower and hall, west and east quarters, graveyard and shrine yard, outskirts.

Saved as Leaf v240 (area 1) and v241 (areas 2 and 3). Sheet: `progress/leaf/leaf-check-1.jpg`.

# Round 2, Helper F

Leaf v246 (v245 = the same before the last small changes; there was no separate save per area). Edit mode, nothing published. Sheet: `progress/leaf/leaf-check-2.jpg`.

**Undo**
- Moved: `PivotTo(LeafCheckPivot)`. If there is a `LeafCheckSize` (8 kerb stones, 1 academy floor), put `Size` back first. A few shrubs already had the attribute from round 1 and go back to their place before round 1.
- Material: `LeafCheckOld` = `Material|Variant|hex` with sometimes `|refl<number>`.
- One-sided: `LeafCheckDoubleSided` (old value false).
- Terrain: `Terrain:PasteRegion(copy, corner, true)`, corner = attribute `PasteCorner` as Vector3int16. Copies: `Terrain_GateSquareKerb`, `Terrain_CanalBanks`, `Terrain_CanalWestEnd`, `Terrain_CanalEastEnd`. The two End copies were made after a read and write-back of the same ground, not before it; compared with untouched river beside it, no difference.

### 4. Leftovers of round 1, done
- **Kerb at the gate square:** a fault. Earth lay up to 0.6 over the inner side; terrain lowered there. At four measured spots up to 0.15 can remain.
- **Shrubs:** about two thirds of the first 36 now seen in pictures; all shrubs inside the village measured, none floats. Round 1 only tested the middle of each shrub, so I checked again: 5 stood on paths or kerbs, about 35 stuck in walls, trees, barrels and so on. Moved to free ground, also (-231, 23879). 9 found no room (mostly at tree roots outside the wall).
- `Nature.tree_c` (-190, 24074) stood in the middle of a path: 5.4 beside it.
- **Raised stones:** 7 of 8 seen, natural. Not seen: (134, 24069).
- **Shop upper floors:** no rooms there, closed above the ceiling (measured with rays).
- **Materials of round 1:** right in the areas visited. Same faults fixed where round 1 missed them: 33 pipes/brackets (`iron`) and 26 wall units and boxes (`foil`) in `HouseDetail` to Metal, iron inside the shops, cloth in tea, noodle and `goods_b` to KR_Linen, 6 navy panes (tower, graveyard, training gear, fisher hut) to glass.

### 5. Shops and drums north of the square, done
Looked at: both sides, canal side, above, bath house inside, cloth shop and inn inside.
- **All 4 townhouses:** path and planter did not match the door (path ended at the wall, planter stood before the door). Path, side stones and planter moved; 8 kerb stones resized; barrel and its collision at (205, 24044) moved 2.6.

### 6. Academy, done
Looked at: four sides, training yard, hall, one classroom from close by, the other from afar. The upper floors were not looked at.
- Corridor: two dark floor patches with boards the wrong way (`acafloor.wood`, `HallFloor`): turned and coloured like the floor.
- Blackboards were grey glass (fault from round 1's pane change, which also hit them): now matt dark green.

### 7. Canal, done
- **Earth banks came through the canal walls** in many places, both sides. Cause: the terrain under the paved walks sloped into the canal. Terrain taken away under the paving only (x -212 to 212 north side, -220 to 220 south side). Checked with rays: the paving still carries you everywhere.
- 91 stone faces of canal, posts and wall piers double-sided: from the corner gardens you looked through them.
- **Open:** earth bank inside the canal at the west end, north side (x -240 to -212): the garden above has no paving, so removing it would leave a hole.
- **Open:** outside the west water gate the water shows a gap from about 30 studs away, gone from 19. Looks like Roblox's coarse water at a distance; not proven.

### 8. Tower and hall, done
Looked at: front, both sides, back, above, hall, landing, office. No rooms above the office. The side wings were seen from outside only.
- Lanterns and lit windows (`grand.paper`, `kagehallin.paper`): plain plastic -> KR_Linen, warm.
- **Open, needs Blender** (in `MODEL-BACKLOG.md`): black gap between hall floor and front wall on both sides of the door; dark points of the outside posts stick through the wall; two benches run through pillars. Same for the academy name board: its lines are broken.

### Still open after round 2
- Not looked at: most of the about 35 shrubs moved in the second pass (measured only), noodle, herb and weapon shop after the cloth and iron change, graveyard and play yard from close by.
- Tea house and inn are much darker inside than the bath house and cloth shop. Lighting is approved, so not touched.
- Next areas: west and east quarters, graveyard and shrine yard, outskirts.

# Round 3, Helper G

Edit mode, nothing published. Undo as in round 2, plus: whole objects taken out are in `ServerStorage.KuraiLeafCheck_2026-12-24` (`CanalPosts_double`, `Planters_plain`), attribute `OldParent` says where they belong. Lowered shrubs: `LeafCheckSink` = the step of this round.

### 9. Canal: can you get out? Yes, done
- Water 3 deep (surface 294, bottom 291), paving 300.3, wall top 303.7. A jump from the bottom reaches about 300.6 (power 50, gravity 130), so not over the wall. Water walking from Chunin: about 303.6, also just too low.
- **Two stone stairs already lead out**, both on the north side, x -106 to -87 and 85 to 106. They start under water, every step 0.95 high, body fits everywhere, opening in the wall is free. Tested with a character-size box over the whole length: no bridge, boat or post cuts the canal in two, so every stretch reaches a stair (furthest: west end, 158 studs). Nothing added. Not walked in a playtest.
- 3 double wall posts, 0.6 apart, stuck in each other: the extra ones taken out.

### 10. West quarter and shrine yard, done (v248)
- **Shrubs hovered:** in the model the leaf tips hang lower than the rim. 228 of 273 lowered (0.25 on average), whole village.
- **Water that round 1 turned into dark glass:** 6 (tea, weapon and herb shop, bath house buckets, training barrel, graveyard buckets): water colour again. Nothing else wrong among all glass parts.
- **Paper windows and lanterns** (83, whole village): plain plastic -> KR_Linen, as round 2 did at the hall.
- Toys in the play yard were half in the ground: up 0.13.

### 11. East quarter and graveyard, done (v250)
- Big tree (140, 24181) stood in the middle of the south lane: now at (179.5, 24189.5).
- **All 4 tall houses:** path ran to the window, not the door: path, kerbs and joint stones 6.5 aside. At (158, 23816) a woodpile with a cat stood on that path: beside it now; jars and 2 shrubs moved along.
- Stone troughs at shrine and graveyard: water lay on top like a board, now level with the stone.
- Flower box by the tea corner (107, 23869) was plain green balls: replaced by the village's own box.
- **Open, needs Blender:** air units, meter boxes and drain pipes of `HouseDetail` (`townhouse_detail`, `block_detail`) hang partly over windows and shutters.

### 12. Leftovers of round 2, done
- **Moved shrubs (70):** 34 in pictures this round, all stand right; the other 36 only measured.
- Last raised stone (134, 24069): natural.
- **Academy upper floors and side wings of the hall:** no rooms, empty shells. No stairs or door found (rays in 12 directions per wing, not every angle).
- Noodle, herb and weapon shop: cloth and iron look right.
- Wall roof tiles came through the two big pillars beside the hall terrace (78 and 118, 23745): plaster 0.25 wider per side, `LeafCheckSize`.
- **Water gap at the west gate (open in round 2): no fault.** Studio still loading the ground; a second picture from the same camera is whole. Judge ground and water only on a second picture.

### 13. Outskirts, done (v252)
Looked at: road, bridge both sides, fisher hut, camp, signal tower foot, Mist tunnel, old gate, cart, river, both sides outside the wall. The rest of the forest only measured (about 700 trees, rocks, shrubs, weeds).
- Fisher hut: two front posts ended 1.4 and 2.9 above the bank: a rock from the village's own set under each (`LeafCheckNew`).
- 4 trees, 2 logs, 2 shrubs on slopes showed air underneath: lowered 0.4 to 1.2. Stone lantern at the old gate stood over the edge: 2 aside.
- **Not settled:** the measurement also names a fern (281, 24567) and a tree (255, 23603), both at steep rock; not found in the pictures.

### Second scan (whole Leaf village)
FLOAT 2: boat and bridge, both over water, on purpose. SUNK 0, DUP 0, FLICK 0 (first scan: kerbs, academy floor, runner). Without texture: 218 kinds (250 before the paper windows): iron, bronze, reeds, small flowers, on purpose or too small to matter.

### Undo, extra for round 3
- Shrubs moved in an earlier round go back to their place before that round with `LeafCheckPivot`. Only this round's lowering: move up by `-LeafCheckSink`. 8 of them were first lowered 0.25 more, without that attribute.
- Water parts: `LeafCheckOld` on the 6 small panes is still the value from before round 1; round 1's dark glass was 34383a, Reflectance 0.06. Their transparency was 0, now 0.15; troughs were 0, now 0.35.
- `LeafCheckNew` parts: remove.

### Still open after round 3
- Needs Blender (`MODEL-BACKLOG.md`): 38 gate towers, 39 hall, 40 academy board, 41 wall units over windows.
- Earth bank inside the canal, west end north side. Tea house and inn darker than the other shops (lighting approved, not touched).
- Not walked in a playtest: canal stairs, new paths at the tall houses.

Sheet: `progress/leaf/leaf-check-3.jpg`.
