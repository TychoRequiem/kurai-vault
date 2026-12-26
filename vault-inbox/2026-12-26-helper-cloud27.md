# Cloud 27, garments (cropped black jacket with ochre edge, long white tunic, striped waist wrap), 2026-12-26, cloud-25-27
**Ready offline: modelled, painted, posed, dry-tested. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-27-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White preview light, start colours of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudCropJacket** (body, collar) | Torso | 1,436 | #2b2b2e |
| **CloudCropSleeveR/L** | arms | 462 each | #2b2b2e |
| **CloudLongTunic** (body to the hinge) | Torso | 832 | #d0cfcb |
| **CloudLongTunicFront, CloudLongTunicBack** (**with bones**) | Torso | 492 each | #d0cfcb |
| **CloudStripeWrap** | Torso | 304 | #2b2b2e |
| shared: StraightHip, StraightShortR/L (mist57) | | 440, 744 each | #9a9b9b |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #d0cfcb, #2b2b2e, skin |

**Own parts 4,480; whole look 8,158; one new 1024 sheet v27; 2 panels, 22 bones.** Free on the sheet (2048 numbers): y 1540 and down for x 0 to 640, all of y 1740 and down. Drawn: `cloud26_shirt.png` (made with 26) in #d0cfcb, `leaf43_pants` in #9a9b9b.
**Painted, not dyed:** ochre edge (as #a08a55), the two stripes (as #9a9b9b).

**Files** (`world-art/clothing/src/`): `cloud_27hd.py`, `looks_c27.py`; shared by 25, 26, 27: `build_c25.ps1 -Nr 27 [-Paint] [-NoBuild] [-Fbx] -Looks c27,c27z,c27a` (call with `&`), `look_c25.py`, `sim_c26.py 27`, `dry_c26.py 27`, `skirt_fbx_c26.py`, `pic_c25.py 27`, `gen_c25.py 27`. In `models/` (this PC only): `hq_v27.glb` (still parts), `hq_v27_cloudlongtunicfront` / `_cloudlongtunicback` `.fbx` and `.glb`, `hq_v27_*_1k.png`; `cloud27_parts.json`, `cloud27_bones.json`.

## Moving panels: 3 rows, 11 bones each
Hinge y -.50, just inside the lower edge of the wrap (-.518). Side slit from y -.62. Bones unrotated, + about X = forward, at most 4 per point. `CTF_root` > `CTF_hold` > `CTF_c1_r1` > `r2` > `r3`; c2, c3 the same; back `CTB_`. Columns x +.50, 0, -.50.

| Row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 | -.50 | -/+.5670 | +.43 | -/+.2293 |
| r2 | -.80 | -/+.6168 | +.13 | -/+.2791 |
| r3 | -1.10 | -/+.6527 | -.17 | -/+.3150 |
| hem, no bone | -1.36 | | -.43 | |

- **Part centre:** front -.0013, -.9300, -.3377; back 0, -.9300, +.3377. **Size:** 2.366 and 2.341 x .860 x .745. Tail .26.
- Entries for `ClothMotion.Garments` (shared file not changed):
  `CloudLongTunicFront = { Bones = "CTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15 },`
  `CloudLongTunicBack = { Bones = "CTB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15 },`
- **Dry test with the present cloth script** (`dry_c26.py 27`, own copy), deepest point in a bare leg below the hinge zone: **0** in 16 of 19 movements (stand, walk, sprint, stop, slide, high kick, jump, thrown, sitting, all our own except these); our sweep .02, our kick .10, side kick .13 (back panel). In the sums for the picture: .26 at the hinge in a high kick.

## Room for accessories (headband, ring on the wrap)
- **Ring or buckle on the wrap** (worn drawing, wearer's left, x about -.5, y -.29): wrap stands .12 to .13 off the body in front.
- Collar top y 1.30 behind, 1.225 in front, out to .71: no headband at the neck.
- Jacket off the body .11 to .17; hem y -.10, sleeve hem at arm y .06. Below y -.50 is moving cloth.

## Ids (nothing changed; Catalog copy of 25 December, compare with main first)
| Id | What | |
|---|---|---|
| `jacket.cloud` (over) | was "Short Jacket", becomes "Cropped Jacket": CloudCropJacket and both sleeves, own #2b2b2e; its colour ids stay | **new look, id stays** |
| `longtunic.cloud` (top) | "Long Tunic": CloudLongTunic and both panels, `cloud26_shirt`, own #d0cfcb | new |
| `stripewrap.cloud` (belt) | "Striped Wrap": CloudStripeWrap | new |
| trousers, shin wraps, sandals | shared set | see [[2026-12-26-helper-cloud-shared]] |
- The part ShortJacket is used by other villages: do not remove it. The tunic needs the wrap or a sash (`MistWaistWrap` also reaches y -.50): without one the join shows.

## Other than the drawing
- Hem of the tunic a little higher on the thigh, or no trouser would show (R6 legs). Sleeves less flared.
- **Trousers come out brownish grey** next to the cool grey of the drawing: the shared sheet mist57 is warm. In the game light this gets stronger. Give that sheet the treatment of `white()` (note of 25) or a bluer dye.
- Shin wraps yellower than the tunic, for the same reason.

## Small faults
- Slide: the front panel lies flat across the lap with a point to the side; high kick: it stands up beside the thigh.
- Sprint: the hem makes a small point at the outer corners. In walking a hairline of skin between sleeve top and jacket.
- Tunic alone: no collar band behind, plain edge.

## Not checked
Studio, game light, `motion_check`, other dyes, jacket over other tops, hair on the collar, small body. Leg and arm angles are the estimates of Sand 7.

## Left for Studio
1. Upload `hq_v27.glb`, the two panels as FBX (count 11 bones each), the four `_1k` maps. Judge white, ochre and trouser grey first.
2. `gen_c25.py 27 slots`, Kit (7 parts), the two cloth entries, ids and look as above, backups first.
3. Hide rules: tunic as StoneWrapTunic of 20, its panels always with it, never with other long fronts or skirts; jacket hides the collars of tops.
4. Look first at sprint, slide and a kick.
