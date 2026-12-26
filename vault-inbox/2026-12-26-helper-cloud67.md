# Cloud 67, garments (long light grey tabard with a diagonal front, moving cloth in front and behind), 2026-12-26, cloud-66-68
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-67-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White preview light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudTabard** (body, broad stitched neck band; ends flat under the sash) | Torso | 1,344 | #9a9b9b |
| **CloudTabardFront, CloudTabardBack** (**with bones**) | Torso | 578 each | #9a9b9b |
| of Stone 21: StoneHighNeck (the black shirt, sheet v21) | Torso | 1,000 | #2b2b2e |
| of Sand 9: NightSleeveR/L (its sleeves, sheet v09) | arms | 496 each | #2b2b2e |
| shared: CloudArmGuardR/L | arms | 564 each | #5c5d62 |
| shared: MistWaistWrap | Torso | 342 | #5f3944 |
| shared: SandGatherHip, StoneBalloonLongR/L | | 440, 556 each | #2b2b2e |
| shared: SandOpenSandalR/L, SandFootR/L | legs | 332, 271 each | #2b2b2e, skin |

**Own parts 2,500; whole look 8,720; one new sheet v67, only 1024 x 512 in the game; 2 panels, 28 bones.** Free on the sheet (2048 x 1024): x 900 to 2040, y 560 down. Drawn: `leaf3_shirt`, `leaf4_pants`, both #2b2b2e.
**Sides:** the wearer's left front lies on top and goes to the right hip (both drawings).

**Files** (`world-art/clothing/src/`): `cloud_67hd.py` (shape, paint, `SPEC`), `looks_c67.py`; with number 67: `build_c66.ps1 -Nr 67 [-Paint] [-NoBuild] [-Fbx] -Looks c67,c67z`, `sim_c66.py`, `dry_c66.py`, `skirt_fbx_c66.py`, `pic_c66.py`. In `models/` (this PC only): `hq_v67.glb`, `hq_v67_cloudtabardfront` / `_cloudtabardback` `.fbx` and `.glb`, `hq_v67_*_1k.png`, `cloud67_parts.json`, `cloud67_bones.json`.

## Moving panels: one whole cloth in the middle, front and back
Half width .77 at the top, .895 at the hem. Still top edge y -.36 to -.45 under the sash. Bones unrotated, + about X = forward, -Z = front, at most 4 per point.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.45 | -/+.5650 | +.80 | +/-.1109 |
| r2 | -.87 | -/+.6217 | +.38 | +/-.0541 |
| r3 | -1.29 | -/+.6738 | -.04 | +/-.0021 |
| r4 | -1.71 | -/+.7256 | -.46 | -/+.0497 |
| hem, no bone (tail .43) | -2.14 | | -.89 | |

- **Columns** c1 x +.55, c2 0, c3 -.55. **Prefix** `TBF` and `TBB`; 14 bones each (root without weights, hold, 3 x 4).
- **Part centre** 0, -1.250, -/+.6759; **size** 1.790 x 1.780 x .264, both.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `CloudTabardFront = { Bones = "TBF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },`
  `CloudTabardBack = { Bones = "TBB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },`
- **Dry test with the present cloth script** (`dry_c66.py 67`, own copy), deepest point in a bare leg below the hinge zone: **0** in 18 of 19 movements; our kick .13 (back panel). In the sums for the picture: .21 at the hinge in a high kick. Not measured against the thickness of the balloon trousers; none come through in the pictures.

## Room for accessories (neck plate)
- Neck plate: collar of StoneHighNeck, radius .634, y 1.20 (front) to 1.26 (behind). The grey band starts at about .60 beside and .69 behind the neck, top y 1.12 at most: the plate stays above it.
- Tabard .11 to .15 off the body, just over the sash. Nothing may hang below y -.46 within x +/-.90 in front and behind.

## Ids (nothing changed; from 42 up all new)
| Id, proposal | What |
|---|---|
| `tabard.cloud` (over) | "Long Tabard": CloudTabard and both panels, own #9a9b9b |
| black shirt, guards, sash, trousers, sandals | shared: see [[2026-12-26-helper-cloud-shared]] |

- The tabard needs a sash or belt that covers y -.08 to -.50: without one the body and the panels show their ends.

## Other than the drawing
- Hem at y -2.14, a hand above the trouser cuff as drawn; less trouser shows between the legs (R6 legs stand together).
- Arm guards hide the cuff of the shirt. Crimson is the wine red of the brief.

## Small faults
- From exactly the side the panels are thin strips that stand off at the hem (room for the wide trousers).
- Sprint, seen from the front: the cloth swings to the inner half of the raised thigh; the outer half shows trousers. High kick and slide: the front flies up and shows its dark lining.
- A thin line where the shoulder piece starts on the chest. NightSleeve (shared): a tiny nick of skin at its upper corner.

## Not checked
Studio, game light, `motion_check`, other dyes, other trousers under the panels, the ponytail over the collar.

## Left for Studio
1. Upload `hq_v67.glb`, the two panels as FBX (count 14 bones each), the four `_1k` maps. Slots: CloudTabard = Chest, both panels = Waist.
2. The two cloth entries, dry test, `pack.ps1`; `KuraiClothFar` as other long panels.
3. Id, look, hide rules (never with other long skirts, aprons or coat tails), backups first. Look first: grey in our light, then sprint, slide, kick once.
