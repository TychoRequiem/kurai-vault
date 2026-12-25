# Bell Body (Taijutsu)

You stand still and take the blow; your body answers as a bronze bell, a breath later.

Length 2.8 s. **19 parts in total, at most 14 visible at once, 3 emitters (37 particles), 6 sheets, 18392 triangles in the file.** Debris after 3.0 s.

- **Import:** `bell_body.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.26 arms crossed before the face, 0.56 takes the blow, holds still, 1.20 opens the arms, 2.50 stands. Attacker: 0.50 punches, 0.90 stuck, 1.18 thrown back, 1.64 sits.

**Mind:** `bell_front` and `bell_back` are two halves so that the near side is drawn after the person inside: turn the effect so that `front` faces the camera of the player who watches. The time between blow (0.50) and tone (1.10) can be stretched. A PointLight in the film (orange, at the blow and both tones) is not in the files. Emitters `dust_1`, `dust_2`, `dust_3` are one emitter that fires three times; 3 has a lower speed.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| bell_back | bell_back | shell | bell | 0.30, 1.87 | 5.9 x 0.3 x 2.9 > 6.2 x 6.7 x 3.1 > 5.9 x 6.3 x 2.9 | #ffcb72 > #bb8952 > #d39d5c > #bb8952 | 1.00 > 0.20 > 0.02 |
| glow_back | glow_back c0..c2 | shell | glow | 0.50, 1.87 | 5.9 x 6.4 x 3.0 > 6.2 x 6.7 x 3.1 > 5.9 x 6.4 x 3.0 | #ffcb72 > #df6a21 > #da5d1d > #fdc66f | 0.00 > 0.14 > 0.05 |
| bell_front | bell_front | shell | bell | 0.30, 1.87 | 5.9 x 0.3 x 2.9 > 6.2 x 6.7 x 3.1 > 5.9 x 6.3 x 2.9 | #ffcb72 > #bb8952 > #d39d5c > #bb8952 | 1.00 > 0.70 > 0.02 |
| glow_front | glow_front c0..c2 | shell | glow | 0.50, 1.87 | 5.9 x 6.4 x 3.0 > 6.2 x 6.7 x 3.1 > 5.9 x 6.4 x 3.0 | #ffcb72 > #df6a21 > #da5d1d > #fdc66f | 0.00 > 0.14 > 0.05 |
| crown | crown | solid | bell | 0.40, 2.17 | 1.2 x 0.8 x 0.6 > 1.5 x 1.1 x 0.8 > 0.3 x 0.3 x 0.2 | #8e653c | 0.00 |
| shard1 | shard1 | solid | bell | 1.87, 2.80 | 2.5 x 3.0 x 3.1 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard2 | shard2 | solid | bell | 1.87, 2.80 | 3.3 x 3.1 x 1.9 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard3 | shard3 | solid | bell | 1.87, 2.80 | 1.3 x 2.9 x 3.6 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard4 | shard4 | solid | bell | 1.87, 2.80 | 3.1 x 2.9 x 1.9 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard5 | shard5 | solid | bell | 1.87, 2.80 | 2.5 x 3.0 x 3.0 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard6 | shard6 | solid | bell | 1.87, 2.80 | 3.3 x 3.2 x 1.3 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard7 | shard7 | solid | bell | 1.87, 2.80 | 1.6 x 3.6 x 3.2 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard8 | shard8 | solid | bell | 1.87, 2.80 | 3.3 x 3.6 x 1.5 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard9 | shard9 | solid | bell | 1.87, 2.80 | 1.5 x 3.6 x 3.5 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| shard10 | shard10 | solid | bell | 1.87, 2.80 | 4.1 x 1.8 x 4.0 | #c79051 > #9f7041 > #996c3f > #91663c | 0.00 |
| grit1 | grit1 | solid | bell | 0.30, 2.80 | 7.9 x 0.2 x 8.3 > 7.9 x 0.1 x 8.3 | #aaa295 | 0.00 |
| grit2 | grit2 | solid | bell | 0.30, 2.80 | 11.3 x 0.2 x 11.1 > 11.3 x 0.1 x 11.1 | #aaa295 | 0.00 |
| grit3 | grit3 | solid | bell | 0.30, 2.80 | 14.4 x 0.2 x 15.2 > 14.4 x 0.1 x 15.2 | #aaa295 | 0.00 |
| veil | veil | shell | veil | 1.10, 1.53 | 6.2 x 5.8 x 6.2 > 12.5 x 6.4 x 12.5 | #ffefce > #fbeed4 > #f7edda > #f4ecdf | 1.00 > 0.69 > 0.97 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| blow | flash 2x2 | 0.50, 1 | 0.2 to 0.2 | 0.0 to 0.0 | 1.225 > 2.625 > 2.917 | [0.0, 0.0, 0.0], 0 | #ffcb72 > #ffa235 > #da5d1d | spread 0, box [0.0, 0.0, 0.0], FacingCamera, RotSpeed [0, 0] |
| dust_1 | roll 4x4 | 1.10, 11 | 0.75 to 1.1 | 10.0 to 14.44 | 2.597 > 4.486 > 5.903 | [0.0, 0.28, 0.0], 5 | #f9e4c2 > #dfcbaf > #bfb1a0 | spread 30, box [0.0, 0.0, 0.0], FacingCamera, RotSpeed [-6, 6] |
| dust_2 | roll 4x4 | 1.44, 6 | 0.75 to 1.1 | 10.0 to 14.44 | 2.597 > 4.486 > 5.903 | [0.0, 0.28, 0.0], 5 | #f9e4c2 > #dfcbaf > #bfb1a0 | spread 30, box [0.0, 0.0, 0.0], FacingCamera, RotSpeed [-6, 6] |
| dust_3 | roll 4x4 | 2.26, 7 | 0.75 to 1.1 | 2.78 to 5.56 | 2.597 > 4.486 > 5.903 | [0.0, 0.28, 0.0], 5 | #f9e4c2 > #dfcbaf > #bfb1a0 | spread 30, box [0.0, 0.0, 0.0], FacingCamera, RotSpeed [-6, 6] |
| bits | flake 2x2 | 1.84, 12 | 0.45 to 0.75 | 1.39 to 5.0 | 0.417 > 0.333 > 0.042 | [0.0, -25.0, 0.0], 0.0 | #f9bb6c > #95693c | spread 80, box [4.17, 3.61, 4.17], FacingCamera, RotSpeed [-320, 320] |

| Sheet | Pixels |
|---|---|
| bell | 1024 |
| flake | 256 |
| flash | 512 |
| glow | 1024 |
| roll | 1024 |
| veil | 512 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| bell_front | 1 | 1280 | 5.89 x 6.33 x 2.94 |
| glow_front | 4 | 1280 | 5.89 x 6.33 x 2.94 |
| bell_back | 1 | 1280 | 5.89 x 6.33 x 2.94 |
| glow_back | 4 | 1280 | 5.89 x 6.33 x 2.94 |
| crown | 1 | 224 | 1.36 x 0.99 x 0.72 |
| shard1 | 1 | 192 | 2.47 x 3.04 x 3.06 |
| shard2 | 1 | 192 | 3.34 x 3.05 x 1.86 |
| shard3 | 1 | 192 | 1.31 x 2.91 x 3.60 |
| shard4 | 1 | 192 | 3.10 x 2.91 x 1.89 |
| shard5 | 1 | 192 | 2.50 x 3.04 x 3.00 |
| shard6 | 1 | 192 | 3.29 x 3.22 x 1.28 |
| shard7 | 1 | 192 | 1.62 x 3.56 x 3.23 |
| shard8 | 1 | 192 | 3.26 x 3.61 x 1.50 |
| shard9 | 1 | 192 | 1.50 x 3.61 x 3.51 |
| shard10 | 1 | 472 | 4.09 x 1.80 x 3.98 |
| grit1 | 1 | 540 | 7.86 x 0.19 x 8.27 |
| grit2 | 1 | 684 | 11.32 x 0.19 x 11.05 |
| grit3 | 1 | 792 | 14.39 x 0.17 x 15.15 |
| veil | 1 | 1152 | 6.11 x 5.83 x 6.11 |
