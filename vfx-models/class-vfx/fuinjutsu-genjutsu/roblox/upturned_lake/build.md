# Upturned Lake (Genjutsu)

Still water spreads above the enemy and the caster hangs in it upside down; the real one stands right under his reflection.

Length 3.0 s. **26 parts in total, at most 14 visible at once, 4 emitters (34 particles), 6 sheets, 5064 triangles in the file.** Debris after 3.2 s.

- **Import:** `upturned_lake.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.12 handsign, 0.34 to 0.56 sinks into the ground, 1.82 to 2.0 comes up under the reflection. Reflection: 0.66 to 0.86 grows out of the water, 1.36 lets the arms hang, 1.64 pulls back, 1.77 strikes. Target: looks left 0.80, right 1.16, up 1.56, 1.82 struck down.

**Mind:** The reflection is a clone of the caster turned half round (CFrame.Angles(math.pi,0,0)), all parts one violet (belt and wraps pale lilac), no mesh of its own. Client side for the target only, or for everybody. The space under the reflection is the real place of the caster.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| sink1 | ring | shell | ripple | 0.27, 0.93 | 1.1 x 0.1 x 1.1 > 5.7 x 0.1 x 5.7 | #ffffff > #c8adff > #aa88f4 > #8e61e7 | 0.00 > 0.50 > 0.95 |
| sink2 | ring | shell | ripple | 0.43, 1.00 | 0.6 x 0.1 x 0.6 > 3.3 x 0.1 x 3.3 | #ffffff > #cbb1ff > #ae8ef6 > #8e61e7 | 0.00 > 0.37 > 0.90 |
| lake | lake | shell | lake | 0.53, 2.27 | 1.0 x 0.1 x 1.0 > 9.0 x 0.1 x 9.0 > 6.3 x 0.1 x 6.3 | #ffffff > #dfc8ff > #fff9ff > #dfc8ff | 0.00 > 0.45 > 0.91 |
| rim | rim c0..c7 | shell | brush_fill | 0.57, 1.17 | 3.6 x 0.3 x 3.6 > 10.0 x 0.3 x 10.0 | #ffffff > #bda0fd > #7c54ca > #271a45 | 0.00 |
| rim_edge | rim c1..c7 | shell | brush_edge | 0.83, 1.17 | 10.0 x 0.3 x 10.0 | #ffffff > #fdf2ff > #ebdaff > #d6beff | 0.00 |
| still1 | ring | shell | ripple | 0.80, 1.43 | 0.6 x 0.1 x 0.6 > 4.4 x 0.1 x 4.4 | #ffffff > #c7adff > #b292f7 > #8e61e7 | 0.10 > 0.51 > 0.95 |
| still2 | ring | shell | ripple | 1.13, 1.77 | 0.7 x 0.1 x 0.7 > 4.4 x 0.1 x 4.4 | #ffffff > #c5a9ff > #ae8ef6 > #8e61e7 | 0.10 > 0.54 > 0.98 |
| still3 | ring | shell | ripple | 1.47, 2.07 | 0.9 x 0.1 x 0.9 > 4.4 x 0.1 x 4.4 | #ffffff > #c9aeff > #ab8af4 > #8e61e7 | 0.10 > 0.49 > 0.93 |
| blow | fall c0..c7 | shell | brush_fill | 1.73, 2.23 | 2.0 x 6.7 x 0.1 > 2.6 x 9.7 x 0.1 > 2.1 x 10.2 x 0.1 | #ffffff > #b292f7 > #7c55cc > #271a45 | 0.00 |
| blow_edge | fall c1..c7 | shell | brush_edge | 1.93, 2.23 | 2.5 x 9.9 x 0.1 > 2.1 x 10.2 x 0.1 | #ffffff > #fbefff > #f1e2ff > #dbc5ff | 0.00 |
| blow_thin | fall c0..c7 | shell | brush_fill | 1.77, 2.27 | 0.6 x 5.5 x 0.1 > 0.7 x 7.2 x 0.1 > 0.6 x 7.6 x 0.1 | #ffffff > #af8ff6 > #7a53c8 > #271a45 | 0.00 |
| blow_thin_edge | fall c1..c7 | shell | brush_edge | 1.97, 2.27 | 0.7 x 7.4 x 0.1 > 0.6 x 7.6 x 0.1 | #ffffff > #faeeff > #f0e1ff > #dac4ff | 0.00 |
| blow_far | fall c0..c7 | shell | brush_fill | 1.80, 2.30 | 0.4 x 4.8 x 0.1 > 0.4 x 5.3 x 0.1 > 0.3 x 5.5 x 0.1 | #ffffff > #bea2fe > #704cb8 > #271a45 | 0.00 |
| blow_far_edge | fall c1..c7 | shell | brush_edge | 2.00, 2.30 | 0.4 x 5.4 x 0.1 > 0.3 x 5.5 x 0.1 | #ffffff > #f6e9ff > #ecdcff > #d5bdff | 0.00 |
| hit1 | ring | shell | ripple | 1.80, 2.37 | 2.2 x 0.1 x 2.2 > 9.7 x 0.1 x 9.7 | #ffffff > #ccb1ff > #ab8af4 > #8e61e7 | 0.00 > 0.45 > 0.98 |
| hit2 | ring | shell | ripple | 1.87, 2.47 | 1.1 x 0.1 x 1.1 > 6.1 x 0.1 x 6.1 | #ffffff > #cbb0ff > #ad8df5 > #8e61e7 | 0.00 > 0.47 > 0.98 |
| hit_up | ring | shell | ripple | 1.73, 2.23 | 1.2 x 0.1 x 1.2 > 7.5 x 0.1 x 7.5 | #ffffff > #cbb1ff > #ae8ef6 > #8e61e7 | 0.00 > 0.44 > 0.93 |
| rise | ring | shell | ripple | 1.80, 2.47 | 0.6 x 0.1 x 0.6 > 4.4 x 0.1 x 4.4 | #ffffff > #c6abff > #b293f8 > #8e61e7 | 0.00 > 0.51 > 0.98 |
| curtain | curtain c0..c3 | shell | curtain | 1.93, 2.57 | 8.8 x 1.6 x 8.8 > 8.8 x 5.4 x 8.8 | #ffffff > #ae8ef6 > #7952c6 > #271a45 | 0.00 |
| curtain_in | curtain c0..c3 | shell | curtain | 2.00, 2.57 | 5.4 x 2.7 x 5.4 > 5.4 x 4.6 x 5.4 | #ffffff > #b090f6 > #744fbf > #271a45 | 0.00 |
| drip1 | ring | shell | ripple | 2.43, 2.87 | 0.3 x 0.1 x 0.3 > 1.7 x 0.1 x 1.7 | #ffffff > #c7acff > #b191f7 > #8e61e7 | 0.00 > 0.54 > 0.97 |
| drip2 | ring | shell | ripple | 2.50, 2.90 | 0.5 x 0.1 x 0.5 > 1.9 x 0.1 x 1.9 | #ffffff > #ccb1ff > #ab8af4 > #8e61e7 | 0.00 > 0.47 > 0.90 |
| drip3 | ring | shell | ripple | 2.53, 2.97 | 0.3 x 0.1 x 0.3 > 1.6 x 0.1 x 1.6 | #ffffff > #c7acff > #b191f7 > #8e61e7 | 0.00 > 0.54 > 0.97 |
| drip4 | ring | shell | ripple | 2.60, 3.00 | 0.5 x 0.1 x 0.5 > 2.0 x 0.1 x 2.0 | #ffffff > #ccb1ff > #ab8af4 > #8e61e7 | 0.00 > 0.47 > 0.90 |
| drip5 | ring | shell | ripple | 2.63, 3.07 | 0.3 x 0.1 x 0.3 > 1.8 x 0.1 x 1.8 | #ffffff > #c7acff > #b191f7 > #8e61e7 | 0.00 > 0.54 > 0.97 |
| drip6 | ring | shell | ripple | 2.70, 3.10 | 0.4 x 0.1 x 0.4 > 1.8 x 0.1 x 1.8 | #ffffff > #ccb1ff > #ab8af4 > #8e61e7 | 0.00 > 0.47 > 0.90 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| up1 | drop 1x1 | 0.86, 4 | 0.62 to 0.85 | 4.17 to 7.22 | 0.0 > 0.333 > 0.278 > 0.0 | [0.0, 8.89, 0.0], 0 | #d4bbff > #ffffff | spread 3, box [5.28, 0.28, 2.78], VelocityParallel, RotSpeed [0, 0] |
| up2 | drop 1x1 | 1.10, 4 | 0.62 to 0.85 | 4.17 to 7.22 | 0.0 > 0.333 > 0.278 > 0.0 | [0.0, 8.89, 0.0], 0 | #d4bbff > #ffffff | spread 3, box [5.28, 0.28, 2.78], VelocityParallel, RotSpeed [0, 0] |
| up3 | drop 1x1 | 1.34, 4 | 0.62 to 0.85 | 4.17 to 7.22 | 0.0 > 0.333 > 0.278 > 0.0 | [0.0, 8.89, 0.0], 0 | #d4bbff > #ffffff | spread 3, box [5.28, 0.28, 2.78], VelocityParallel, RotSpeed [0, 0] |
| rain | drop 1x1 | 2.02, 22 | 0.5 to 0.62 | 2.78 to 6.67 | 0.139 > 0.444 > 0.333 > 0.0 | [0.0, -27.22, 0.0], 0 | #ffffff > #d4bbff > #8e61e7 | spread 4, box [8.06, 1.67, 7.22], VelocityParallel, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| curtain | 1024 |
| drop | 128 |
| lake | 1024 |
| ripple | 512 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| lake | 1 | 4 | 5.56 x 0.00 x 5.56 |
| ring | 1 | 4 | 5.56 x 0.00 x 5.56 |
| rim | 8 | 384 | 6.02 x 0.28 x 5.98 |
| fall | 8 | 192 | 2.78 x 2.78 x 0.00 |
| curtain | 4 | 112 | 5.83 x 2.78 x 5.83 |
