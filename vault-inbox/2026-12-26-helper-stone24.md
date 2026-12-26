# Stone 24, garments (maroon wrap over one shoulder, thong belt, long tan cloth front and back), 2026-12-26, stone-24
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-24-wip.jpg` (drawings, front, both sides, back, walk, sprint three times, slide, high kick, close). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneShoulderWrap (right shoulder, chest, back, stitched border) | Torso | 940 | #5f3944 |
| StoneWideSleeveR (**right arm only**, there is no L) | Right Arm | 490 | #5f3944 |
| StoneThongBelt (three turns, thongs painted dark, not dyed) | Torso | 1,056 | #463c38 |
| StoneLongClothFront, StoneLongClothBack (**with bones**) | Torso | 556 each | #989286 |
| of 21: **StoneHighNeck** (the black top) | Torso | 1,000 | #303136 |
| shared: LongWrapR/L | arms | 600 each | #b5ad98 |
| shared: SandGatherHip, StoneBalloonLongR/L | | 440, 556 each | #303136 |
| shared: SandOpenSandalR/L, SandFootR/L | legs | 332, 271 each | #303136, skin |

**Own parts 3,598; whole look 8,556; one new sheet v24, only 1024 x 512 in the game; 2 panels, 28 bones.** No stand-ins.
**The black top is not modelled again:** it is the same garment as StoneHighNeck of 21. The look therefore also loads sheet v21.
**Sides, as drawn:** sleeve and shoulder on the wearer's right, left arm bare. Drawn underneath: `leaf3_shirt`, `leaf4_pants`, both #303136.

**Files** (`world-art/clothing/src/`): `stone_24hd.py` (shape, paint, `SPEC`), `sim_t24.py`, `skirt_fbx24.py`, `gen24.py`, `looks24.py`, `look_t24.py`, `look_t24*.json`, `pic_t24.py`, `build_t24.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t24,t24z` (call with `&`). In `models/` (this PC only): `hq_v24.glb`, `hq_v24_stonelongclothfront` / `_stonelongclothback` `.fbx` and `.glb`, `hq_v24_*_1k.png`, `stone24_parts.json`, `stone24_bones.json`. Sheet twice as wide as high; free for the accessories: x 1680 to 2040, y 0 to 430 (of 2048 x 1024).

## Moving panels: one whole cloth in the middle, front and back
Half width .69 at the top, .83 at the hem. Still top edge y -.36 to -.45 under the belt (y -.04 to -.46). Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.450 | -/+.5610 | +.880 | +/-.1198 |
| r2 | -.910 | -/+.6268 | +.420 | +/-.0541 |
| r3 | -1.370 | -/+.6803 | -.040 | +/-.0006 |
| r4 | -1.830 | -/+.7352 | -.500 | -/+.0544 |
| hem, no bone (tail .47) | -2.300 | | -.970 | |

- **Columns** c1 x +.46, c2 0, c3 -.46. **Prefix** `SLF` and `SLB`: `SLF_root` (part centre, no weights) > `SLF_hold` > `SLF_c1_r1` > .. `r4`; 14 bones each.
- **Part centre** 0, -1.330, -/+.6808; **size** 1.660 x 1.940 x .278, both.
- **Entries for `ClothMotion.Garments`** (shared file not changed). `Margin` is wider than usual because of the balloon trousers:
  `StoneLongClothFront = { Bones = "SLF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },`
  `StoneLongClothBack = { Bones = "SLB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },`
- For `dry-test/garments.js`: `['Stone 24', 'stone24_bones.json', { StoneLongClothFront: 'hq_v24_stonelongclothfront', StoneLongClothBack: 'hq_v24_stonelongclothback' }]`.
- **Dry test, real cloth script with the new limits of `cloth-kick`** (own copy), deepest point below the hinge zone:

| | Bare leg | Leg as thick as the balloon trousers |
|---|---|---|
| stand, walk, sprint, stop, slide, sweep, jump, sitting, our walk, our sweep | 0 | 0 |
| our sprint, stop, jump | 0 | .02 |
| high kick / leg out to the side | 0 / 0 | .01 / .02 |
| thrown | 0 | .13, back, at the hem |
| our kick | .14, back | .20, back |

- The sums of the picture (`sim_t24.py`, now with the room for shoes that the script has): sandals and trousers free in walk and sprint; first round had the toes through the hem in a sprint, solved.

## Room for accessories (not mine: neck plate, rope belt, bronze arm ring, backpack frame)
- **Neck plate:** collar of StoneHighNeck, radius .634, y 1.20 (front) to 1.26 (behind). The border of the wrap starts at x .68 beside the neck; a tie band round the collar has to stay within about .66 on the right, the bow behind is free down to y .95.
- **Rope belt:** over the belt (y -.04 to -.46): .07 off the body at the side, .12 to .14 in front and behind, thongs to about .18 within x +/-.72. Rope ends lie on moving cloth below y -.46 within x +/-.70: hang them at x .75 to .95.
- **Arm ring:** left arm is bare from y 1 to .20. Right: sleeve to y -.06, wrap from .20 down, so no room there.
- **Backpack frame:** wrap .104 to .126 off the back (widest y .08), border .02 more, black top .05 to .07 on the left half. Straps: right one over the border, y 1.05 to 1.12 on top. Nothing may hang behind below y -.46.

## Ids (nothing changed; Catalog copy `main-2026-12-25-acc42`, compare with main first)
| Id | What | |
|---|---|---|
| `boulder.stone` (over) | was Quilted Coat, becomes "Shoulder Wrap": StoneShoulderWrap, StoneWideSleeveR, own #5f3944 | **new look, id stays** (REDESIGN-MAP) |
| new, belt slot, e.g. `longcloth.stone` | StoneThongBelt with both panels, own #989286, belt always #463c38 | new |
| `highneck.stone` (top) | StoneHighNeck, #303136 | from 21 |
| StoneBalloonLong with SandGatherHip #303136; SandOpenSandal #303136; LongWrap both arms #b5ad98 | shared | reuse the id if another Stone outfit already has it |

- **To decide:** REDESIGN-MAP also sends `cut.stone` (Hooded Jacket) to 24. One outfit does not need two ids with the same top: my proposal is that `cut` stays as it is or goes to another outfit.
- Colour ids of `boulder.stone` stay. `boulder` was for men; without `Gender` it is for everyone. BoulderCoat is also used by `bouldershort` (goes to 23): do not remove the part.

## Other than the drawing
- Belt as on the worn drawing (crossing thongs front and back), not the ring of the garment drawing; no hanging ends, they would lie on moving cloth.
- Tan #989286 as in the brief; the drawing is browner. If it is too grey in the game, look at mustard #9a7a48.
- Sleeve and forearm wrap meet (R6 arm), no skin between. Cloth covers the trousers down to just above the cuff; less trouser shows between the legs.
- A seam down the middle of the back of the wrap. No middle seam in front on the black top.

## Small faults
- High kick: the front cloth stands up in front of the chest and shows its dark lining. Slide: it lies folded on the raised thigh, close under the belt.
- Sprint, seen from the front: the cloth lies on the inner half of the raised thigh, so its outer half shows bare trousers.
- From exactly the side the panels are thin strips that stand off at the hem (room for the trousers).
- A tiny notch where the border turns over the shoulder onto the back, as with 21.
- Shared parts, not changed: yellowish linen, line across the trousers at the hip, thin skin lines at the corners of the open sandal in a sprint.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (14 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test above.
- Not checked: Studio, game light, other dyes, belt without wrap or wrap without belt (hem y -.34), other trousers under the panels, hair on the border, real accessories, small body.

## Left for Studio
1. Upload `hq_v24.glb`, the two panels as FBX (count 14 bones, unrotated), the four `_1k` maps. v21, v07, stoneshared and sandshared have to be there too.
2. `gen24.py slots`, Kit (5 parts), the two cloth entries, `pack.ps1`.
3. Ids and look above, backups first.
4. Hide rules: wrap as StoneOneRobe of 21 but without its panels; StoneWideSleeveR hides only sleeves on the **right** arm, never LongWrap; panels always with the belt, never with other long skirts, aprons or coat tails; StoneThongBelt as the wide sashes.
5. Look first: tan and maroon in our light, then sprint, slide, kick once.