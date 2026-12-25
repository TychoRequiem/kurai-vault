# Leaf 43 and 44: skirt, dress and apron as moving cloth, 2026-12-25
**Modelled offline, not in Studio, nothing uploaded.** Picture: `progress/clothing/leaf-43-44-moving-wip.jpg` (before and now: standing, sprint; dress alone, apron over Leaf 2, slide).
Standing look kept: same length, distance from the body, painting and stitches, read from the present sheets l43, v44, s44. No new sheet.

| Part (all on the Torso) | Triangles | Bones | Sheet | Part centre (offset) |
|---|---|---|---|---|
| SkirtFrontR / SkirtFrontL | 338 each | 8 each | l43 | .6705, -1.3775, -.4235 / -.6711, -1.3775, -.4213 |
| SkirtBack | 548 | 14 | l43 | -.0007, -1.3775, .4197 |
| SkirtVeil (still, new shape) | 140 | 0 | l43 | 0, -1.0703, 0 |
| WrapSkirtFront | 796 | 11 | v44 | -.0048, -1.3900, -.3102 |
| WrapSkirtBack | 464 | 8 | v44 | -.0019, -1.3900, .5050 |
| LinenApron (new shape, pocket on it) | 638 | 11 | s44 | -.0049, -1.2600, -.3106 |
| DressVeil (still, new shape) | 140 | 0 | v44 | 0, -1.0703, 0 |

**Whole look:** 43: 11,110 (was 10,916, +194). 44: 8,582 (was 8,954, -372). Dress worn without the apron: +259. Each outfit 3 panels, 30 bones.

## How it is made
- **43:** opening in the middle of the front, as drawn; it starts under the sash. Two front halves and one whole back, meeting on the side seam that was already painted. The top .125 stays still under the sash.
- **44:** front and back meet .2 behind the middle of the side, exactly under the side edge of the apron. The present painted side seam stays on the front panel.
- **Apron is NOT one part with the dress:** a part has one colour and one sheet, and dress and apron have their own dyes. Instead the apron has the same rows, columns, weights and bone places as the front of the dress, .03 further out. So both make the same movement and cannot cross. The same LinenApron serves over other clothes: no second version, no swap, no hide rule between the two.
- **Veils:** now a round shell about the hip joint, so legs come out of it cleanly.

## Which item shows what
| Item | Kit now |
|---|---|
| longskirt | WaistWrap, SkirtFrontR, SkirtFrontL, SkirtBack, SkirtVeil |
| wrapdress | WrapDress, WrapSkirtFront, WrapSkirtBack, DressVeil, DressSleeveR, DressSleeveL |
| workapron | ClothBelt, ClothBeltWide, LinenApron, ApronBow |
| clothbelt | unchanged |

Item ids, dyes, `Fixed` and looks stay. ApronBow, belts, WrapDress and sleeves are not touched.

## Bones (torso space, studs; unrotated; + about X = forward)
`X_root` (part centre, no weights) > `X_hold` (still) > `X_c1_r1` > r2 > ..; other columns hang from hold too. Move only c_r. All numbers, also in part space: `models/leaf43m_bones.json`, `leaf44m_bones.json`.

| Part | Prefix | Columns x | Rows y | z of the rows | Tail |
|---|---|---|---|---|---|
| SkirtFrontR | SFR | .85, .30 | -.78, -1.22, -1.66 | -.5886, -.6565, -.7344 | .44 |
| SkirtFrontL | SFL | -.30, -.85 | same | same | .44 |
| SkirtBack | SB | .5, 0, -.5 | -.78, -1.11, -1.44, -1.77 | .5886, .6372, .6951, .7541 | .33 |
| WrapSkirtFront | WF | .5, 0, -.5 | -.66, -1.20, -1.74 | -.5838, -.6455, -.7155 | .54 |
| LinenApron | AP | same as WF | same as WF | same as WF | **.54** |
| WrapSkirtBack | WB | .5, 0, -.5 | -.74, -1.44 | .5894, .6780 | .84 |

The back of 44 has only 2 rows, to stay within 30 bones. A third row makes it hang softer: `rows=3, step=.51` in `SPEC` of `moving_4344.py` and build again (33 bones).

## MUST change in ClothMotion.luau (not mine, not edited)
The entries for all six panels are already in it. **Add `Tail = 0.54` to both `WrapSkirtFront` and `LinenApron`.** Without it the script reads the tail from each part's own hem; the apron is shorter, so its last bone turns differently. Measured: apron through the dress at 3 points in the sprint, 7 in the slide, 11 in the high kick. With it: none in any of the six poses, least room .005 (high kick), .019 or more in the others.

## Left for Studio
1. **Backups first.** Upload `models/hq_m43.glb` and `hq_m44.glb` (veils) and the six panels as `hq_m43_<part>.fbx`, `hq_m44_<part>.fbx`; check bones and places. Use the image ids in the notes of 43 (l43) and 44 (v44, s44).
2. **Kit:** add the five new parts, replace SkirtVeil, DressVeil and LinenApron. Panels need attribute `Part` = the full name, with R or L.
3. **Take out of the item lists:** LongSkirt, SkirtTailR/L, DressHip, DressTailR/L, LinenFlapR/L. Leave the old parts in the backup.
4. **Catalog.Hides** (search main for every old name; my list comes from the copies on disk):
   - What hides LongSkirt or SkirtTailR/L must hide SkirtFrontR, SkirtFrontL, SkirtBack and SkirtVeil together: WrapDress, DressTail, the list of Leaf 46, and the loop for Trouser / SplitSkirtLeg.
   - SkirtFrontR gets the lists of SkirtTailR and SkirtTailL together; SkirtTail lists go.
   - WrapSkirtFront gets the lists of DressTailR and DressTailL together, with the four names of 43 for SkirtTail.
   - LinenApron gets the lists of LinenFlapR and L, and keeps WideTail. The `apron` list becomes LinenApron, ApronBow.
5. **KuraiClothFar, LARGE:** SkirtFrontR, SkirtFrontL, SkirtBack, WrapSkirtFront, WrapSkirtBack instead of SkirtTail, DressTail, LinenFlap. LinenApron stays.
6. Look once at sprint, slide and kick, motion check once.

## Checked
- FBX and GLB loaded again in Blender: all bones there, right parents, places within .0001, at most 4 bones a point.
- Poses: the sums of the cloth script copied by hand to Python (`sim_4344.py`, version of the end of this job) with **my own leg angles**, not the real animations. In walk and sprint: no trousers or skin seen through the cloth in the pictures. Against the bare leg box a few points dip in at the hinge or side, at most .06.

## Small faults
- **Slide with a leg turned outwards, 44:** the dark trousers cut through the apron in a line. With the leg straight ahead it is clean in the pictures.
- High kick: front cloth runs into the thigh at the hinge (up to .49); on 43 this hardly shows, same colour as the trousers.
- Standing: front and back sway a little apart, so a thin line can show at the side.
- In a sprint more of the trousers shows at the side than before, because the cloth now opens there.

**Not checked:** everything in Studio, other dyes, small body, thigh gear, belts other than these, mixes except the apron over Leaf 2.

**Files** (`world-art/clothing/src/`): `moving_4344.py` (build), `sim_4344.py` (poses), `gap_4344.py` (room apron to dress), `fbx_4344.py`, `look_4344.py`, `look_m43*.json`, `look_m44*.json`, `shot_4344.ps1`, `pic_4344.py`. Old sources and models unchanged. Order: moving, sim, fbx (Blender), shot, pic.