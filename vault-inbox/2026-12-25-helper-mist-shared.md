# Shared Mist pieces, 2026-12-25, mist-shared
**Ready, offline only** (`models/hq_mistshared.glb` with its `_1k` maps, one 1024 sheet). Studio not opened, nothing uploaded.

**Changed since the first version (00:03): load glb and maps together again.** All painting is new (broad stripes, faint pinstripes, calm waist wrap, cloud patches, measured colours), `MistMottleLegShort` is new, and the mottled trousers take another dye. Older parts moved less than .005.

 Picture: `progress/clothing/mist-shared-wip.jpg`.

| Part (R and L unless noted) | Triangles, pair | Size x, y, z | Centre in the limb (R; L has -x) | y from, to | For |
|---|---|---|---|---|---|
| `MistCuffSandal` | 776 | 1.142, .555, 1.530 | .0267, -.7325, -.1675 | -1.010, -.455 | all seven, #2d313c |
| `SandFoot` (from `sandshared`, 542) | | | | | **always with the sandal, tint = skin** |
| `MistStripeSleeve` | 812 | 1.089, 1.766, 1.116 | .0144, .1630, .0002 | -.720, 1.046 | 15, 16, #6a6e82 |
| `MistStripeShin` | 336 | 1.085, .595, 1.088 | .0022, -.2375, 0 | -.535, .060 | 16, #6a6e82 |
| `MistPinArm` (fingerless) | 528 | 1.092, 1.040, 1.097 | .0024, -.3200, 0 | -.840, .200 | 13, #2d313c |
| `MistPinShin` | 336 | 1.085, .595, 1.089 | .0024, -.2375, 0 | -.535, .060 | 13, #2d313c |
| `MistPlainShin` | 336 | 1.083, .595, 1.089 | .0029, -.2375, 0 | -.535, .060 | 15, #2d313c |
| `MistCordShin` | 480 | 1.098, .595, 1.119 | .0015, -.2375, 0 | -.535, .060 | 54, #c6c9cf |
| `MistMottleLeg` | 984 | 1.257, 1.354, 1.308 | .0309, .3650, -.0104 | -.312, 1.042 | 15, **#757a8c** |
| `MistMottleLegShort` | 984 | 1.259, 1.204, 1.310 | .0312, .4400, -.0104 | -.162, 1.042 | 17, **#757a8c** |
| `MistMottleHip` (one part, Torso) | 440 | 2.107, 1.003, 1.105 | .0006, -.9214, 0 | -1.423, -.420 | 15, 17, same dye as the leg |
| `MistWaistWrap` (one part, Torso, belt slot) | 342 | 2.267, .420, 1.305 | -.0016, -.2900, 0 | -.500, -.080 | 13, 17, #c6c9cf |

Exact numbers: `models/mistshared_parts.json`.

## In your own picture
Add `mistshared` (and `sandshared` for `SandFoot`) to `sets` and `tag`, and **hide every part you do not use**: the glb holds all of them, also both mottled legs. Example: `src/look_ms2.json` (run with `look_mshared.py`), rows 13, 15, 16, 17, 54.

## Room
- **Sleeve under a sleeveless tunic:** .022 off the arm at the top, at most .056 at y .10 to .60, .034 to .042 at the wrist; half of that on the side of the body. A tunic edge that lies over the shoulder needs .085 or more there. A glove over the wrist (15): .07 or more, from y -.60 down.
- **Pin arm piece:** at most .046 off the arm. The short sleeve of 13 must reach below y +.15 and stand off .08 or more.
- **Shin pieces:** .045 off the leg. Trousers must reach below y +.03; bottom disappears in the sandal cuff.
- **Sandal cuff:** y -.455 to -.607, .09 off the leg.
- **Waist wrap:** inside is about .10 to .12 off the torso. Whatever lies under it, y -.08 to -.50, at most .09. It covers the top edge of the trousers hip (-.42).
- **Drawn trousers must end above the hem of the modelled ones:** y -.31 with `MistMottleLeg` or `SandGatherLeg`, -.16 with `SandGatherLegShort`.
- `MistMottleLegShort` ends at -.162, so there the drawn trousers must end above -.16.
- **Which plain trousers:** in the drawings of 13, 16 and 54 much of the shin shows. `SandGatherLegShort` (-.162) leaves .29 visible above the cuff, `SandGatherLeg` (-.312) only .14. Take the short one for 13, 16 and 54.

## Colour
- Stripes, mottling and cloth are all dyed by the one tint. Dye #6a6e82 gives light bands of that colour and dark ones of about #414558. Dye #757a8c gives trousers of about #666a7c with patches of #757a8c: the cloth between the patches is painted darker, so **do not use #666a7c as the dye**, that comes out too dark.
- Pinstripes: a trace of blue-grey that no dye colours (7% of the tint mask). Cords: painted dark, the dye only colours the linen.
- The wip picture is in white light, not in game light. The dyes come from the measured list in OUTFIT-BRIEF; the painted parts are worked out from it, not seen in the game.

## Choices
- The plain shin of 15 is its own mesh, `MistPlainShin`: the pinstripes are in the painting, so a dye of the same mesh would still show them.
- `MistMottleLegShort` reads the painting of the long leg, pressed together 14%: no extra place on the sheet, nothing moved.
- **Long gloves of 17:** `LongGlove` of Leaf 3 (sheet d3, y -.80 to .50, 1,196 triangles) has the right length and shape and is fingerless, but on bare arms a thin line of skin shows along its corners and upper edge in this preview; check it in Studio first. `NightGlove` will not do: metal plates, and it ends at y .20. If the lines show in the game too, a clean plain arm piece is one line in `mist_shared.py` (`tube('pln', ...)`).

## Small faults
- Both legs mirror each other, so the patches do too.
- With the long mottled leg only .14 of the plain shin of 15 shows; the drawing shows more.
- Where the two short trouser cuffs meet, a small point of the shin wrap shows between them (54, close up).
- From above, a flat bit of skin shows between toes and toe strap (belongs to `SandFoot`).

## Checked and not checked
- Checked on the plain figure: every combination above standing front, side and back; sprint for 13, 15 and 54, slide for 16, walk for 17. No gaps between trousers, shin and cuff.
- **Not checked:** with the real tops of 13, 15, 16 and 17 (sleeve under tunic, wrap over jacket), kick, game light, Studio.

## Top of the striped sleeve (26 December, after set 9): choose A or B
**Fault:** the top reads a patch of 10 x 10 units over a face of 66 x 66, so six times stretched. The front of the sleeve shows the same pixels, so fine twill or a dark band on the top cannot be painted there without spoiling the front. Picture: `progress/clothing/mist-sleeve-top.jpg`. **The live files `hq_mistshared*` have not changed**; `src/mist_capfix.py` made both repairs beside them.
- **A, maps only:** replace `hq_mistshared_color_game_1k.png` and `_normal_1k.png` by `hq_mistcapa_color_game_1k.png` and `_normal_1k.png` (rough and metal are the same). Top smooth and a quarter darker, without twill or band. Side effect: the light band above the first dark stripe is a quarter darker all round the sleeve. No other pixels changed.
- **B, advised:** upload `MistStripeSleeveR` and `L` again from `hq_mistcapb.glb`; the maps stay as they are. The top gets the stripes and twill of the sleeve itself (1.4 times stretched). Triangles, size, centre and all other parts are the same; only the UV of the two tops differs.
- **Other tops:** `MistPinArm` has no top. The tops of the mottled legs are stretched 3.2 times, the same as `SandGatherLeg`, and lie inside the hip piece; not changed.

## Left for Studio
1. Upload the glb and the four `_1k` maps. Kit slots: sandal and shin pieces = Feet (as `SandShinWrap`), mottled legs and hip = Legs, waist wrap = belt slot, sleeve and arm piece as the present sleeves and `LongWrap`. `slots.json` not changed.
2. Hide rules: `MistCuffSandal` as `SandOpenSandal`, shin pieces as `SandShinWrap`, `MistMottleLeg` and `MistMottleLegShort` as `SandGatherLeg`, `MistMottleHip` as `SandGatherHip`, `MistPinArm` as `LongWrap`.

Files: `src/mist_shared.py`, `build_mshared.ps1 [-Paint] [-NoBuild] -Looks ms2`, `look_mshared.py`, `look_ms*.json`, `pic_ms.py`; `models/hq_mistshared*`, `mistshared_parts.json`. It imports shapes from `sand_shared.py` and `sand_07hd.py`: a change there changes these too.
