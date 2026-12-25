# Paper Door (Fuinjutsu)

Ink runs over the street and two doors rise out of it; you step into one and out of the other, and shut it in the face of whoever follows.

Length 3.0 s. **26 parts in total, at most 21 visible at once, 4 emitters (35 particles), 9 sheets, 3808 triangles in the file.** Debris after 3.2 s.

- **Import:** `paper_door.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.17 slaps the ground, 0.52 runs, 0.87 gone behind door A, 0.97 steps out of door B, 1.24 closes the hand, 1.62 calm. Enemy: 0.30 to 1.17 runs, 1.33 hits the shut door, 1.47 reels, 1.85 sits on the ground.

**Mind:** Doors come up from under the ground: flat ground only, and the target place needs 9 x 3 studs free. Hide the caster from 0.87 to 0.97. `panelL` and `panelR` have 8 pictures (0 whole, 1 to 7 burning): `ApplyMesh` with another cell. `panel*_glow` and the others called `_glow` go in as EmissiveMask, `_normal` as NormalMap. `void` turns by changing cell 0 to 9, about 13 a second. The time between stepping out and shutting may be longer in the game: keep everything of 1.2 s standing. The smoke sheet is our own `rvfx/smoke_burst`, softer. Last number of every moment in `timeline.json` = EmissiveStrength; check in Studio that a script may change it, else keep the first value.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| run1 | trail c1..c3 | shell | ink | 0.20, 1.00 | 2.3 x 0.1 x 3.3 > 7.0 x 0.1 x 3.3 > 7.0 x 0.1 x 2.0 | #d4d3df | 0.00 > 0.43 > 0.91 |
| run2 | trail c1..c3 | shell | ink | 0.20, 1.00 | 2.3 x 0.1 x 3.3 > 8.5 x 0.1 x 3.3 > 8.5 x 0.1 x 2.0 | #d4d3df | 0.00 > 0.43 > 0.91 |
| splat | pool c0..c3 | shell | pool | 0.20, 0.90 | 2.9 x 0.1 x 2.9 > 4.0 x 0.1 x 4.0 | #d4d3df | 0.00 > 0.44 > 0.72 |
| poolA | pool c0..c3 | shell | pool | 0.30, 3.00 | 3.1 x 0.1 x 2.3 > 12.3 x 0.1 x 8.9 | #d4d3df | 0.00 > 0.44 > 0.72 |
| frameA | frame | solid | door | 0.33, 2.83 | 9.3 x 8.0 x 3.0 | #ffffff | 0.00 |
| panelAL | panelL c0..c7 | shell | panelL | 0.33, 2.60 | 2.3 x 5.4 x 0.1 | #e7e6e3 | 0.00 > 0.33 > 0.89 |
| panelAR | panelR c0..c7 | shell | panelR | 0.33, 2.60 | 2.3 x 5.4 x 0.1 | #e7e6e3 | 0.00 > 0.33 > 0.89 |
| voidA | void c0..c8 | solid | void | 0.67, 1.30 | 4.6 x 5.5 x 0.1 | #cbcace | 0.00 |
| farA | far | shell | far | 0.67, 1.30 | 1.9 x 2.5 x 0.1 > 1.8 x 2.5 x 0.1 | #faf1df | 0.93 > 0.17 > 0.94 |
| dripA1 | drip c0..c3 | shell | ink | 0.43, 0.97 | 1.3 x 2.2 x 0.1 > 1.3 x 4.6 x 0.1 | #d4d3df | 0.00 |
| dripA2 | drip c0..c3 | shell | ink | 0.47, 1.00 | 1.2 x 2.0 x 0.1 > 1.2 x 3.9 x 0.1 | #d4d3df | 0.00 |
| curlA1 | curl c0..c3 | shell | ink | 0.70, 1.13 | 1.4 x 2.1 x 1.3 > 2.6 x 3.9 x 2.3 | #d4d3df | 0.00 |
| curlA2 | curl c0..c3 | shell | ink | 0.77, 1.20 | 1.5 x 2.3 x 1.4 > 2.2 x 3.3 x 2.0 | #d4d3df | 0.00 |
| poolB | pool c0..c3 | shell | pool | 0.37, 3.00 | 1.8 x 0.1 x 1.3 > 12.3 x 0.1 x 8.9 | #d4d3df | 0.00 > 0.44 > 0.72 |
| frameB | frame | solid | door | 0.40, 2.83 | 9.3 x 8.0 x 3.0 | #ffffff | 0.00 |
| panelBL | panelL c0..c7 | shell | panelL | 0.40, 2.60 | 2.3 x 5.4 x 0.1 | #e7e6e3 | 0.00 > 0.33 > 0.89 |
| panelBR | panelR c0..c7 | shell | panelR | 0.40, 2.60 | 2.3 x 5.4 x 0.1 | #e7e6e3 | 0.00 > 0.33 > 0.89 |
| voidB | void c0..c8 | solid | void | 0.90, 1.53 | 4.6 x 5.5 x 0.1 | #cbcace | 0.00 |
| farB | far | shell | far | 0.90, 1.53 | 1.9 x 2.5 x 0.1 | #faf1df | 1.00 > 0.25 > 0.64 |
| dripB1 | drip c0..c3 | shell | ink | 0.50, 1.03 | 1.3 x 1.6 x 0.1 > 1.3 x 4.6 x 0.1 | #d4d3df | 0.00 |
| dripB2 | drip c0..c3 | shell | ink | 0.53, 1.07 | 1.2 x 1.5 x 0.1 > 1.2 x 3.9 x 0.1 | #d4d3df | 0.00 |
| curlB1 | curl c0..c3 | shell | ink | 0.93, 1.40 | 1.2 x 1.9 x 1.1 > 2.6 x 3.9 x 2.3 | #d4d3df | 0.00 |
| curlB2 | curl c0..c3 | shell | ink | 1.00, 1.43 | 1.4 x 2.1 x 1.3 > 2.2 x 3.3 x 2.0 | #d4d3df | 0.00 |
| squirt1 | jet c0..c3 | shell | ink | 1.27, 1.77 | 2.0 x 4.2 x 0.5 > 5.1 x 4.2 x 0.5 | #d4d3df | 0.00 |
| squirt2 | jet c0..c3 | shell | ink | 1.30, 1.80 | 2.9 x 4.2 x 0.5 > 4.8 x 4.2 x 0.5 | #d4d3df | 0.00 |
| squirt3 | jet c0..c3 | shell | ink | 1.30, 1.80 | 1.9 x 4.2 x 0.5 > 4.2 x 4.2 x 0.5 | #d4d3df | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| dustA | smoke 4x4 | 0.34, 5 | 0.55 to 0.85 | 1.0 to 2.6 | 3.0 > 5.6 > 6.8 | [0.0, 0.6, 0.0], 2.2 | #cec4b5 > #cec4b5 | spread 50, box [5.5, 0.2, 1.4], FacingCamera, RotSpeed [0, 0] |
| thud | smoke 4x4 | 1.31, 6 | 0.42 to 0.7 | 1.5 to 4.0 | 2.6 > 5.0 > 6.2 | [0.0, 0.5, 0.0], 3.0 | #f9efdd > #cec4b5 | spread 65, box [4.6, 3.6, 0.5], FacingCamera, RotSpeed [0, 0] |
| burntA | flake 2x2 | 1.98, 12 | 0.55 to 0.95 | 1.0 to 3.2 | 0.16 > 0.34 > 0.2 > 0.0 | [0.6, 1.6, 0.0], 1.0 | #ffffb3 > #ffe759 > #ff7638 > #695550 > #4b484b | spread 35, box [4.4, 3.2, 0.2], FacingCamera, RotSpeed [-260, 260] |
| burntB | flake 2x2 | 1.98, 12 | 0.55 to 0.95 | 1.0 to 3.2 | 0.16 > 0.34 > 0.2 > 0.0 | [0.6, 1.6, 0.0], 1.0 | #ffffb3 > #ffe759 > #ff7638 > #695550 > #4b484b | spread 35, box [4.4, 3.2, 0.2], FacingCamera, RotSpeed [-260, 260] |

| Sheet | Pixels |
|---|---|
| door_color | 1024 |
| door_normal | 1024 |
| far | 256 |
| flake | 256 |
| ink | 1024 |
| ink_normal | 1024 |
| panelL | 1024 |
| panelL_glow | 1024 |
| panelR | 1024 |
| panelR_glow | 1024 |
| pool | 1024 |
| pool_normal | 1024 |
| smoke | 1024 |
| void | 1024 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| frame | 1 | 1532 | 10.94 x 9.44 x 3.50 |
| panelL | 8 | 24 | 2.70 x 6.30 x 0.00 |
| panelR | 8 | 24 | 2.70 x 6.30 x 0.00 |
| void | 10 | 8 | 5.40 x 6.50 x 0.00 |
| far | 1 | 4 | 1.00 x 1.00 x 0.00 |
| trail | 4 | 112 | 1.00 x 0.00 x 1.09 |
| pool | 4 | 4 | 2.00 x 0.00 x 2.00 |
| drip | 4 | 80 | 1.16 x 1.00 x 0.06 |
| curl | 4 | 144 | 1.32 x 1.97 x 1.20 |
| jet | 4 | 112 | 1.00 x 1.28 x 0.51 |
