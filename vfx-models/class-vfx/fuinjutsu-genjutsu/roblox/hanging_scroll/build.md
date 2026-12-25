# Hanging Scroll (Fuinjutsu)

A tall scroll drops behind the enemy and he is drawn into it as an ink painting; tearing the paper frees him.

Length 3.0 s. **25 parts in total, at most 12 visible at once, 2 emitters (21 particles), 7 sheets, 4568 triangles in the file.** Debris after 3.2 s.

- **Import:** `hanging_scroll.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.14 handsign, 0.42 pulls down, 0.90 claps, 1.18 stamps. Target: 0.76 dragged backwards off his feet, 0.81 to 0.90 pure ink and gone, 2.14 stumbles out, 2.44 on one knee.

**Mind:** From 0.90 to 1.92 the target is invisible and held; the hold may last longer, keep swapping painting cell 1 and 2 (0.1 s on 2, about 0.25 s apart). 0.81 to 0.90 and 1.92 to 2.06: all limbs of the target plain black. Tear = start of 1.92.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| sky | flick c0..c7 | shell | brush_fill | 0.30, 0.87 | 1.4 x 1.2 x 0.1 > 7.0 x 1.8 x 0.1 > 7.6 x 1.5 x 0.1 | #ffffff > #ffa18d > #8f311d > #1a161a | 0.00 |
| sky_edge | flick c1..c7 | shell | brush_edge | 0.57, 0.87 | 7.2 x 1.7 x 0.1 > 7.6 x 1.5 x 0.1 | #ffffff > #fff0ea > #ffb2a2 > #ff6f40 | 0.00 |
| roller_top | roller | solid | - | 0.40, 2.67 | 3.7 x 0.3 x 0.3 > 5.0 x 0.3 x 0.3 > 0.6 x 0.3 x 0.3 | #7c3c30 | 0.00 |
| paper | paper | shell | paper | 0.40, 1.93 | 4.5 x 0.1 x 0.2 > 4.5 x 8.2 x 0.2 > 4.5 x 8.0 x 0.2 | #ffffff > #f8ebd2 > #e7d4af | 0.00 |
| roller_foot | roller | solid | - | 0.40, 2.67 | 4.7 x 0.3 x 0.3 > 0.6 x 0.3 x 0.3 | #7c3c30 | 0.00 |
| swirl1 | swirl c0..c7 | shell | brush_fill | 0.67, 1.07 | 6.3 x 6.0 x 0.4 > 5.2 x 4.9 x 0.4 | #ffffff > #ff9881 > #e54e21 > #1a161a | 0.00 |
| swirl1_edge | swirl c2..c7 | shell | brush_edge | 0.90, 1.07 | 4.3 x 4.1 x 0.3 > 5.2 x 4.9 x 0.4 | #ffffff > #fff6f0 > #ffbcae > #ff947b | 0.00 |
| swirl2 | swirl c0..c7 | shell | brush_fill | 0.70, 1.13 | 5.2 x 5.0 x 0.4 > 4.3 x 4.1 x 0.3 | #ffffff > #ffe3db > #a93a1e > #1a161a | 0.00 |
| swirl2_edge | swirl c1..c7 | shell | brush_edge | 0.93, 1.13 | 3.8 x 3.6 x 0.3 > 4.3 x 4.1 x 0.3 | #ffffff > #ffe9e2 > #ffcdc1 > #ff7953 | 0.00 |
| painting | painting c0..c2 | shell | painting | 0.90, 1.93 | 3.2 x 6.3 x 0.1 > 4.0 x 7.6 x 0.1 > 3.6 x 6.9 x 0.1 | #f85423 > #71281b > #1a161a | 0.00 |
| stamp | stamp | shell | stamp | 1.10, 1.93 | 2.9 x 2.9 x 0.1 > 1.2 x 1.2 x 0.1 | #ffffff > #ff6427 > #ff4c21 > #e7351d | 0.00 |
| thud | star | neon | - | 1.17, 1.27 | 2.3 x 2.2 x 0.4 > 2.8 x 2.7 x 0.3 | #ffedec > #ffc4bd > #ff8977 | 0.00 |
| foot1 | flick c0..c7 | shell | brush_fill | 0.60, 1.00 | 3.1 x 1.2 x 0.1 > 4.1 x 1.4 x 0.1 > 4.4 x 0.9 x 0.1 | #ffffff > #ffd5cb > #a93a1e > #1a161a | 0.00 |
| foot1_edge | flick c1..c7 | shell | brush_edge | 0.77, 1.00 | 4.2 x 1.2 x 0.1 > 4.4 x 0.9 x 0.1 | #ffffff > #ffdbd2 > #ffc2b4 > #ff7b56 | 0.00 |
| foot2 | flick c0..c7 | shell | brush_fill | 0.60, 1.00 | 2.4 x 1.1 x 0.1 > 4.7 x 1.4 x 0.1 > 4.9 x 0.9 x 0.1 | #ffffff > #fff3ec > #d04720 > #1a161a | 0.00 |
| foot2_edge | flick c1..c7 | shell | brush_edge | 0.77, 1.00 | 4.8 x 1.2 x 0.1 > 4.9 x 0.9 x 0.1 | #ffffff > #ffe1d9 > #ffc9be > #ff896b | 0.00 |
| rip | star | neon | - | 1.93, 2.07 | 3.1 x 6.6 x 0.7 > 4.2 x 8.9 x 0.8 > 3.0 x 9.7 x 0.8 | #ffffff > #ffeeec > #ffa393 | 0.00 |
| halfL | halfL | shell | paper | 1.93, 2.97 | 2.5 x 8.0 x 0.2 > 0.8 x 3.6 x 0.2 | #ffffff > #d6c3a0 > #bda889 > #957c61 | 0.00 > 0.39 > 0.94 |
| halfR | halfR | shell | paper | 1.93, 2.97 | 2.6 x 8.0 x 0.2 > 0.8 x 3.6 x 0.2 | #ffffff > #d6c3a0 > #bda889 > #957c61 | 0.00 > 0.39 > 0.94 |
| rush1 | flick c0..c7 | shell | brush_fill | 1.93, 2.37 | 3.6 x 1.4 x 0.1 > 5.3 x 1.8 x 0.1 > 5.8 x 1.3 x 0.1 | #ffffff > #ffe9e2 > #d64920 > #1a161a | 0.00 |
| rush1_edge | flick c1..c7 | shell | brush_edge | 2.13, 2.37 | 5.5 x 1.6 x 0.1 > 5.8 x 1.3 x 0.1 | #ffffff > #ffe1d8 > #ffc9be > #ff8b70 | 0.00 |
| rush2 | flick c0..c7 | shell | brush_fill | 1.97, 2.40 | 3.1 x 1.7 x 0.1 > 3.5 x 1.8 x 0.1 > 3.8 x 1.2 x 0.1 | #ffffff > #ffa997 > #97341d > #1a161a | 0.00 |
| rush2_edge | flick c1..c7 | shell | brush_edge | 2.13, 2.40 | 3.6 x 1.6 x 0.1 > 3.8 x 1.2 x 0.1 | #ffffff > #ffeae3 > #ffbbad > #ff7348 | 0.00 |
| rush3 | flick c0..c7 | shell | brush_fill | 1.97, 2.40 | 2.4 x 1.5 x 0.1 > 3.3 x 1.8 x 0.1 > 3.6 x 1.3 x 0.1 | #ffffff > #ffdfd7 > #cc4520 > #1a161a | 0.00 |
| rush3_edge | flick c1..c7 | shell | brush_edge | 2.17, 2.40 | 3.5 x 1.6 x 0.1 > 3.6 x 1.3 x 0.1 | #ffffff > #ffded6 > #ffc7bb > #ff876a | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| scraps | scraps 2x2 | 1.92, 18 | 0.6 to 1.05 | 3.33 to 10.0 | 0.194 > 0.556 > 0.472 > 0.0 | [0.0, -8.89, 0.0], 2.0 | #ffffff > #e7d4af > #e7d4af | spread 65, box [1.11, 5.56, 0.28], FacingCamera, RotSpeed [-300, 300] |
| ink_in | glint 1x1 | 0.90, 3 | 0.12 to 0.25 | 0.28 to 1.11 | 0.139 > 1.111 > 0.0 | [0.0, 0.0, 0.0], 0 | #ffffff > #ffffff | spread 180, box [1.94, 2.78, 0.28], FacingCamera, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| glint | 128 |
| painting | 1024 |
| paper | 1024 |
| scraps | 256 |
| stamp | 256 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| paper | 1 | 288 | 4.50 x 2.78 x 0.22 |
| halfL | 1 | 256 | 2.49 x 2.78 x 0.22 |
| halfR | 1 | 256 | 2.56 x 2.78 x 0.22 |
| roller | 1 | 140 | 4.68 x 0.33 x 0.34 |
| painting | 4 | 16 | 3.56 x 6.86 x 0.00 |
| stamp | 1 | 4 | 2.78 x 2.78 x 0.00 |
| swirl | 8 | 240 | 4.41 x 4.19 x 0.31 |
| flick | 8 | 192 | 2.78 x 1.22 x 0.00 |
| star | 1 | 104 | 5.29 x 5.08 x 0.84 |
