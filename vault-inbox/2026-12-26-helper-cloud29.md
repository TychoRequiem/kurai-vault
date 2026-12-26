# Cloud 29, garments (short white jacket over a crimson crossover tunic), 2026-12-26, cloud-28-30
**Ready offline: modelled, painted, posed, dry-tested. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-29-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| CloudShortJacket (with stand collar) | Torso | 1,472 | #d0cfcb |
| CloudShortSleeveR/L | arms | 434 each | #d0cfcb |
| CloudCrossTunic (body to the hinge, collar band, cord belt with knot) | Torso | 1,802 | #5f3944 |
| CloudCrossTunicFront (with the two cord ends), CloudCrossTunicBack (**with bones**) | Torso | 612, 440 | #5f3944 |
| shared: LongWrapR/L (v07) | arms | 600 each | #2b2b2e |
| shared: SandGatherHip, SandGatherLegShortR/L | | 440, 492 each | #434346 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #d0cfcb, #2b2b2e, skin |

**Own parts 5,194; whole look 9,568; one new sheet v29 (1024 x 1024 in the game); 2 panels, 22 bones.** No stand-ins.
**Painted, not dyed:** ochre edge of the jacket (#a08a55), the cord with knot and ends (#2b2b2e). The cord belongs to the tunic, so it cannot be worn alone; its ends hang on the front panel and move with it.
**Sides, as the worn drawing:** tunic left over right, cord tied on the wearer's left.
Drawn: `templates/cloud29_shirt.png` (new, no sleeves, V in front) #5f3944; `leaf43_pants` #434346.

**Files** (`world-art/clothing/src/`): `cloud_29hd.py` (shape, paint, `SPEC`), `sim_c28.py 29`, `dry_c28.py 29`, `skirt_fbx_c28.py`, `gen_c28.py 29`, `looks_c29.py`, `look_c28.py`, `look_c29*.json`, `pic_c28.py 29`, `build_c28.ps1 -Nr 29 [-Paint] [-Cloth] [-NoBuild] [-Fbx] -Looks c29,c29z,c29t` (call with `&`). In `models/` (glb, fbx and maps on this PC only): `hq_v29.glb`, `hq_v29_cloudcrosstunicfront` / `..back` `.fbx` and `.glb`, `hq_v29_*_1k.png`, `cloud29_parts.json`, `cloud29_bones.json`.

## Moving panels: front and back, from the lower cord to mid-thigh, slit at both sides
Body and panels meet at y -.375, under the lower cord (-.332 to -.418); behind the top of each panel the body runs on to y -.45. Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.375 | -/+.5530 | +.4925 | -.2137 / +.2153 |
| r2 | -.705 | -/+.6104 | +.1625 | -.2711 / +.2727 |
| r3 | -1.035 | -/+.6469 | -.1675 | -.3076 / +.3092 |
| hem, no bone | -1.360 | | | |

- **Columns** c1 x .50, c2 0, c3 -.50. **Prefix** `XTF` and `XTB`: `XTF_root` (part centre, no weights) > `XTF_hold` > `XTF_c1_r1` > .. `r3`; 11 bones each.
- **Part centre** .0001, -.8675, -.3393 / .0011, -.8675, .3377; **size** 2.369 x .985 x .749 / 2.339 x .985 x .745.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `CloudCrossTunicFront = { Bones = "XTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.05 },`
  `CloudCrossTunicBack = { Bones = "XTB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.05 },`
  Edge .05, or the top of the front rides over the thin cord.
- **Dry test with the cloth script on disk** (own copy), deepest point in a bare leg below the hinge zone: 0 in 15 of 19 movements; side kick .12, our kick .11 (both at the side edge), our sweep .02, sweep .01.

## Room for accessories (not mine: headband)
- **Jacket off the body**, front / back: y .72 .140/.132; .40 .148/.140; hem y -.20 .182/.172; side .046 to .128. Collar top y 1.36 behind, 1.30 in front, inner radius .66 to .69: ends of a headband hang outside it.
- **Under the jacket** the tunic is .064 to .092 off the body: other thin tops fit under the jacket too.
- **Belts and bags:** on the hip lies moving cloth from y -.375 down; hang bags from a belt over y -.27 and at least .20 off the body.

## Ids (nothing changed; map: "cut -> 29 open white jacket")
| Id | What |
|---|---|
| `cut` of Cloud (name from the map, slot not looked up) | "Open Short Jacket": CloudShortJacket, CloudShortSleeveR/L, own #d0cfcb: **new look, id stays** |
| new, top slot, e.g. `crosstunic.cloud` | "Crossover Tunic": CloudCrossTunic with Front and Back, `cloud29_shirt`, own #5f3944 |
| forearm wraps, trousers, shin wraps, sandals | shared set |

## Other than the drawing
- Tunic with a V-neck (garment drawing); the worn one shows a closed little collar above it.
- Sleeves end at y .27, a little higher than drawn: the shared forearm wrap starts at .20, and so a strip of skin still shows.
- Crimson is the start colour #5f3944 and looks more plum than the drawing. If it is not red enough in the game light: #7f363d.

## Small faults
- **High kick, slide:** the front panel stands up against the chest; at the hinge a bare thigh comes .13 to .16 through it for a moment (sums for the picture).
- From close by a tiny notch at the shoulder corner of the jacket, where the sleeve starts.
- Tunic without the jacket: the neck band behind goes into the neck of the head.
- Shared: thin skin lines at the corners of LongWrap in a sprint, yellowish linen.

## Checked and not checked
- Checked: the views in the picture; tunic without the jacket (standing, front and back); glb and fbx read back (11 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test.
- Not checked: Studio, game light, `motion_check`, other dyes, jacket over other tops, hair on the collar, small body. Poses are the sums of `sim_c28.py`, not the game.

## Left for Studio
1. Upload `hq_v29.glb`, the two panels as FBX (count 11 bones, unrotated), the four `_1k` maps (`color_game_1k`), `cloud29_shirt.png`. v07 has to be there. 2. `gen_c28.py 29 slots`, Kit (6 parts), the two cloth entries. 3. Ids above, backups first. 4. Hide rules: tunic panels never with other long skirts, aprons or coat tails; the tunic brings its own belt, so the belt slot hides while it is worn, or the belt goes over it (.13 off the body). 5. Look first: crimson, then sprint and kick once.
