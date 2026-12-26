# Cloud 30, garments (long black sleeveless coat with a thin crimson edge, flat belt), 2026-12-26, cloud-28-30
**Ready offline: modelled, painted, posed, dry-tested. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-30-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| CloudLongCoat (body to the hinge, tall collar) | Torso | 1,712 | #2b2b2e |
| CloudLongCoatFront (two loose halves), CloudLongCoatBack (split) (**with bones**) | Torso | 584 each | #2b2b2e |
| CloudFlatBelt (with cord and bow) | Torso | 368 | #2b2b2e |
| existing: StoneHighNeck (Stone 21, v21), shared PlainSleeveR/L (v10) | Torso, arms | 1,000, 480 each | #9a9b9b |
| shared: CloudPleatHip, CloudPleatLegR/L (**with bones**) | Torso, legs | 440, 876 each | #b9bab9 (between light grey and cloud white; new value, judge it in the game light) |
| existing: WorkGloveR/L (s47, accessory) | arms | 344 each | #2b2b2e |
| shared: SandOpenSandalR/L, SandFootR/L | legs | 332, 271 each | #2b2b2e, skin |

**Own parts 3,248; whole look 9,294 with gloves; one new sheet v30 (1024 x 1024 in the game).**
**Bones of the whole look: 44** = coat 2 panels, 28 bones; trousers 2 parts, 16 bones. Four moving parts on one person; for comparison: Mist 58 and Stone 23 have 28.
**Painted, not dyed:** crimson edge, cord and bow, #7f363d (#5f3944 hardly reads as red next to black).
Drawn: `leaf3_shirt` #9a9b9b, `leaf43_pants` #b9bab9. (Not `leaf4_pants`: its blue shows inside the wide legs.)

**Files** (`world-art/clothing/src/`): `cloud_30hd.py` (shape, paint, `SPEC`, weights), `sim_c30.py`, `dry_c28.py 30`, `skirt_fbx_c28.py`, `gen_c28.py 30`, `looks_c30.py`, `look_c30.py`, `look_c30*.json`, `pic_c28.py 30`, `build_c28.ps1 -Nr 30 [-Paint] [-NoBuild] [-Fbx] -Looks c30,c30z` (call with `&`). In `models/` (glb, fbx and maps on this PC only): `hq_v30.glb`, `hq_v30_cloudlongcoatfront` / `..back` `.fbx` and `.glb`, `hq_v30_*_1k.png`, `cloud30_parts.json`, `cloud30_bones.json`. Sheet free from y 1500 down (of 2048).

## Moving panels: from the belt to mid-shin, round both corners (layout of Stone 23)
Body and panels meet in one line at y -.42, under the belt (-.050 to -.480), and read one painting. Front open: .64 wide at the belt, 1.28 at the hem. Back: one cloth, split from y -.95, .80 wide at the hem. Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.420 | -/+.5630 | +.800 | -.2095 / +.2086 |
| r2 | -.920 | -/+.6361 | +.300 | -.2826 / +.2817 |
| r3 | -1.420 | -/+.7022 | -.200 | -.3487 / +.3478 |
| hem, no bone | -2.020 | | | |

- **Columns** front c1 to c4 x .90, .45, -.45, -.90; back .90, .35, -.35, -.90. c1 c2 = right leg, c3 c4 = left leg.
- **Prefix** `LCF` and `LCB`: `LCF_root` (part centre, no weights) > `LCF_hold` > `LCF_c1_r1` > .. `r3`; 14 bones each. In the back c2 and c3 run into each other above the split.
- **Part centre** -.0002, -1.220, -.3535 / -.0008, -1.220, .3544; **size** 2.731 x 1.600 x .907 / 2.689 x 1.600 x .909.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `CloudLongCoatFront = { Bones = "LCF_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Margin = 0.3, Edge = 0.05 },`
  `CloudLongCoatBack = { Bones = "LCB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95, Margin = 0.3, Edge = 0.05 },`
  **Margin .30 is needed:** with the usual .18 the coat may lie closer to the leg than the wide trousers do. Trousers: copy the lines of `DuskLegR/L` (note cloud-shared).
- **Coat over trousers** (`sim_c30.py`, the coat with the sums of the cloth script, the trousers with the estimated angles of Sand 49): trousers through the coat front and back in stand, walk, sprint, slide **0**; high kick 24 points, up to .12. The coat does not know about the trousers in the game, only about the legs.
- **Dry test with the cloth script on disk** (own copy, coat alone), deepest point in a bare leg below the hinge zone: 0 in stand, walk, sprint, stop, slide, high kick, jump, sitting, thrown and our walk, sprint, stop, jump; leg out to the side .03; sweep .08, our sweep .23; side kick .32; our kick .29. All at the side edges, as Stone 23.

## Room for accessories (gloves are drawn; no headband)
- **Coat off the body**, front / back: y .72 .140/.134; .40 .136/.126; .03 .144/.136; -1.0 .164; hem .296. Side .050 to .076, .126 at y -1.0, .340 at the hem. Collar top y 1.45 behind, 1.40 in front, .735 to the side: long hair and hoods go through it.
- **Belt** .092 to .136 off the body, bow up to .19. Bags on it only behind and at the sides, above y -.42.

## Ids (nothing changed; map: "new id -> 30 long black coat")
| Id | What |
|---|---|
| new, over slot, e.g. `longcoat.cloud` | "Long Split Coat": CloudLongCoat with Front and Back, own #2b2b2e |
| new, belt slot, e.g. `flatbelt.cloud` | CloudFlatBelt, own #2b2b2e |
| new, top slot, e.g. `highshirt.cloud` | StoneHighNeck, PlainSleeveR/L, `leaf3_shirt`, own #9a9b9b |
| trousers, sandals; gloves | shared set; existing |

## Other than the drawing
- Shirt from existing pieces: high neck lower than drawn, no slanting fold on the chest.
- Trousers paler than the shirt, as asked; the drawing has both nearly the same.
- The ends of the bow are .41 and .46 long and stand still (28 bones were already in the coat).
- R6 is short, so the coat ends just above the shin wrap zone and .4 of the trousers shows, less than drawn.

## Small faults
- **The shirt looks beige:** the paintings v10 and v21 are warm, a grey dye comes out brownish. Try a bluer dye (#959aa3) first in the game light, before anything is repainted.
- **High kick:** trousers through the front of the coat for a moment, bare thigh .18 at the hinge; the bow ends go into the thigh.
- **Side kick, our kick, our sweep:** trousers through the side edge of the coat for a moment.
- From exactly the side the front and back halves sway apart in a sprint; the trousers show there.
- Shared: faint line across the trousers at the hip; a sliver of light between the two legs seen from behind; skin at the end of the Work Gloves.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (14 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test of the coat; coat against trousers in six poses.
- Not checked: Studio, game light, `motion_check`, coat and trousers together in the real cloth script, load with many people in this look, coat without the belt, other tops under it, small body. Poses are sums, not the game.

## Left for Studio
1. Upload `hq_v30.glb`, the two panels as FBX (count 14 bones, unrotated), the four `_1k` maps (`color_game_1k`). v21, v10, s47 and the pleated legs have to be there. 2. `gen_c28.py 30 slots`, Kit (4 parts), the two cloth entries with Margin. 3. New ids, backups first. 4. Hide rules: coat as StoneOpenVest of 23; panels never with other long skirts, aprons or coat tails; wide trousers may stay under it. 5. Look first: sprint and slide with the pleated trousers, the red edge, the grey of the shirt.
