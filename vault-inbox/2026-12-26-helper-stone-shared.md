# Shared Stone pieces, 2026-12-26, stone-shared
**Ready, offline only.** Picture: `progress/clothing/stone-shared-wip.jpg`. Only one new shape was needed, the balloon trouser leg in two lengths; the rest is reuse. Studio not opened, nothing uploaded.

## Which piece for which outfit
Everything except the two legs marked NEW is a part that exists and only gets another dye. Numbers = y in the limb (R6 limb runs from +1 to -1).

| Piece in the drawing | Part, model | y | Outfits and dye |
|---|---|---|---|
| Sandal with cuff | `MistCuffSandal` (mistshared) + `SandFoot` (sandshared, skin) | -1.010 to -.455 | 19, 20, 21, 22, 23, 60, 61, 63: #303136 |
| Sandal with loose ankle strap, bare ankle | `SandOpenSandal` + `SandFoot` (sandshared) | -1.010 to -.490 | 24, 64: #303136 |
| Straw thong sandal | `StrawThong` (mist59) | -1.010 to -.478 | 62 |
| Laced boot | none, belongs to 65 alone | | 65 |
| Shin wrap | `SandShinWrap` (sandshared) | -.535 to .060 | 19, 22 linen #b5ad98; 20, 60, 63 brown #463c38; 21, 23, 61 dark #303136 |
| Trousers gathered below the knee | `SandGatherLegShort` + `SandGatherHip` | -.162 to 1.042 | 19, 20, 23 #463c38 (19 darker); 21, 63 tan #989286; 22 #303136; 65 maroon #5f3944 |
| Balloon trousers, gathered below the knee | **NEW `StoneBalloonLeg`** (stoneshared) + `SandGatherHip` | -.212 to 1.03 | 60 maroon #5f3944, 61 mustard #8c7c4e |
| Balloon trousers to the ankle | **NEW `StoneBalloonLong`** (stoneshared) + `SandGatherHip` | -.402 to 1.03 | 24 #303136; 62, 64 #463c38 |
| Long maroon sleeve, straight hem | `PlainSleeve` (sand10, sheet v10) | -.740 to 1.044 | 19 R, 22 R, 60 R, 64 R: #5f3944 |
| Fitted long sleeve | `NightSleeve` (sand09, sheet v09) | -.700 to 1.042 | 20 #463c38; 23 and 64 L #303136 |
| Long fingerless glove | `LongGlove` (leaf3, sheet d3) | -.800 to .500 | 19 L, 60 L, 63 L: #303136 |
| Short fingerless glove | `HalfGlove` (leaf43low, sheet l43) | -.855 to -.415 | 21 both, 60 R: #303136 |
| Full glove | `WorkGlove` (acc47, sheet s47), accessory | -.950 to -.425 | 23 #303136, 65 #463c38 |
| Wound forearm | `LongWrap` (sand07, sheet v07) | -.820 to .200 | 24, 61 linen #b5ad98; 22 L #303136 |
| Wound waist sash | `MistWaistWrap` (mistshared), belt slot | -.500 to -.080 | 20, 22, 23, 63 maroon #5f3944; 60 #574b46; 64 #303136 |

R = right arm of the figure (left in the front drawing), L = left arm. Take one side only where one is named.
**Not shared, for the outfit itself:** side panel at the hip (19, 22: maroon, moving cloth; nearly the same panel, so 22 can start from the one of 19), leather belts (21, 24), tie-on sleeve covers (62), all tops, capes and aprons.

## New: sheet `stoneshared` (one map set, 1024 x 512 in the game)
| Part (R and L) | Triangles, pair | Size x, y, z | Centre (R; L has -x) |
|---|---|---|---|
| `StoneBalloonLeg` | 1,112 | 1.314, 1.254, 1.442 | .0904, .4150, .0006 |
| `StoneBalloonLong` | 1,112 | 1.314, 1.444, 1.442 | .0904, .3200, .0006 |

- Exact numbers: `models/stoneshared_parts.json`. Files: `models/hq_stoneshared.glb` and its four `_1k` maps (on this PC only, `.gitignore` keeps models out of git).
- **In your picture:** add `stoneshared` to `sets` and `tag`, hide the leg you do not use (the glb holds both). For one sleeve or glove, name the side (`PlainSleeveR`): `src/look_stshared.py` allows that in `show` and `tint`. Examples per outfit: `O` in `src/looks_st.py`.
- **Room for panels and aprons (24, 62, 64):** the long leg stands off at most .25 outside and .22 in front and behind, at leg y about -.17 (torso y -2.17); at y .20 it is .18 and .16, at .50 about .10. A panel that hangs in front needs .03 more.
- Short leg: the same distances, the widest point at about leg y 0.
- Drawn trousers must end above the hem: y -.21 (short), -.40 (long).

## Seen in the pictures
- Checked standing front, side, back, sprint; also walk (60), slide (24): no gaps between trousers, shin wrap and cuff; between the long leg and the ankle strap .09 of bare ankle shows, as drawn.
- `SandShinWrap`, `LongWrap`, `MistWaistWrap`, `PlainSleeve` and `NightSleeve` take the brown, dark and maroon dyes well: no new dark wrap or plain sleeve needed.
- Linen #b5ad98 on `SandShinWrap` and `LongWrap` comes out yellowish here; the paint is warm itself. If the game shows it too, use #bfbdb7 (Sand) there.

## Small faults
- `LongGlove`: thin line of skin along its corners in the preview (known since Mist).
- `PlainSleeve` and `NightSleeve`: a hair of skin at the front corners of the shoulder on the plain figure.
- A line runs across where the hip lies over the leg, as with the Sand and Mist trousers; it shows most in mustard (61). Covered by the skirts of 20, 21, 62, 63.
- Both legs mirror each other, so the folds do too.

## Not checked
With the real tops, panels and aprons; 19, 21, 23, 62, 63 and 65 as a combination (their parts, except `HalfGlove`, `StrawThong` and `WorkGlove`, were seen in others); kick; game light; Studio.

## Left for Studio
1. Upload the glb and the four `_1k` maps. Kit slot Legs, as `SandGatherLeg`; hide rules the same. `slots.json` not changed.
2. Dyes that the reused items may miss: see the table (maroon, mustard, brown, tan, #303136).

Sources: `src/stone_shared.py`, `build_stshared.ps1 [-Paint] [-NoBuild] -Looks st3`, `looks_st.py`, `look_stshared.py`, `pic_st.py`. It imports from `sand_shared.py` and `sand_07hd.py`.
