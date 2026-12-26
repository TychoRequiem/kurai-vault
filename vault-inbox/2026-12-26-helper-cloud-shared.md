# Shared Cloud pieces, 2026-12-26, cloud-shared
**Ready, offline only.** Picture: `progress/clothing/cloud-shared-wip.jpg`. Eight new shapes on one sheet (`cloudshared`, 1024 in the game), the rest is reuse. Studio not opened, nothing uploaded.

## Which piece for which outfit
Numbers = y in the limb (R6 limb runs from +1 to -1). Dyes: black #2b2b2e, charcoal #434346, light grey #9a9b9b, white #d0cfcb, crimson #5f3944.

| Piece in the drawing | Part, model | y | Outfits and dye |
|---|---|---|---|
| Open sandal with ankle strap, bare ankle | `SandOpenSandal` + `SandFoot` (sandshared, skin) | -1.010 to -.490 | 26, 30, 67: black |
| Sandal with closed heel and cuff | `MistCuffSandal` (mistshared) + `SandFoot` | -1.010 to -.455 | 25, 27, 28, 29, 66, 69, 70: black |
| White shin wrap | `SandShinWrap` (sandshared) | -.535 to .060 | 27, 29: white; 69: black |
| Shin wrap with crossed black cord | **NEW `CloudCordShin`**; the dye colours only the linen. (`MistCordShin` shows as a white spot between the black balloon legs) | -.535 to -.150 | 28: white |
| Black leg covering under the shin guard | `MistPlainShin` (mistshared) | -.535 to .060 | 25, 66: black |
| Light grey shin guard with ties | **NEW `CloudShinGuard`**, over `MistPlainShin` | -.485 to -.075 | 25, 66: light grey |
| Hard forearm guard with ties | **NEW `CloudArmGuard`** | -.721 to .050 | 28, 69: light grey; 67: #5c5d62 (charcoal disappears against the black sleeve) |
| Crimson and white striped forearm | **NEW `CloudStripeArm`** | -.720 to .025 | 26: crimson (white stripes are in the sheet) |
| Crimson and white long arm sleeve | **NEW `CloudStripeSleeve`** | -.720 to .620 | 66: crimson |
| Charcoal and light grey striped forearm, shin | **NEW `CloudAshArm`, `CloudAshShin`** | -.720 to .025; -.535 to .060 | 70: charcoal (light stripes are in the sheet) |
| Wide pleated trousers | **NEW `CloudPleatLeg` + `CloudPleatHip`**: shape and bones of Sand 49 (`DuskLeg`, joined to the leg, 8 bones each), new pleated painting | -.455 to 1.04 | 26: black; 30: light grey |
| Trousers gathered below the knee | `SandGatherLegShort` + `SandGatherHip` (sandshared) | -.162 to 1.042 | 25, 29, 70: charcoal |
| Balloon trousers, below the knee | `StoneBalloonLeg` (stoneshared) + `SandGatherHip` | -.212 to 1.03 | 28: black; 69: white |
| Balloon trousers to the ankle | `StoneBalloonLong` (stoneshared) + `SandGatherHip` | -.402 to 1.03 | 67: black |
| Straight trousers to below the knee | `StraightShort` + `StraightHip` (mist57) | -.12 to 1.04 | 27: light grey |
| Straight knee-length trousers | `WideShort` + `WideHip` (leaf46hd) | .03 to 1.04 | 66: crimson |
| Long fingerless arm sleeve | `LongGlove` (leaf3, sheet d3) | -.80 to .50 | 25: black |
| Plain black forearm wrap | `LongWrap` (sand07, sheet v07) | -.82 to .20 | 29: black |
| Fitted long sleeve | `NightSleeve` (sand09, sheet v09) | -.70 to 1.04 | 67: black |
| Long loose sleeve | `PlainSleeve` (sand10, sheet v10) | -.74 to 1.04 | 30: light grey |
| Glove | `WorkGlove` (acc47), accessory | -.95 to -.43 | 30: black |
| Wound waist sash | `MistWaistWrap` (mistshared), belt slot | -.50 to -.08 | 25, 67, 69: crimson; 68: white; 28: black |

**Not shared, for the outfit itself:** rope belt (26), black wrap with two stripes (27), rope over the chest (28), cord belts (29, 70), flat belt (30), pleated skirt and cloth shoes (68), split skirt (70), straight long trousers, apron and wooden sandals (71; `SeamLeg` of sand10 is only a stand-in, it has a knee seam and a gathered hem; `StrawThong` of mist59 is closest), all tops, coats and hoods.
**69** is drawn with black wound shins, not with a shin guard (the old prompt text said guard).

## New: sheet `cloudshared`
| Part (R and L unless noted) | Triangles, pair | Size x, y, z | Centre in the limb (R; L has -x) |
|---|---|---|---|
| `CloudShinGuard` | 824 | 1.228, .410, 1.299 | .0192, -.2800, -.0237 |
| `CloudArmGuard` | 1,128 | 1.264, .771, 1.316 | .0461, -.3354, -.0140 |
| `CloudStripeArm` | 432 | 1.090, .745, 1.100 | .0046, -.3477, 0 |
| `CloudStripeSleeve` | 576 | 1.102, 1.340, 1.108 | .0037, -.0500, 0 |
| `CloudAshArm` | 432 | 1.095, .745, 1.101 | .0021, -.3477, 0 |
| `CloudAshShin` | 336 | 1.082, .595, 1.089 | .0011, -.2375, 0 |
| `CloudCordShin` | 432 | 1.109, .385, 1.096 | .0052, -.3425, 0 |
| `CloudPleatHip` (one part, Torso) | 440 | 2.131, .953, 1.185 | 0, -.9767, 0 |
| `CloudPleatLeg` (moving, own files) | 1,752 | 1.428, 1.497, 1.624 | .1542, .2935, -.0008 |

- **Files** (`world-art/clothing/models/`, on this PC only, except the json): `hq_cloudshared.glb` (all still parts) with four `_1k` maps, `hq_cloudshared_cloudpleatlegr` and `..legl` as `.fbx` and `.glb`, `cloudshared_parts.json`, `cloudshared_bones.json`.
- **Stripes:** the dye colours only the dark bands. White and light grey are in the painting, as bright as cloth dyed #d0cfcb and #9a9b9b. Two paintings, so 26/66 and 70 each have their own meshes.
- **Guards** take any dye; the cords are painted black.
- **Pleated legs:** 8 bones each, joined to the leg, same names (`WR_`, `WL_`) and places as `DuskLeg` of Sand 49. In `ClothMotion.luau`: copy the two lines `DuskLegR` and `DuskLegL` under the new names, nothing else.
- **In your own picture:** `src/looks_cl.py` has 25 to 30, 66, 67, 69, 70 as examples in `O`; `src/look_clshared.py` shows still parts and moving legs together. Hide what you do not use: the glb holds all.

## Room
- Shin guard: at most .14 in front, .10 outside, cords .03 more; `MistPlainShin` (.045) belongs under it. Drawn trousers as with the trouser leg you use.
- Arm guard: .13 to .18 outside, .09 in front and behind, cords .03 and bows .06 more in front; open on the side of the body, where only the cords run. A sleeve under it at most .06; a short sleeve must end above y +.05.
- Striped sleeve: .05 off the arm, its top edge at y .62 is closed; a tunic over it needs .08.
- Pleated trousers: as Sand 49 (hem .35 outside, .31 in front and behind); nothing else fits over the leg. The coat of 30 needs .03 more than that.

## Small faults
- R6 shins are short: under gathered trousers the shin guard is a low band, not the tall plate of the drawing.
- The pleated trousers have the outline of a skirt when you stand still; a painted shadow marks the two legs. The two legs touch, as with Sand 49.
- A faint line across the hip where the leg comes out (all wide trousers have it).
- 27: one or two white pixels of the shin wrap between the legs in front, under `StraightShort`.
- `LongGlove` (25): the known thin line of skin along the corners.
- `WideShort` (66): its painted folds are darker than in the drawing.
- Light greys look beige in this preview; dyes not tuned, as agreed.

## Checked and not checked
- Checked on the plain figure: standing front and back for all ten outfits, side for 26, 28, 30, 66, 69; walk 26 and 28; sprint 25, 26, 28, 30, 66, 69; slide 25, 26, 28, 66. FBX read back: 8 bones, places and weights right. The angles of the moving legs are the estimates of Sand 49.
- **Not checked:** with the real tops, coats and aprons; `WorkGlove` (30) and the sash of 68; kick; the cloth script; game light; Studio.

## Left for Studio
1. Upload the glb, the two FBX files and the four `_1k` maps. Kit slots: shin guard, `CloudAshShin` and `CloudCordShin` = Feet (as `SandShinWrap`); striped arms and sleeve as `LongWrap`; `CloudArmGuard` as `PlateGuard`; pleated hip and legs = Legs (as `DuskHip`, `DuskLeg`). `slots.json` not changed.
2. Hide rules the same as those parts; the shin guard goes off with boots and with trousers that reach below y -.31.
3. The two lines in the cloth script.

Sources: `src/cloud_shared.py`, `build_clshared.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks cl1,cl2,cl3`, `looks_cl.py`, `look_clshared.py`, `skirt_fbxcl.py`, `pic_cl.py`. It imports `sand_49hd.py` and `skirt_49.py`. Free on the sheet (2048 numbers): y 1950 to 2030, and x 1000 to 2030 from y 1700 down.

**Changed later on 26 December (cloud-66-68):** the colour map `hq_cloudshared_color_game` (and `_1k`) lost 70% of its warm cast, painted white and light grey stripes included (`src/white_c66.py`; old maps beside it as `..._2026-12-26.png`, `..._2026-12-26_1k.png`): white and light grey are neutral now, seen in `checks/cl1.jpg`. Run that script again after a new `-Paint`.
