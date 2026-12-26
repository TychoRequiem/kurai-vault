# Stone 65, garments (stonecutter, townsman: linen shirt, long leather apron, laced boots), 2026-12-26, stone-60s-b
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-65-wip.jpg` (drawings, all sides, walk, sprint five times, slide, high kick, close, boots, and without the apron). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneWorkShirt (hem y -.84) | Torso | 1,472 | #b5ad98 |
| StoneCutterBib (bib to y -.50, crossed straps, thong with knot and two ends) | Torso | 1,486 | #463c38 |
| StoneCutterSkirt (**with bones**, one panel from side to side) | Torso | 712 | #463c38 |
| StoneLaceBootR/L (with a crossed lace and a bow) | legs | 1,173 each | #574b46 |
| shared: SandGatherHip, SandGatherLegShortR/L #5f3944 | | 440, 492 each | |

**Own parts 6,016; whole look 7,440; one new 1024 sheet v65; 1 panel, 14 bones.** No stand-ins. Free on the sheet (2048 numbers): x 1400 to 2048, y 1400 to 2048.
Drawn: `leaf3_shirt` #b5ad98, `leaf43_pants` #5f3944. Painted, not dyed: laces.

**Files** (`world-art/clothing/src/`): `stone_65hd.py`, and the shared scripts of 63 with the number 65 (`build_t63.ps1 -Nr 65 -Looks t65,t65z,t65c`, see [[2026-12-26-helper-stone63]]). In `models/` (this PC only): `hq_v65.glb`, `hq_v65_stonecutterskirt.fbx` and `.glb`, `hq_v65_*_1k.png`; `stone65_parts.json`, `stone65_bones.json`.

## Moving panel
Apron in one piece as drawn, no band in front: bib and skirt meet in one line at y -.50, same points and normals, so nothing shows there. It runs round both sides to z .46. Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z | Y in the part | Z in the part |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.50 | -.6350 | +.70 | -.4615 |
| r2 | -.88 | -.6595 | +.32 | -.4860 |
| r3 | -1.26 | -.7064 | -.06 | -.5329 |
| r4 | -1.64 | -.7570 | -.44 | -.5835 |
| hem, no bone (tail .26) | -1.90 | | -.70 | |

- **Columns** c1 x +.55, c2 0, c3 -.55. **Prefix** `CS`: `CS_root` (part centre, no weights) > `CS_hold` > `CS_c1_r1` > .. `r4`; 14 bones. **Part centre** -.0002, -1.2000, -.1735; **size** 2.594 x 1.400 x 1.267.
- **Entry for `ClothMotion.Garments`** (shared file not changed; heavy leather as Sand 53):
  `StoneCutterSkirt = { Bones = "CS_c%d_r%d", Side = -1, Follow = 1, Margin = 0.22, Stiff = 20, Damp = 1, Air = 0.55, Swing = 0.4, Sway = 0.006, Flutter = 0.015 },`
- **Dry test with the real cloth script** (`dry_t63.py 65`), deepest point in a bare leg below the hinge zone: **0** in stand, walk, sprint, stop, slide, high kick, jump, thrown, sitting, our walk, sprint, stop, jump; .04 leg out to the side, .10 sweep, .21 side kick, .28 our kick, .33 our sweep (all at the side edges).

## Room for accessories (not mine: head cloth, gloves, tool belt)
- **Gloves:** the shared WorkGlove (47) in #463c38; arms are bare, nothing in the way. Not seen on the figure here.
- **Tool belt:** over the apron at y -.10 to -.45, .16 to .18 off the body in front, .13 at the side; behind lies the thong (y -.30 to -.41, .15 off, knot .20). Nothing may hang in front below y -.50: moving leather.
- Straps lie over the shoulder at x .57 to .77, top y 1.11.

## Ids (nothing changed; all new)
| Id | What |
|---|---|
| top, e.g. `workshirt.stone` | StoneWorkShirt, own #b5ad98 |
| over, e.g. `cutterapron.stone` | StoneCutterBib with StoneCutterSkirt, own #463c38 |
| feet, e.g. `laceboot.stone` | StoneLaceBootR/L, own #574b46 |
| trousers | shared set, maroon |

## Other than the drawing
- **Apron ends just below the knee (y -1.90), as in the drawing, not at mid-shin as in the task:** at -2.06 it covered the trousers completely.
- It stops at the sides and does not reach round onto the back: a leg that swings back would go through it. Behind you see the edges only from the side.
- Shirt neck close to the neck instead of a wide round opening. Shirt hem a little higher.
- Linen comes out yellowish in the preview, as `stone-shared` found with this dye; if the game shows it too, use #bfbdb7.

## Small faults
- Slide: a bit of trouser shows beside the raised apron. High kick: the apron folds up over the leg, as Sand 53.
- Boots look rather grey and close in tone to the apron; judge in the game light.
- Bow of the lace is small and partly under the trouser hem.
- Without the apron: three small marks on the back of the shirt where the thong draws it in.
- Shared parts, not changed: line across the trousers at the hip.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (14 bones, places within .0001, no turn, at most 4 bones per point, none on the root); dry test.
- Not checked: Studio, game light, other dyes, apron over other tops, boots under other trousers (top y -.04 in the leg, needs a hem that covers it), WorkGlove, hair on the straps, small body.

## Left for Studio
1. Upload `hq_v65.glb`, the panel as FBX (count 14 bones), the four `_1k` maps.
2. `gen63.py 65 slots`, Kit (5 parts), the cloth entry.
3. Ids and look above, backups first.
4. Hide rules: bib and skirt always together, as WorkBib of Sand 53, never with long skirts, coats or capes; boots hide sandals, feet and shin wraps.
5. Look first: linen and boots in our light, then sprint and slide once.
