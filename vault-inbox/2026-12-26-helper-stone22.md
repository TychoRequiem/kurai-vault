# Stone 22, garments (brown jacket with slanting front, maroon cloth from the sash over the left thigh), 2026-12-26, stone-22
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-22-wip.jpg` (drawings, front, both sides, back, walk, sprint four times, slide, close). White light, no colours tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneLoopJacket (body, collar, shoulder patches, pegs, loops) | Torso | 2,300 | #574b46 |
| StoneDropFront, StoneDropBack (**with bones**) | Torso | 322 each | #5f3944 |
| shared: MistWaistWrap (belt) | Torso | 342 | #5f3944 |
| shared: PlainSleeve**R** only, LongWrap**L** only | arms | 480, 600 | #5f3944, #303136 |
| shared: SandGatherHip, SandGatherLegShortR/L | | 440, 492 each | #303136 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #b5ad98, #303136, skin |

**Own parts 2,944; whole look 7,540; one new sheet v22, only 1024 x 512 in the game; 2 panels, 20 bones.** No stand-ins.
**Sides, as the worn drawing:** jacket closes on the wearer's right; sleeve right; bare arm, forearm wrap and thigh cloth left. (The garment drawing closes on the left; the worn one was followed.)
**Painted, not dyed:** shoulder patches and loops (as a dye of #3e2f2a), pegs (as #7d6a55), tan thread on the leather. #463c38 for the leather hardly differed from the jacket in round 1, so it is darker and a little redder; that value is not in the standard's list: judge it in the game light.
Drawn: `stone19_shirt.png` (as it is) #5f3944, `leaf43_pants` #303136.

**Files** (`world-art/clothing/src/`): `stone_22hd.py`, `sim_t22.py`, `skirt_fbx22.py`, `gen22.py`, `looks22.py`, `look_t22.py`, `look_t22*.json`, `pic_t22.py`, `build_t22.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t22,t22z` (call with `&`). In `models/`: `hq_v22.glb`, `hq_v22_stonedropfront` / `_stonedropback` `.fbx` and `.glb`, `hq_v22_*_1k.png`, `stone22_parts.json`, `stone22_bones.json`. The sheet is twice as wide as high (2048 x 1024): the panel picture needs that, see `look_t22.py`.

## Moving panels: flat, one in front and one behind the left leg, side open as drawn
x -.27 (top) to -.235 (hem) inside, -.97 outside. Still top edge y -.42 to -.49, hidden under the sash (y -.08 to -.50, .104 to .124 off the body; the panel is .074 to .080 there). Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x -.62), r1 = hinge | -.490 | -/+.5630 | +.645 | +.0653 / -.0654 |
| r2 | -.830 | -/+.6034 | +.305 | +.0249 / -.0250 |
| r3 | -1.170 | -/+.6314 | -.035 | -.0031 / +.0031 |
| r4 | -1.510 | -/+.6574 | -.375 | -.0290 / +.0290 |
| hem, no bone | -1.850 | | -.715 | |

- **Columns** c1 x -.42, c2 x -.82 (in the part +.1825, -.2175). **Prefix** `SDF` and `SDB`: `SDF_root` (part centre, no weights) > `SDF_hold` > `SDF_c1_r1` > .. `r4`; 10 bones each.
- **Part centre** -.6025, -1.135, -/+.6283; **size** .735 x 1.430 x .161, both.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `StoneDropFront = { Bones = "SDF_c%d_r%d", Side = -1, Columns = 2, Follow = 1 },`
  `StoneDropBack = { Bones = "SDB_c%d_r%d", Side = 1, Columns = 2, Follow = 1, Air = 0.95 },`
- **Poses worked out** (`sim_t22.py`), deepest point in a bare leg: stand, walk, sprint, slide with either leg **0**; high kick with the left leg .24, right at the hinge (the raised thigh comes through the still sash there too).

## Room for accessories (not mine: headband, plated shoulder guard, scroll case, laced forearm guard)
- **Jacket off the body**, front / back: y .72 .130/.118; .40 .136/.120; .02 .138/.128 (widest, bags over the sash); under the sash about .07. Side .052 to .078.
- **Shoulder guard:** patches run from x .45 to 1.01, down to y .67 at the corner and .645 on the side; top of the shoulder y 1.03 to 1.05. A strap over the chest must miss pegs and loops: y .67 and .35, x .25 to .76, up to about .12 in front of the cloth. Left shoulder and chest are free.
- **Scroll case:** behind on the right hip or across the back; behind the left thigh below y -.50 lies moving cloth.
- **Forearm guard:** over or instead of LongWrap on the left. Collar top y 1.345 behind, 1.215 in front: no headband at the neck.

## Ids (nothing changed)
| Id | What | |
|---|---|---|
| `flak.stone` (over) | was Flak Vest (Chunin), becomes "Loop Jacket": StoneLoopJacket alone, own #574b46 | **new look, id stays** (as in REDESIGN-MAP) |
| new, belt slot, e.g. `dropsash.stone` | MistWaistWrap with both panels, own #5f3944 | new |
| `onesleeve.stone` (top) | same shirt and sleeve as 19 | shared with 19 |
| LongWrapL alone, #303136 | arms | new, unless 21/61 bring one |
| trousers, shin wrap, sandals | see the shared set | shared |

- **To decide:** `flak.stone` now needs Chunin; the drawing is no rank vest, so without `Need`, as the standard asks?
- The panels need the sash: they start under it. The sash may be worn without them.

## Other than the drawing
- Two loops with tabs on both sides of the edge (garment drawing); the pegs stand upright, not along the slant.
- Three quiet seams on the jacket come from the garment drawing. Leather edge round the armholes left out (worn drawing has none).
- Trousers come out black-dark without the blue; less shin shows, as on all R6 figures.

## Small faults
- High kick and slide with the left leg: the front panel bunches at the sash.
- From exactly the side the panels are thin strips that stand off a little at the hem (room for the trousers).
- Shared parts, not changed: thin skin lines at the corners of LongWrap in a sprint, stripes on the top of PlainSleeve, a line across the trousers at the hip, yellowish linen.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (10 bones each, places within .0001, no turn, at most 4 bones per point, none on the root).
- Not checked: Studio, game light, `motion_check`, the JS dry test, jacket without the sash (hem y -.40), other dyes, hair on the collar, real accessories. Poses are the sums of `sim_t22.py`, not the game.

## Left for Studio
1. Upload `hq_v22.glb`, the two panels as FBX (count 10 bones, unrotated), the four `_1k` maps (`color_game_1k`).
2. `gen22.py slots`, Kit (3 parts), the two cloth entries.
3. Ids and look above, backups first. PlainSleeve right only, LongWrap left only.
4. Hide rules: jacket as StoneToggleJacket of 19; panels always with the sash, never with other long skirts or coats.
5. Look first: leather patches against the jacket, then sprint, slide, kick once.