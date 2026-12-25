# Leaf 43 and 44: skirt, dress and apron as moving cloth, 2026-12-25
**IN main's Edit since 22:40 (tag KuraiLeafCloth). Not saved by me, not published, no play test.** Pictures: `progress/clothing/leaf-43-44-moving.jpg` (before and after, standing and sprint), film `leaf-43-44-moving.mp4` (12.5 s). Offline stage: `leaf-43-44-moving-wip.jpg`.

## In main
| Part | Model | Bones | | Part | Model | Bones |
|---|---|---|---|---|---|---|
| SkirtFrontR | 112216088048720 | 8 | | WrapSkirtFront | 94013557711586 | 11 |
| SkirtFrontL | 124342513455128 | 8 | | WrapSkirtBack | 110750552493711 | 8 |
| SkirtBack | 126843210053870 | 14 | | LinenApron | 130888758664930 | 11 |
| SkirtVeil | 99349090565240 | 0 | | DressVeil | 78284381232664 | 0 |

- No bone missing, all panels attached. Maps are the ones already in use, no new pictures.
- **Catalog:** the three item lists as below; 461 ids before and after, dyes and names the same, no look loses a part (196 looks compared). Hide rules as below. Difference: whoever hides one part of the skirt of 43 now hides all four. The rule that takes off the dress of 50 under whole skirts is a fixed list now, or every coat tail would have taken it off too. The apron still leaves the shirt of Sand 53 on.
- **KuraiClothFar:** the five new names in LARGE; SkirtTail and LinenFlap out.
- **ClothMotion, changed:** `Edge = 0.05` (was .3) for SkirtFrontR/L, WrapSkirtFront, LinenApron. With .3 the top edge rode over the belt in a sprint and half the belt was gone. Now belt and sash stay whole, no leg through in the sprint pictures, high kick no worse. Same change in `cloth-motion/ClothMotion.luau`.
- **Triangles counted in Studio:** 43 11,810 with the neck headband (was 11,616), 44 8,582 (was 8,954).
- **Motion check, 312 moments each:** skin 0 for both, the same numbers as before the change (it sees panels standing still).
- **Undo:** `KuraiCombatOld.<Name>_leaf4344cloth_2026-12-25`: KuraiClothingCatalog, KuraiClothMotionModule, KuraiClothFar (switched off: switch on). Put the 11 old parts of `KuraiKit_leaf4344cloth_2026-12-25` back in the Kit, each with the tag `KuraiCloth`, and remove the 5 new names and the new SkirtVeil, DressVeil, LinenApron. If somebody edited the scripts later, take out only what is listed here.

## Faults seen in Studio
- **Sweep kick:** the body turns so fast that skirt, dress and apron fly up over the chest for a moment (seen at .35 and .5 of the clip; the dress of 44 up to the face). Sand 7 does the same, so it is in the cloth script, not in these models. Not changed.
- Slide: front cloth flies up, dark trousers show (44, and the apron over other clothes).
- High kick: 44 shows trousers at the belly, cloth crumples.
- Sprint: more trousers at the side than before, because the cloth opens there.
- Apron over Leaf 2 and over Sand 53 (shirt and trousers): right in standing, walk, sprint.

**Not checked:** real players and play test, clothing screen, other dyes, small body, thigh gear under the skirt of 43 (only two pouches are hidden, as before), far version, hide rules by eye.

# The models (offline stage)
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

## Tail .54 for WrapSkirtFront and LinenApron: is in main
Without it the script reads the tail from each part's own hem; the apron is shorter, so its last bone turns differently and the apron went through the dress.

## Hide rules, now in main
- SkirtFrontR has the lists of SkirtTailR, SkirtTailL and LongSkirt together; WrapSkirtFront those of DressTailR and L; LinenApron those of LinenFlapR and L.
- Old parts out of the Kit: LongSkirt, SkirtTailR/L, DressHip, DressTailR/L, LinenFlapR/L (in the backup folder).
## Checked offline
- FBX and GLB loaded again in Blender: all bones there, right parents, places within .0001, at most 4 bones a point.
- Poses: the sums of the cloth script copied by hand to Python (`sim_4344.py`, version of the end of this job) with **my own leg angles**, not the real animations. In walk and sprint: no trousers or skin seen through the cloth in the pictures. Against the bare leg box a few points dip in at the hinge or side, at most .06.

## Small faults seen offline
- **Slide with a leg turned outwards, 44:** the dark trousers cut through the apron in a line. With the leg straight ahead it is clean in the pictures.
- High kick: front cloth runs into the thigh at the hinge (up to .49); on 43 this hardly shows, same colour as the trousers.
- Standing: front and back sway a little apart, so a thin line can show at the side.
- In a sprint more of the trousers shows at the side than before, because the cloth now opens there.


**Files** (`world-art/clothing/src/`): `moving_4344.py` (build), `sim_4344.py` (poses), `gap_4344.py` (room apron to dress), `fbx_4344.py`, `look_4344.py`, `look_m43*.json`, `look_m44*.json`, `shot_4344.ps1`, `pic_4344.py`. Old sources and models unchanged. Order: moving, sim, fbx (Blender), shot, pic.