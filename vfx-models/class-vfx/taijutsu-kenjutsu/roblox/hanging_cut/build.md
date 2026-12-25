# Hanging Cut (Kenjutsu)

Three cuts stay in the air as hair-thin lines; sheathing the sword closes them all.

Length 2.9 s. **30 parts in total, at most 15 visible at once, 1 emitters (7 particles), 4 sheets, 3464 triangles in the file.** Debris after 3.1 s.

- **Import:** `hanging_cut.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.24 hand on the sword, 0.33 / 0.51 / 0.68 the three cuts, 1.24 turned away and calm, 1.22 to 1.80 slides the sword in, 1.80 click. Target: 1.34 stops at the lines, 1.92 jolts, 2.4 on his knees.

**Mind:** The time between the last cut and the click is free (the player decides): keep `line1..3` standing and start everything from 1.80 on at the click. `cut*`, `line*`, `slash*` share one place and angle per number.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| cut1 | cut c0..c7 | shell | brush_fill | 0.30, 0.67 | 3.3 x 0.8 x 0.1 > 9.5 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #a1d0ff > #527dbd > #1d2945 | 0.00 |
| cut1_edge | cut c1..c7 | shell | brush_edge | 0.43, 0.67 | 9.6 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #f4ffff > #cbedff > #b3dfff | 0.00 |
| line1 | hair | neon | - | 0.37, 1.97 | 9.1 x 0.1 x 0.1 > 13.3 x 0.6 x 0.6 > 13.3 x 0.3 x 0.3 | #f9fcff > #ecf7ff > #e2f3ff > #ffffff | 0.00 |
| shine1a | hair | neon | - | 0.93, 1.20 | 0.2 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.2 x 0.1 x 0.1 | #ffffff | 0.00 |
| shine1b | hair | neon | - | 1.40, 1.67 | 0.4 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.1 x 0.1 x 0.1 | #ffffff | 0.00 |
| slash1 | slash c0..c7 | shell | brush_fill | 1.80, 2.33 | 10.2 x 0.6 x 0.1 > 13.7 x 1.9 x 0.1 > 14.9 x 1.4 x 0.1 | #ffffff > #9ac8ff > #5e8acf > #1d2945 | 0.00 |
| slash1_edge | slash c1..c7 | shell | brush_edge | 2.03, 2.33 | 14.1 x 1.7 x 0.1 > 14.9 x 1.4 x 0.1 | #ffffff > #f3ffff > #d8f5ff > #b8e2ff | 0.00 |
| cut2 | cut c0..c7 | shell | brush_fill | 0.50, 0.83 | 8.7 x 0.9 x 0.1 > 9.5 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #a5d3ff > #5580c2 > #1d2945 | 0.00 |
| cut2_edge | cut c0..c7 | shell | brush_edge | 0.60, 0.83 | 9.6 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #f5ffff > #ceefff > #b6e1ff | 0.00 |
| line2 | hair | neon | - | 0.53, 1.97 | 9.6 x 0.1 x 0.1 > 14.1 x 0.6 x 0.6 > 14.1 x 0.3 x 0.3 | #f9fcff > #ecf7ff > #e2f3ff > #ffffff | 0.00 |
| shine2a | hair | neon | - | 1.03, 1.30 | 0.1 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.4 x 0.1 x 0.1 | #ffffff | 0.00 |
| shine2b | hair | neon | - | 1.47, 1.73 | 0.3 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.2 x 0.1 x 0.1 | #ffffff | 0.00 |
| slash2 | slash c0..c7 | shell | brush_fill | 1.83, 2.37 | 12.3 x 1.4 x 0.1 > 13.6 x 1.9 x 0.1 > 15.0 x 1.3 x 0.1 | #ffffff > #91bdfb > #547fc1 > #1d2945 | 0.00 |
| slash2_edge | slash c1..c7 | shell | brush_edge | 2.07, 2.37 | 14.2 x 1.7 x 0.1 > 15.0 x 1.3 x 0.1 | #ffffff > #eeffff > #d2f1ff > #b1dfff | 0.00 |
| cut3 | cut c0..c7 | shell | brush_fill | 0.67, 1.00 | 8.4 x 0.9 x 0.1 > 9.4 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #a8d6ff > #5783c7 > #1d2945 | 0.00 |
| cut3_edge | cut c1..c7 | shell | brush_edge | 0.80, 1.00 | 9.7 x 0.9 x 0.1 > 10.2 x 0.8 x 0.1 | #ffffff > #f7ffff > #d0f0ff > #b8e2ff | 0.00 |
| line3 | hair | neon | - | 0.70, 1.97 | 9.0 x 0.2 x 0.2 > 13.3 x 0.6 x 0.6 > 13.3 x 0.3 x 0.3 | #fafdff > #edf7ff > #e3f3ff > #ffffff | 0.00 |
| shine3a | hair | neon | - | 1.17, 1.40 | 0.5 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.6 x 0.1 x 0.1 | #ffffff | 0.00 |
| shine3b | hair | neon | - | 1.53, 1.80 | 0.2 x 0.1 x 0.1 > 1.5 x 0.1 x 0.1 > 0.2 x 0.1 x 0.1 | #ffffff | 0.00 |
| slash3 | slash c0..c7 | shell | brush_fill | 1.87, 2.37 | 13.3 x 1.8 x 0.1 > 13.6 x 1.9 x 0.1 > 14.9 x 1.4 x 0.1 | #ffffff > #9fcdff > #4d75b1 > #1d2945 | 0.00 |
| slash3_edge | slash c1..c7 | shell | brush_edge | 2.07, 2.37 | 14.1 x 1.7 x 0.1 > 14.9 x 1.4 x 0.1 | #ffffff > #e9ffff > #dbf7ff > #bce4ff | 0.00 |
| pane1 | pane1 | shell | glass | 1.87, 2.50 | 4.1 x 2.5 x 0.1 > 2.5 x 1.6 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.95 |
| pane2 | pane2 | shell | glass | 1.87, 2.50 | 3.7 x 3.5 x 0.1 > 2.2 x 2.1 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.96 |
| pane3 | pane3 | shell | glass | 1.87, 2.57 | 1.7 x 1.3 x 0.1 > 1.1 x 0.9 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.89 |
| pane4 | pane4 | shell | glass | 1.87, 2.57 | 3.5 x 3.4 x 0.1 > 1.9 x 1.9 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 1.00 |
| pane5 | pane5 | shell | glass | 1.87, 2.50 | 1.2 x 0.7 x 0.1 > 0.7 x 0.4 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.95 |
| pane6 | pane6 | shell | glass | 1.87, 2.60 | 3.1 x 1.7 x 0.1 > 1.7 x 0.9 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.99 |
| pane7 | pane7 | shell | glass | 1.87, 2.50 | 4.8 x 2.0 x 0.1 > 3.1 x 1.3 x 0.1 | #ffffff > #d3e8ff > #bddaff > #9ec8ff | 0.15 > 0.45 > 0.91 |
| click | prick | neon | - | 1.80, 1.93 | 0.9 x 0.9 x 0.1 > 2.7 x 2.9 x 0.1 > 3.3 x 1.6 x 0.1 | #ffffff > #f2f9ff > #e4f2ff > #d5ebff | 0.00 |
| hit | prick | neon | - | 1.83, 1.97 | 2.5 x 2.6 x 0.1 > 5.4 x 5.8 x 0.1 > 6.2 x 3.6 x 0.1 | #fdfeff > #edf5ff > #daecff > #c6e2ff | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| glints | glint 1x1 | 1.85, 7 | 0.16 to 0.42 | 0.56 to 2.5 | 0.222 > 1.167 > 0.0 | [0.0, -2.78, 0.0], 0 | #ffffff > #ffffff | spread 180, box [4.44, 3.89, 2.22], FacingCamera, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| glass | 512 |
| glint | 128 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| hair | 1 | 16 | 2.78 x 0.04 x 0.04 |
| cut | 8 | 192 | 9.44 x 0.94 x 0.00 |
| slash | 8 | 224 | 13.61 x 1.67 x 0.00 |
| pane1 | 1 | 8 | 4.12 x 2.55 x 0.00 |
| pane2 | 1 | 10 | 3.66 x 3.51 x 0.00 |
| pane3 | 1 | 4 | 1.71 x 1.34 x 0.00 |
| pane4 | 1 | 10 | 3.46 x 3.41 x 0.00 |
| pane5 | 1 | 2 | 1.22 x 0.70 x 0.00 |
| pane6 | 1 | 2 | 3.08 x 1.66 x 0.00 |
| pane7 | 1 | 12 | 4.83 x 2.03 x 0.00 |
| prick | 1 | 72 | 4.40 x 4.74 x 0.09 |
