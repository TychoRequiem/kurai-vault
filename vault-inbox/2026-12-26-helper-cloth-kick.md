# Cloth in sweep, slide and high kick, 2026-12-26 (cloth-kick)
**ON DISK, dry test passed, NOT in the game yet.** Picture, before and after: `progress/clothing/cloth-kick-dry-test.jpg` (only on this PC, git ignores pictures there). Tag in the script: `KuraiClothKick 2026-12-26`.

## Cause: not the fast turn, but the floor
- With the force of turning switched off, the sweep gives the same heights. A cap on wind or turning speed would have done nothing.
- **Sweep:** when the body goes low, the script feels for the floor and pushes the cloth out of it, without a limit. On flat ground the hem in front stays at the belly (highest .65 above the hinge). With a floor 1.2 studs nearer (slope, step, something under the player) the front of Leaf 44 stands at 110 to 140 degrees at .35 and .5 of the clip, hem up to 1.6 above the hinge: the picture that was seen in Studio. **That a near floor was the reason there is my conclusion from these numbers; I could not look in Studio.**
- **Slide:** the same floor rule let the front crumple. **High kick:** that crumpling too, and cloth folding back over the raised leg to the belly.

## Fix (only while the body is low or leans far, and .3 s after)
| Value | What |
|---|---|
| `Lift` 70 in front, 135 behind | most degrees that a piece may stand up against the torso; may be set per garment |
| `LIDMORE` .1 | a raised leg takes the limit along for the columns over it, 6 degrees above the leg; the leg still pushes last |
| `LIDFALL` 9 | the limit comes down at 9 radians a second, so that it does not snap |
| Floor | does not push the front any more: the hem may go into the floor. Behind it still does, but never above the hinge |
| `Fold` | the front does not fold back to the belly |
| When | torso leans past up .8, or is .53 lower than standing. Our sprint reaches .84 and .49: it stays outside |

## Before > after, front: hem above the hinge in studs (seconds above it). Minus = below
Near floor = 1.2 studs nearer. Bunching = hinge to hem at its shortest, 1 = smooth. Last column: highest hem, **the same before and after for every point, within .001 stud** (made-up and our own clips).

| Garment | Sweep, near floor | Sweep, flat floor | Slide | Kick | Bunching in the kick | Not changed: stand / walk / sprint / stop / jump |
|---|---|---|---|---|---|---|
| Sand 7 | 1.11 > -0.05 (0.60 > 0.00 s) | 0.01 > -0.04 (0.05 > 0.00 s) | 0.29 > -0.09 (0.15 > 0.00 s) | 0.65 > 0.47 (0.30 > 0.20 s) | 0.42 > 0.62 | -1.20 / -0.69 / 0.51 / 0.51 / 0.51 |
| Sand 8 | 1.29 > -0.33 (0.60 > 0.00 s) | -0.02 > -0.32 (0.00 > 0.00 s) | 0.25 > -0.23 (0.13 > 0.00 s) | 0.17 > 0.00 (0.07 > 0.00 s) | 0.67 > 0.91 | -1.22 / -0.85 / 0.23 / 0.24 / 0.23 |
| Sand 9 | 1.31 > -0.05 (0.62 > 0.00 s) | 0.16 > -0.05 (0.20 > 0.00 s) | 0.16 > -0.14 (0.10 > 0.00 s) | 1.70 > 1.70 (0.43 > 0.38 s) | 0.39 > 0.69 | -1.28 / -0.68 / 0.46 / 0.46 / 0.45 |
| Sand 10 | 0.50 > 0.29 (0.78 > 0.78 s) | 0.35 > 0.29 (0.78 > 0.78 s) | 0.11 > 0.03 (0.98 > 0.97 s) | 1.07 > 1.12 (0.58 > 0.55 s) | 0.34 > 0.89 | -0.32 / -0.16 / 0.30 / 0.30 / 0.30 |
| Mist 57 | 0.53 > 0.19 (0.73 > 0.62 s) | 0.30 > 0.19 (0.57 > 0.62 s) | 0.07 > -0.03 (0.15 > 0.00 s) | 1.21 > 1.33 (0.45 > 0.43 s) | 0.40 > 0.86 | -0.48 / -0.31 / 0.32 / 0.31 / 0.32 |
| Mist 59 | 0.55 > 0.14 (0.68 > 0.32 s) | 0.19 > 0.15 (0.45 > 0.32 s) | -0.02 > -0.15 (0.00 > 0.00 s) | 1.35 > 1.22 (0.45 > 0.42 s) | 0.36 > 0.86 | -0.56 / -0.38 / 0.28 / 0.28 / 0.29 |
| Sand 11 | 0.79 > 0.07 (0.62 > 0.02 s) | 0.03 > 0.07 (0.03 > 0.02 s) | 0.03 > -0.05 (0.08 > 0.00 s) | 1.37 > 1.39 (0.33 > 0.32 s) | 0.30 > 0.56 | -1.22 / -0.68 / 0.47 / 0.46 / 0.47 |
| Sand 12 | 1.23 > 0.17 (0.62 > 0.33 s) | 0.33 > 0.17 (0.45 > 0.33 s) | 0.21 > -0.10 (0.15 > 0.00 s) | 1.85 > 1.53 (0.48 > 0.43 s) | 0.31 > 0.42 | -1.05 / -0.63 / 0.53 / 0.53 / 0.52 |
| Sand 48 | 1.23 > 0.17 (0.62 > 0.33 s) | 0.32 > 0.17 (0.47 > 0.33 s) | 0.21 > -0.10 (0.15 > 0.00 s) | 1.78 > 1.52 (0.47 > 0.43 s) | 0.31 > 0.42 | -1.05 / -0.63 / 0.53 / 0.53 / 0.53 |
| Sand 53 | 1.04 > 0.03 (0.60 > 0.02 s) | 0.07 > 0.03 (0.07 > 0.02 s) | -0.04 > -0.19 (0.00 > 0.00 s) | 1.62 > 1.33 (0.43 > 0.32 s) | 0.38 > 0.65 | -1.24 / -0.79 / 0.36 / 0.36 / 0.36 |
| Mist 56 | 1.65 > 0.05 (0.62 > 0.02 s) | 0.05 > 0.05 (0.08 > 0.02 s) | 0.32 > -0.19 (0.23 > 0.00 s) | 1.64 > 1.37 (0.40 > 0.32 s) | 0.33 > 0.60 | -1.24 / -0.83 / 0.45 / 0.45 / 0.46 |
| Leaf 43 | 1.22 > 0.15 (0.63 > 0.32 s) | 0.44 > 0.15 (0.47 > 0.32 s) | 0.36 > 0.06 (1.00 > 0.97 s) | 1.85 > 1.58 (0.48 > 0.42 s) | 0.43 > 0.73 | -1.00 / -0.48 / 0.67 / 0.67 / 0.67 |
| Leaf 44 | 1.61 > 0.19 (0.63 > 0.28 s) | 0.33 > 0.19 (0.38 > 0.28 s) | 0.23 > -0.01 (0.17 > 0.00 s) | 1.82 > 1.44 (0.53 > 0.42 s) | 0.35 > 0.50 | -1.07 / -0.57 / 0.56 / 0.57 / 0.56 |
| Sand 52 | 1.11 > -0.04 (0.60 > 0.00 s) | 0.01 > -0.04 (0.05 > 0.00 s) | 0.29 > -0.08 (0.15 > 0.00 s) | 0.65 > 0.47 (0.30 > 0.20 s) | 0.42 > 0.62 | -1.20 / -0.68 / 0.51 / 0.51 / 0.51 |
| Mist 14 | 0.96 > 0.31 (0.62 > 0.25 s) | 0.41 > 0.31 (0.38 > 0.25 s) | 0.10 > -0.13 (0.13 > 0.00 s) | 1.65 > 1.54 (0.50 > 0.42 s) | 0.40 > 0.63 | -0.79 / -0.48 / 0.38 / 0.39 / 0.39 |
| Mist 15 | 0.74 > 0.31 (0.70 > 0.42 s) | 0.32 > 0.31 (0.67 > 0.42 s) | 0.08 > -0.04 (0.15 > 0.00 s) | 1.26 > 1.24 (0.52 > 0.47 s) | 0.36 > 0.66 | -0.63 / -0.34 / 0.39 / 0.38 / 0.39 |
| Sand 50 | 1.45 > 0.23 (0.65 > 0.32 s) | 0.33 > 0.23 (0.37 > 0.32 s) | 0.17 > -0.06 (0.13 > 0.00 s) | 1.49 > 1.48 (0.52 > 0.43 s) | 0.36 > 0.59 | -1.02 / -0.54 / 0.48 / 0.47 / 0.48 |
| Mist 16 | 0.62 > 0.20 (0.72 > 0.60 s) | 0.32 > 0.20 (0.67 > 0.62 s) | 0.06 > -0.03 (0.13 > 0.00 s) | 1.22 > 1.26 (0.45 > 0.43 s) | 0.38 > 0.83 | -0.60 / -0.32 / 0.32 / 0.33 / 0.32 |
| Mist 18 | 1.01 > -0.03 (0.60 > 0.00 s) | 0.11 > -0.03 (0.17 > 0.00 s) | 0.08 > -0.21 (0.07 > 0.00 s) | 1.44 > 1.32 (0.47 > 0.32 s) | 0.31 > 0.60 | -1.23 / -0.76 / 0.40 / 0.39 / 0.39 |
| Mist 54 | 0.95 > 0.41 (0.62 > 0.43 s) | 0.65 > 0.41 (0.53 > 0.43 s) | 0.23 > -0.03 (0.20 > 0.00 s) | 1.73 > 1.63 (0.50 > 0.42 s) | 0.41 > 0.61 | -0.78 / -0.41 / 0.48 / 0.48 / 0.48 |
| Mist 55 | 0.17 > -0.17 (0.52 > 0.00 s) | -0.04 > -0.21 (0.00 > 0.00 s) | -0.57 > -0.57 (0.00 > 0.00 s) | 2.09 > 1.50 (0.40 > 0.32 s) | 0.29 > 0.37 | -1.05 / -0.70 / 0.35 / 0.34 / 0.35 |
| Mist 58 | 1.20 > -0.13 (0.60 > 0.00 s) | 0.07 > -0.12 (0.20 > 0.00 s) | 0.06 > -0.22 (0.07 > 0.00 s) | 1.54 > 1.51 (0.42 > 0.37 s) | 0.32 > 0.48 | -1.11 / -0.72 / 0.34 / 0.35 / 0.34 |

- **Sand 49** (trouser legs): no change. **Backs:** practically no change on flat ground; in a slide they still lie on the floor behind the body.
- **Made-up high kick** (body stays up, leg 112 degrees): no change, hem 1.4 above the hinge on average; there the cloth lies on the leg.
- **Work:** sums counted: walk +.05%, sprint +.14%, sweep and slide +1 to 2%. Crowd test all right. Not measured in milliseconds.

## Got worse, small
- Our kick: side of the thigh deeper in the cloth for a moment in Sand 9, 12, 48, Leaf 43, 44, Mist 54, 55, 57 (.07 to .34 > .19 to .47 stud), in about as many points as before. Better in Sand 10, 50, 53, Mist 15, 18, 56, 59.
- Our kick: hem .02 to .12 higher in Sand 10, 11, Mist 16, 57; it bunches up less there.
- Slide with legs turned out: Sand 12, 48, Mist 56 0 > .07 to .11 in 1 to 2% of the points; Sand 7, 9, Leaf 43, Sand 50 better.
- Our kick at 30 frames a second: the biggest jolt of a point is up to a quarter larger (Leaf 44, Mist 58); at 60 and 144 the same or smaller.
- On a slope or step the hem in front may go into the ground.
**Still there:** in the high kick the cloth goes up with the leg, hem 1.2 to 1.7 above the hinge in most garments, for .3 to .5 s.

## Into the game (another agent)
1. `cloth-motion/pack.ps1`, backup of `KuraiWardrobeNet.ClothMotion`, then load as before. Only this script changes. No Luau program here: check first that `loadstring` compiles it.
2. Look, Leaf 44 and Sand 7: sweep at .35 and .5, on flat ground **and on a slope or step**; high kick at .3, .45 and .55; slide from the front with one Mist (16 or 58), with the real slide clip (the dry test has a made-up one). Then sprint and walk once: must look as before.
3. New Stone garments get the limits by themselves.

**Undo:** `ClothMotion_main_2026-12-26.luau` (= the script before this).
**Test:** `dry-test/run.ps1 -Only lift` (new, `lift.js`, half a minute, all garments); `$env:FLOOR = "1.2"` for the near floor.