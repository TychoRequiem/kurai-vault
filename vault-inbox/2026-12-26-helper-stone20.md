# Stone 20, garments (maroon shoulder cape with hood, mustard wrap tunic), 2026-12-26, stone-20
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-20-wip.jpg` (drawing, front, side, back, walk, sprint three times, slide, tunic without the cape, close views). White preview light; colours are the start values of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneCape (cape body, hood, cord with toggle) | Torso | 2,364 | #5f3944 |
| StoneCapeArmR/L | arms | 680 each | #5f3944 |
| StoneWrapTunic (body to the hinge, collar) | Torso | 1,788 | #8c7c4e |
| StoneWrapTunicFront, StoneWrapTunicBack (**with bones**) | Torso | 416 each | #8c7c4e |
| shared: NightSleeveR/L (v09) | arms | 496 each | #463c38 |
| shared: MistWaistWrap | Torso | 342 | #5f3944 |
| shared: SandGatherHip, SandGatherLegShortR/L | Torso, legs | 440, 492 each | #463c38 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #463c38, #303136, skin |

**Own parts 6,344; whole look 10,852; one new 1024 sheet v20; 2 panels, 22 bones.** Free on the sheet (2048 numbers): x 1450 to 2048, y 1574 to 2048. Drawn: `sand48_shirt` in #463c38, `leaf43_pants` in #463c38. Painted, not dyed: toggle, cord, and the light stitches of the cape.

**Files** (`world-art/clothing/src/`): `stone_20hd.py`, `skirt_20.py` (bones), `skirt_fbx20.py`, `gen20.py` (part list; `slots` adds the slots, not done), `looks20.py` (writes `look_t20.json`, `look_t20z.json`, `look_t20c.json` for `look_s52.py`), `pic_t20.py`, `build_t20.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t20,t20z,t20c`. In `models/` (this PC only): `hq_v20.glb` (still parts), `hq_v20_stonewraptunicfront` / `_stonewraptunicback` `.fbx` and `.glb`, `hq_v20_*_1k.png` (colour = `color_game_1k`), `stone20_parts.json`, `stone20_bones.json`.

## How the cape stays clean with swinging arms
As Leaf 42 and 45: a torso part and one part per arm, no bones. All read the same shape and painting, so the seam does not show at rest. The torso part runs on .22 over the arm with a rounded lower corner, and each part ends in a closed round shoulder inside the other. No holes in walk, sprint, slide.

## Moving panels: 3 rows, 11 bones each
Layout of Mist 15, but **hinge at y -.50, exactly under the sash**. `SWF_root` > `SWF_hold` > `SWF_c1_r1` > `r2` > `r3`; c2, c3 the same; back `SWB_`. Columns x +.50, 0, -.50. Bones unrotated, at most 4 per point.

| Row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 | -.50 | -/+.5830 | +.54 | -.0364 / +.0463 |
| r2 | -.86 | -/+.6404 | +.18 | -.0938 / +.1037 |
| r3 | -1.22 | -/+.6936 | -.18 | -.1470 / +.1569 |
| hem, no bone | -1.58 | | -.54 | |

- **Part centre:** front -.0011, -1.0400, -.5466; back -.0002, -1.0400, .5367. **Size:** 2.368 x 1.08 x .493 and 2.370 x 1.08 x .473.
- Entries for `ClothMotion.Garments` (not added, not tested):
  `StoneWrapTunicFront = { Bones = "SWF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15 }`, `StoneWrapTunicBack = { Bones = "SWB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15 }`.

## Ids (nothing changed; Catalog copy of 25 December, compare with main first)
| Id | What | |
|---|---|---|
| `ridge.stone` (over) | was Ridge Coat, becomes "Hooded Cape": all six parts, tunic mustard, cape maroon | **new look, id stays** |
| `ridgeshort.stone` (over) | was Ridge Jacket, becomes "Wrap Tunic": the three tunic parts without the cape | **new look, id stays** |
| sleeves, sash, trousers, shin wraps, sandals | shared set | see [[2026-12-26-helper-stone-shared]] |

- **To decide by the main chat:** both ids are in the slot `over`, so cape and tunic cannot be two separate items there. That is why the proposal puts them together in one id. The dye would colour the cape, with a fixed colour for the tunic, as `ridgeskirt` does for its belt.
- Colour ids that must stay: own, clay, slate, rust, peat. Only own is rendered. Both were for women; without gender they are for everyone.
- Look `ridge` (starter) wears `ridge$` and changes by itself: make it the whole of 20. `ridgeskirt.stone` still uses RidgeSkirtR/L: do not remove those from the Kit.

## Room for accessories
To make: headband, sack, flask, yellow neck cloth.
- **Neck cloth:** no room between collar (radius .65, top y 1.26 behind, 1.18 in front) and hood (inside .66 to .71). It has to lie over the hood: crest y 1.20, out to .80 behind and .79 at the side.
- **Sack and flask at the hip:** hang from the sash (outside .13 off the body in x, .15 in z). Cape hem y about -.12, there .24 off the body. Anything below y -.50 lies on moving cloth.
- **Strap across the chest:** under the cape there is about .06 to .07 between tunic (.12) and cape at y .4.

## Other than the drawing
- Cape square over the shoulders (R6), less bell-shaped; hem straight, without the frayed edge.
- Closing with the toggle of the garment sheet, not the plain cord of the figure.
- Hood roll in front narrower than drawn; stitching light, as asked (drawn dark).
- Less trouser shows between hem and shin wrap (R6 legs).

## Small faults
- Sprint: the front corner of the cape arm makes a point on the chest and on the back, and cape body and arm read as two pieces.
- A small tip where the hood edge crosses the shoulder, seen from behind and above.
- From above at the side, a small light opening between collar and hood behind the neck.
- Slide: the front panel stands up before the belly; hem kinks under the middle bone, as Sand 7.
- Toggle looks greyish in the white light.

## Checked and not checked
- Checked: all views in the picture; both panels read back as GLB and FBX (11 bones each, places within .0001, no turn, weights add up to 1).
- Not checked: Studio, game light, other dyes, the dry test with the cloth script, arms far to the side (throw, punch), high kick with the cape, hair on the hood, mixes, small body. Poses are my own angles.

## Left for Studio
1. Upload `hq_v20.glb`, the two panels as FBX (count 11 bones), the four `_1k` maps. Colour first.
2. `gen20.py slots`, Kit (6 parts), the two cloth entries, dry test.
3. Catalog and look as above, backups first.
4. Hide rules: StoneCape as HalfCape (HeadbandNeck, Collar) plus shawls, scarves and other hoods; StoneCapeArm as CapeArmL for both arms, **but not NightSleeve**; tunic as SandDress, its panels always with it.
5. KuraiClothFar as Leaf 42 and Mist 15; one motion check, sprint, slide, kick.