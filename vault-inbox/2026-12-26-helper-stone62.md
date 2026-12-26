# Stone 62, garments (townswoman: mustard wrap tunic, tied under-sleeves, maroon waist apron), 2026-12-26, stone-60s-a
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-62-wip.jpg` (drawings, front, side, back, turned, walk, sprint four times, slide, close). White light, no colours tuned. For everyone, no gender.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneFolkTunic (body to the hinge, neck band, collar) | Torso | 1,572 | #9a7a48 |
| StoneFolkTunicFront, StoneFolkTunicBack (**with bones**) | Torso | 416 each | #9a7a48 |
| StoneFolkSleeveR/L | arms | 612 each | #9a7a48 |
| StoneTieSleeveR/L (under-sleeve with tie) | arms | 726 each | #463c38 |
| StoneWaistApron (**with bones**) | Torso | 248 | #5f3944 |
| StoneApronBand (band and bow, still) | Torso | 542 | #5f3944 |
| shared: SandGatherHip, StoneBalloonLongR/L | | 440, 556 each | #463c38 |
| shared: StrawThongR/L (v59), SandFootR/L | legs | 582, 271 each | #463c38, skin |

**Own parts 5,870; whole look 9,128; one new 1024 sheet v62; 3 panels, 30 bones.** Sizes and centres: `models/stone62_parts.json`. Nothing painted in a fixed colour.
Drawn: `leaf44_shirt.png` (as it is) in #9a7a48, `leaf43_pants` in #463c38.

**Files** (`world-art/clothing/src/`): `stone_62hd.py`, `sim_t62.py`, `skirt_fbx62.py`, `gen62.py`, `looks62.py`, `look_t62*.json`, `pic_t62.py`, `build_t62.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t62,t62z` (call with `&`; pictures with `look_t60.py`). In `models/` (this PC only): `hq_v62.glb` (still parts), `hq_v62_stonefolktunicfront` / `_stonefolktunicback` / `_stonewaistapron` `.fbx` and `.glb`, `hq_v62_*_1k.png`; `stone62_bones.json`.

## Moving panels
As Leaf 44: the apron has the columns, rows, weights and bone places of the tunic front and lies .05 further out, so both make the same movement (difference 0 in every pose). Hinge y -.50, just inside the lower edge of the band (-.515). Bones unrotated, + about X = forward, at most 4 per point.

| Row (c1, c2, c3 at x .50, 0, -.50) | Y | Z front and apron / back | Y in the part: front, apron, back | Z in the part: front, apron, back |
|---|---|---|---|---|
| hold (x 0), r1 | -.50 | -.5450 / +.5450 | +.51, +.54, +.51 | -.1611, +.1609, +.1698 |
| r2 front, apron | -.86 | -.6338 | +.15, +.18 | -.2500, +.0720 |
| r3 front, apron | -1.22 | -.6872 | -.21, -.18 | -.3034, +.0186 |
| r2 back | -1.01 | +.6622 | 0 | +.2870 |

- **Hems:** tunic -1.52, apron -1.64. The apron starts at -.44, behind the band.
- **Part centre, size:** front -.0018, -1.0100, -.3839, 2.378 x 1.020 x .768 (11 bones); back 0, -1.0100, .3752, 2.385 x 1.020 x .750 (8); apron 0, -1.0400, -.7059, 1.580 x 1.200 x .224 (11).
- **Entries for `ClothMotion.Garments`** (shared file not changed). `Tail` must be the same for front and apron, or the apron goes through the tunic; `Margin` as Stone 24, for the balloon trousers:
  `StoneFolkTunicFront = { Bones = "FTF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Margin = 0.24, Tail = 0.36 },`
  `StoneWaistApron = { Bones = "FAP_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Margin = 0.24, Tail = 0.36 },`
  `StoneFolkTunicBack = { Bones = "FTB_c%d_r%d", Side = 1, Rows = 2, Follow = 1, Air = 0.95, Margin = 0.24 },`
  If the top edge rides over the band in the game: `Edge = 0.05` for front **and** apron, as in Leaf 44 (not worked out here).
- **Poses worked out** (`sim_t62.py`), deepest point in a bare leg: stand, walk, sprint 0; slide .01; high kick .25 (tunic) and .27 (apron), at the hinge.

## Room for accessories (head cloth and basket)
- Head cloth: collar top y 1.225 behind, 1.150 in front, out to .645. Its ends may hang to about y 1.23.
- Basket on the back: tunic .10 to .11 off the body down to y -.05; band and bow .14 to .24 at y -.22 to -.90, x up to .47: keep that free.
- Sleeves: outer end y .235, .18 off the arm; ties at the outer front corner, y .19 to -.21, .15 off the arm.

## Ids (nothing changed; all new, numbers from 42 up)
| Id, proposal | What |
|---|---|
| `folktunic.stone` (over or top) | tunic, both panels, both sleeves, own #9a7a48 |
| `tiesleeves.stone` (arms) | StoneTieSleeveR/L, own #463c38 |
| `waistapron.stone` (belt) | StoneWaistApron + StoneApronBand, own #5f3944 |

- The tunic needs the band or a sash (`MistWaistWrap` covers y -.08 to -.50, so exactly to the hinge): without one the join shows. The apron without the tunic hangs .06 to .20 away from the trousers; not looked at.
- Hide rules: panels always with the tunic, never with other skirts, coats or aprons; apron as LinenApron, bow as ApronBow.

## Other than the drawing
- The front has a side slit that opens towards the hem (garment drawing: a small one, worn drawing: closed). Closed, the full trousers cut through its side in every sprint.
- Band .27 high, a little lower than drawn; bow ends .5 long, so they stay above the swing of the back panel.
- Sleeves end just above the elbow, or the ties would not show. Less trouser shows (R6 legs).

## Small faults
- Sprint: a small nick in the edge of the tunic where the front thigh comes up, and a sharp corner of the back panel.
- Slide: apron and front fly up flat; high kick: the front crumples at the band.
- The ties are dark on dark: from straight ahead you hardly see them.
- Mustard comes out more orange than drawn in the white preview.

## Checked and not checked
- Checked: all views in the picture, the kick; glb and fbx of the three panels read back (places within .0001, no turn, weights add up to 1, none on the root).
- Not checked: Studio, game light, the real cloth script (dry test, limits of `cloth-kick`), `motion_check`, other dyes, single items and mixes, hair on the collar. Poses are the sums of `sim_t62.py`, not the game.

## Left for Studio
1. Upload `hq_v62.glb`, the three panels as FBX (count 11, 8, 11 bones), the four `_1k` maps (`color_game_1k`).
2. `gen62.py slots`, Kit (9 parts), three cloth entries, dry test. `KuraiClothFar`: the panels as WrapSkirtFront, WrapSkirtBack and LinenApron.
3. Ids, look, hide rules, backups first.
4. Look first: apron over tunic in walk and sprint, then slide and kick once.
