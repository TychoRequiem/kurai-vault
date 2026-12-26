# Stone 19, garments (sleeveless toggle jacket, maroon cloth over the left thigh, one maroon sleeve), 2026-12-26, stone-19
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-19-wip.jpg` (drawings, front, both sides, back, walk, sprint four times, slide, close). White light, no colours tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneToggleJacket (body, collar, toggles, pocket flaps) | Torso | 2,612 | #574b46 |
| StoneThighFront, StoneThighBack (**with bones**) | Torso | 366 each | #5f3944 |
| shared: PlainSleeve**R** only (sand10, sheet v10) | right arm | 480 | #5f3944 |
| shared: LongGlove**L** only (leaf3, sheet d3) | left arm | 598 | #303136 |
| shared: SandGatherHip, SandGatherLegShortR/L | | 440, 492 each | **#3f3a39** |
| shared: SandShinWrapR/L | legs | 216 each | #b5ad98 |
| shared: MistCuffSandalR/L, SandFootR/L | legs | 388, 271 each | #303136, skin |

**Own parts 3,344; whole look 7,596; one new 1024 sheet v19; 2 panels, 20 bones.** Shared pieces are those of the table in `helper-stone-shared`; no stand-ins left unless that helper changes one.
**Sides, as drawn:** sleeve on the wearer's right arm; bare arm, glove and thigh cloth on the left.
Free on the sheet (2048 numbers): everything below y 1510, over the full width. Drawn: new `templates/stone19_shirt.png` (round neck, long sleeve on the right arm only) in #5f3944; `leaf43_pants` in the trouser colour.
**Painted, not dyed:** cord (comes out as a dye of #64503e) and wooden toggles (as #7d6a55).
**Trousers #3f3a39 instead of #463c38 of the brief:** next to the brown jacket #463c38 hardly differed; the drawing is clearly darker. An approved value of the Sand row; it is only a dye. To be judged in the game light.

**Files** (`world-art/clothing/src/`): `stone_19hd.py`, `sim_t19.py` (poses of the panels), `skirt_fbx19.py`, `gen19.py` (part list; `slots` in the Studio step), `looks19.py`, `look_t19.py`, `look_t19*.json`, `pic_t19.py`, `build_t19.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t19,t19z` (call with `&`). In `models/`: `hq_v19.glb` (jacket), `hq_v19_stonethighfront` / `_stonethighback` `.fbx` and `.glb`, `hq_v19_*_1k.png` (colour = `color_game_1k`), `stone19_parts.json`, `stone19_bones.json`.

## Moving panels: front and back, only over the left leg and round the left side
Open edge at x -.06 (top) to -.125 (hem), off the other leg. The front lies over the back in the middle of the side. Still top edge y -.585 to -.655, hidden under the jacket (hem y -.68). Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x -.525), r1 = hinge | -.655 | -/+.5650 | +.5375 | -.2494 / +.1997 |
| r2 | -.941 | -/+.5999 | +.2515 | -.2843 / +.2346 |
| r3 | -1.227 | -/+.6297 | -.0345 | -.3141 / +.2644 |
| r4 | -1.513 | -/+.6583 | -.3205 | -.3427 / +.2930 |
| hem, no bone | -1.800 | | -.6075 | |

- **Columns** c1 x -.25, c2 x -.80. **Prefix** `STF` and `STB`: `STF_root` (part centre, no weights) > `STF_hold` > `STF_c1_r1` > .. `r4`; 10 bones each.
- **Part centre:** front -.6741, -1.1925, -.3156; back -.6586, -1.1925, +.3653. **Size** 1.228 x 1.215 x .811 and 1.197 x 1.215 x .711.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `StoneThighFront = { Bones = "STF_c%d_r%d", Side = -1, Columns = 2, Follow = 1 },`
  `StoneThighBack = { Bones = "STB_c%d_r%d", Side = 1, Columns = 2, Follow = 1, Air = 0.95 },`
  For `dry-test/garments.js`: `['Stone 19', 'stone19_bones.json', { StoneThighFront: 'hq_v19_stonethighfront', StoneThighBack: 'hq_v19_stonethighback' }]`.
- **Dry test** (own copy, cloth script as in git, before the changes of `cloth-kick`), deepest point in a bare leg, also with left and right swapped: stand, walk, sprint, stop, slide, high kick, sweep, jump, sitting, our walk, sprint, stop, jump **0**; our kick .10, our sweep .14; left leg straight out to the side .28 (cloth round the side, as Mist 55 and 18).

## Room for accessories (not mine: headband, belt pouch, rope coil with ring, gloves with plates)
Distance of the jacket from the body:

| Torso y | Front, middle / x .6 | Back, middle | Side |
|---|---|---|---|
| .70 to .40, chest | .13 / .11 | .118 | .058 |
| -.10, waist | .089 / .080 | .086 | .046 |
| -.25 | .100 / .092 | .099 | .056 |
| -.50 | .146 / .137 | .146 | .100 |
| -.68, hem | .184 / .174 | .184 | .130 |

- **Belt or strap:** the best place is the waist, y +.02 to -.12, just above the flaps (these are at y -.16 to -.35, x .30 to .90, .05 thicker). Below y -.68 on the left lies moving cloth: hang pouch and rope on the right hip or behind on the right.
- Toggles stand to .10 in front of the cloth, at y .70, .37, .04, x to .22.
- **Neck:** collar top y 1.345 behind, 1.215 in front; inside radius .56 at the foot, .65 at the top. No room for a headband at the neck; the drawing has it on the forehead.
- Glove with plate: goes over or instead of LongGlove on the left (.04 to .05 off the arm).

## Ids (nothing changed; Catalog copy `main-2026-12-25-acc42`, compare with main first)
| Id | What | |
|---|---|---|
| `fit.stone` (over) | was Fitted Flak, becomes "Toggle Jacket": the three parts, jacket own #574b46, thigh cloth fixed #5f3944 (as RopeBelt in `ridgeskirt`) | **new look, id stays** |
| `onesleeve.stone` (top) | was One Sleeve; stone19_shirt with PlainSleeveR, own #5f3944 | **new look, id stays** (check with 22, 60, 64: same sleeve) |
| `longglovel.stone` (arms) | LongGloveL alone, #303136 | new |
| trousers, shin wrap, sandals | see the shared set | shared |

- **To decide:** `fit.stone` is now for women from Chunin up. The drawing is no rank vest: without `Need` and `Gender`, as the standard asks? The look `flak_fit` wears `fit$` and would change by itself; proposal: keep the id and make it the whole of 19.
- The thigh cloth has no waistband of its own: it only goes with this jacket. Its colour ids from `uniform()` must stay for `fit.stone`; extra dyes night, pine, bark, linen, navy (not rendered). FitVest stays in the Kit, other villages use it.

## Other than the drawing
- The cloth is a front and a back panel that meet at the side; no waistband, it comes out from under the jacket.
- Hem of the jacket a little higher, so a raised thigh stays clear; the pocket bag shows (as on the garment drawing).
- "Quilted-weight" = heavy cloth with thick edges, no quilting lines: neither drawing has them.
- The glove ends at the wrist (R6 arm without fingers); less shin shows; the sandal is the shared one.
- Panel stitching left as on all others; the small pleat of the garment drawing is only a painted fold.

## Small faults
- Slide and high kick with the left leg: the thigh comes up through the hem of the still jacket and the front panel bunches there (as Mist 13 and 55).
- Hair-thin line of skin at the corners of LongGlove (known from Mist 17), and stripes on the top of PlainSleeve when the arm swings: both shared parts, not changed.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (10 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test above.
- Not checked: Studio, game light, other dyes, hair on the collar, mixes with other clothes, real accessories. Poses in the picture are the sums of `sim_t19.py`, not the game.

## Left for Studio
1. Upload `hq_v19.glb`, the two panels as FBX (count 10 bones, unrotated), the four `_1k` maps, `stone19_shirt.png`. Look first: jacket against trousers, colour of cord and toggles.
2. `gen19.py slots`, Kit (3 parts), the two cloth entries.
3. Ids and look above, backups first. PlainSleeve and LongGlove: one side only.
4. Hide rules: jacket as PegJacket of 13 (Collar and HeadbandNeck off, other coats and vests off); the panels always with it; no waist wraps or wide sashes over the flaps.
5. One picture next to Leaf 2 and 43; sprint, slide, kick and motion check once.
