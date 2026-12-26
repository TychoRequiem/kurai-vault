# Stone 64, garments (elder: brown jacket with three pegs, long maroon cloth front and back), 2026-12-26, stone-60s-b
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-64-wip.jpg` (drawings, all sides, walk, sprint five times, slide, high kick, close, pegs). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StonePegJacket (body, collar, three pegs in crossed cords) | Torso | 2,424 | #574b46 |
| StoneElderClothFront (**with bones**) | Torso | 520 | #5f3944 |
| StoneElderClothBack (**with bones**, holds both side tails) | Torso | 896 | #5f3944 |
| shared: MistWaistWrap #303136, PlainSleeve**R** #5f3944, NightSleeve**L** #303136, SandGatherHip, StoneBalloonLongR/L #463c38, SandOpenSandalR/L #303136, SandFootR/L skin | | 342, 480, 496, 440, 556, 332, 271 | |

**Own parts 3,840; whole look 7,916; one new sheet v64, only 1024 x 512 in the game; 2 panels, 28 bones.** No stand-ins. Free on the sheet (2048 x 1024): x 1600 to 2040, y 470 to 1010.
**Sides, as the worn drawing:** closes on the wearer's right, maroon sleeve right, dark sleeve left. Drawn: `leaf3_shirt` #303136 (dark in the neck opening), `leaf43_pants` #463c38. Painted, not dyed: pegs (as #7d6a55), cords (as #3e2f2a).

**Files** (`world-art/clothing/src/`): `stone_64hd.py`, and the shared scripts of 63 with the number 64 (`build_t63.ps1 -Nr 64 -Looks t64,t64z`, see [[2026-12-26-helper-stone63]]). In `models/` (this PC only): `hq_v64.glb`, `hq_v64_stoneelderclothfront` / `_stoneelderclothback` `.fbx` and `.glb`, `hq_v64_*_1k.png`; `stone64_parts.json`, `stone64_bones.json`.

## Moving panels: one wide cloth in front and one behind
Half width .90 at the top, 1.0 at the hem. Still top edge y -.42 to -.49 under the sash. The side tails (hem y -2.06, one soft pleat, standing out 1.05 to 1.47 from the middle) are part of the back panel and go with its outer columns: no extra bones. Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front | back |
|---|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.490 | -/+.5630 | +.830 | +.1204 | +.3236 |
| r2 | -.920 | -/+.6280 | +.400 | +.0554 | +.3886 |
| r3 | -1.350 | -/+.6780 | -.030 | +.0054 | +.4386 |
| r4 | -1.780 | -/+.7286 | -.460 | -.0452 | +.4892 |
| hem, no bone (tail .44) | -2.220 | | -.900 | | |

- **Columns** c1 x +.60, c2 0, c3 -.60. **Prefix** `ELF` and `ELB`: `ELF_root` (part centre, no weights) > `ELF_hold` > `ELF_c1_r1` > .. `r4`; 14 bones each.
- **Part centre** front 0, -1.320, -.6834; back 0, -1.320, .2394. **Size** 2.000 x 1.800 x .271 and 2.940 x 1.800 x 1.159.
- **Entries for `ClothMotion.Garments`** (shared file not changed; wide `Margin` because of the balloon trousers, as 24):
  `StoneElderClothFront = { Bones = "ELF_c%d_r%d", Side = -1, Follow = 1, Margin = 0.24 },`
  `StoneElderClothBack = { Bones = "ELB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Margin = 0.24 },`
- **Dry test with the real cloth script** (`dry_t63.py 64`), deepest point in a bare leg below the hinge zone: **0** in stand, walk, sprint, stop, slide, both forward kicks, jump, thrown, sitting, our walk, sprint, stop, jump; .03 sweep, .13 our kick. Legs far outwards go through a side tail: .25 slide with legs spread, .29 our sweep, .47 side kick.

## Room for accessories (not mine: neck plate)
- **Neck plate:** collar top y 1.375 behind, 1.230 in front, radius .690; notch in front from y 1.23 down to .90. The plate lies inside it: radius .61 to .65, y 1.0 to 1.2.
- Jacket off the body: .13 to .14 on the chest, pegs to .24 at x .16 to .74, y .05 to .82. Below y -.50 everything round is moving cloth.

## Ids (nothing changed)
| Id | What |
|---|---|
| new, over, e.g. `pegjacket.stone` | StonePegJacket, own #574b46 |
| new, belt slot, e.g. `elderclothes.stone` | both panels with MistWaistWrap, own #5f3944, sash always #303136 |
| `onesleeve.stone` (top) | maroon sleeve right, as 19, 22, 60; here with NightSleeve left #303136 |
| trousers, sandals | shared set |

- **To decide:** `onesleeve.stone` has one dye, so the dark left sleeve needs an entry of its own (or a fixed second colour).

## Other than the drawing
- Sleeve is the shared straight one, not flaring to the hem.
- Side tails are narrower and hang a little shorter; from the front you see one half of their pleat.
- Three pegs as on the worn drawing; the jacket's front edge has one row of stitches.

## Small faults
- From exactly the side pegs stand off with small open triangles of cord, and front and back cloth are thin strips that stand off at the hem (room for the trousers).
- High kick: the front cloth folds up over the leg and shows its dark lining, as 24.
- Shared parts, not changed: thin skin lines at the corners of both sleeves, stripes on their tops, line across the trousers at the hip.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (14 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test.
- Not checked: Studio, game light, other dyes, jacket without the sash (hem y -.40), other trousers, hair and beard on the collar, neck plate, small body.

## Left for Studio
1. Upload `hq_v64.glb`, the two panels as FBX (count 14 bones), the four `_1k` maps. v09, v10, mistshared, sandshared and stoneshared have to be there too.
2. `gen63.py 64 slots`, Kit (3 parts), the two cloth entries.
3. Ids and look above, backups first.
4. Hide rules: jacket as StoneLoopJacket of 22; panels always with the sash, never with other long skirts, aprons or coat tails.
5. Look first: sprint from the side (tails), then slide and kick once.
