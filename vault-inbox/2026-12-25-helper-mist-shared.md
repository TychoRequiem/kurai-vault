# Shared Mist pieces, 2026-12-25, mist-shared
**Usable now, offline only** (`models/hq_mistshared.glb` with its `_1k` maps). Names, sizes and UV places are fixed; only the painting may still get calmer. Studio not opened, nothing uploaded. Picture: `progress/clothing/mist-shared-wip.jpg`.

| Part (R and L unless noted) | Triangles, pair | Size x, y, z | Centre in the limb (R; L has -x) | y from, to | For |
|---|---|---|---|---|---|
| `MistCuffSandal` | 776 | 1.142, .555, 1.530 | .0267, -.7325, -.1675 | -1.010, -.455 | all seven, #303136 |
| `SandFoot` (from `sandshared`, 542) | | | | | **always with the sandal, tint = skin** |
| `MistStripeSleeve` | 812 | 1.089, 1.766, 1.116 | .0144, .1630, .0002 | -.720, 1.046 | 15, 16, #6c6b74 |
| `MistStripeShin` | 336 | 1.085, .595, 1.087 | .0022, -.2375, 0 | -.535, .060 | 16, #6c6b74 |
| `MistPinArm` (fingerless) | 528 | 1.092, 1.040, 1.097 | .0024, -.3200, 0 | -.840, .200 | 13, #34353b |
| `MistPinShin` | 336 | 1.085, .595, 1.089 | .0024, -.2375, 0 | -.535, .060 | 13, #34353b |
| `MistPlainShin` | 336 | 1.083, .595, 1.089 | .0029, -.2375, 0 | -.535, .060 | 15, #2f3035 |
| `MistCordShin` | 480 | 1.093, .595, 1.120 | .0017, -.2375, 0 | -.535, .060 | 54, #d0cfcb |
| `MistMottleLeg` | 984 | 1.257, 1.354, 1.308 | .0309, .3650, -.0104 | -.312, 1.042 | 15, 17, #5c5f67 |
| `MistMottleHip` (one part, Torso) | 440 | 2.107, 1.003, 1.105 | .0006, -.9214, 0 | -1.423, -.420 | 15, 17, same dye as the leg |
| `MistWaistWrap` (one part, Torso, belt slot) | 342 | 2.268, .420, 1.308 | -.0025, -.2900, -.0010 | -.500, -.080 | 13, 17, #d0cfcb |

Exact numbers: `models/mistshared_parts.json`.

## In your own picture
Add `mistshared` (and `sandshared` for `SandFoot`) to `sets` and `tag`, and **hide every part you do not use**: the glb holds all of them. Load glb and maps together again after an update.

## Room
- **Sleeve under a sleeveless tunic:** .022 off the arm at the top, at most .056 at y .10 to .60, .034 to .042 at the wrist; half of that on the side of the body. A tunic edge that lies over the shoulder needs .085 or more there. A glove over the wrist (15): .07 or more, from y -.60 down.
- **Pin arm piece:** at most .046 off the arm. The short sleeve of 13 must reach below y +.15 and stand off .08 or more.
- **Shin pieces:** .045 off the leg. Trousers must reach below y +.03; bottom disappears in the sandal cuff.
- **Sandal cuff:** y -.455 to -.607, .09 off the leg.
- **Waist wrap:** inside is about .10 to .12 off the torso. Whatever lies under it, y -.08 to -.50, at most .09. It covers the top edge of the trousers hip (-.42).
- **Drawn trousers must end above the hem of the modelled ones:** y -.31 with `MistMottleLeg` or `SandGatherLeg`, -.16 with `SandGatherLegShort`.
- **Which plain trousers:** in the drawings of 13, 16 and 54 much of the shin shows. `SandGatherLegShort` (-.162) leaves .29 visible above the cuff, `SandGatherLeg` (-.312) only .14. Take the short one for 13, 16 and 54.
