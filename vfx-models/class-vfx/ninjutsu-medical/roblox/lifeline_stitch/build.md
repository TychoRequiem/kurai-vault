# Lifeline Stitch (Medical)

A needle sews through the air to a wounded friend, closes the wound, and one tug pulls the friend out of danger.

Length 2.8 s. **35 parts in total, at most 16 visible at once, 2 emitters (20 particles), 6 sheets, 3720 triangles in the file.** Debris after 3.0 s.

- **Import:** `lifeline_stitch.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.16 winds up, 0.33 throws, 1.42 pulls with the whole body, 1.72 receives. Friend: kneels, 1.44 yanked, 1.78 lands beside you, 2.35 stands. Enemy: 1.54 hits the empty spot.

**Mind:** Seven `stitch*` between caster and friend: spread them over the real distance (length = distance / 7). `cord` is one part between hand and chest, set its length every frame. `wound` and `sew*` stay on the friend's chest.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| stitch1 | stitch | solid | thread | 0.30, 1.37 | 0.1 x 0.1 x 0.3 > 1.5 x 1.6 x 0.3 > 1.5 x 0.3 x 0.3 | #ffffff > #a2f8d2 > #74e8b9 > #f6fcf9 | 0.00 |
| swish1 | swish c0..c7 | shell | brush_fill | 0.30, 0.60 | 1.7 x 0.6 x 0.1 > 1.7 x 0.3 x 0.1 | #ffffff > #95f3ca > #31b98c > #219572 | 0.00 |
| stitch2 | stitch | solid | thread | 0.40, 1.37 | 1.0 x 0.9 x 0.3 > 1.5 x 1.4 x 0.3 > 1.5 x 0.2 x 0.3 | #ffffff > #3acf9c > #2eb388 > #f6f8f7 | 0.00 |
| swish2 | swish c0..c7 | shell | brush_fill | 0.40, 0.67 | 1.7 x 0.6 x 0.1 > 1.7 x 0.4 x 0.1 | #ffffff > #a3f8d3 > #35c494 > #219572 | 0.00 |
| stitch3 | stitch | solid | thread | 0.47, 1.37 | 0.4 x 0.4 x 0.3 > 1.5 x 1.5 x 0.3 > 1.5 x 0.3 x 0.3 | #ffffff > #a5f9d4 > #78e9bb > #f6fcf9 | 0.00 |
| swish3 | swish c0..c6 | shell | brush_fill | 0.47, 0.73 | 1.7 x 0.6 x 0.1 > 1.7 x 0.4 x 0.1 | #ffffff > #b0fedb > #39cd9b > #219572 | 0.00 |
| stitch4 | stitch | solid | thread | 0.57, 1.37 | 1.2 x 1.1 x 0.3 > 1.5 x 1.4 x 0.3 > 1.5 x 0.2 x 0.3 | #ffffff > #3bd29e > #2db186 > #f6f8f7 | 0.00 |
| swish4 | swish c0..c7 | shell | brush_fill | 0.57, 0.83 | 1.7 x 0.6 x 0.1 > 1.7 x 0.3 x 0.1 | #ffffff > #9cf6cf > #33be90 > #219572 | 0.00 |
| stitch5 | stitch | solid | thread | 0.63, 1.37 | 0.7 x 0.7 x 0.3 > 1.5 x 1.5 x 0.3 > 1.5 x 0.3 x 0.3 | #ffffff > #acfcd8 > #75e8b9 > #f6fcf9 | 0.00 |
| swish5 | swish c0..c7 | shell | brush_fill | 0.63, 0.90 | 1.7 x 0.6 x 0.1 > 1.7 x 0.4 x 0.1 | #ffffff > #aafbd7 > #37c897 > #219572 | 0.00 |
| stitch6 | stitch | solid | thread | 0.70, 1.37 | 0.1 x 0.1 x 0.3 > 1.5 x 1.4 x 0.3 > 1.5 x 0.2 x 0.3 | #ffffff > #3dd8a2 > #2cae84 > #f6f8f7 | 0.00 |
| swish6 | swish c0..c7 | shell | brush_fill | 0.70, 1.00 | 1.7 x 0.6 x 0.1 > 1.7 x 0.3 x 0.1 | #ffffff > #95f3ca > #31b98c > #219572 | 0.00 |
| stitch7 | stitch | solid | thread | 0.80, 1.37 | 1.0 x 1.0 x 0.3 > 1.5 x 1.6 x 0.3 > 1.5 x 0.3 x 0.3 | #ffffff > #affdda > #7debbd > #f6fcf9 | 0.00 |
| swish7 | swish c0..c7 | shell | brush_fill | 0.80, 1.07 | 1.7 x 0.6 x 0.1 > 1.7 x 0.4 x 0.1 | #ffffff > #a3f8d3 > #35c494 > #219572 | 0.00 |
| needle | needle | neon | - | 0.30, 1.27 | 1.9 x 0.2 x 0.1 > 2.5 x 0.2 x 0.1 > 0.7 x 0.1 x 0.1 | #ffffff > #f8fffc > #f1fff9 > #eafff6 | 0.00 |
| wound | wound c0..c0 | shell | brush_fill | 0.00, 1.40 | 1.0 x 0.4 x 0.1 > 0.8 x 0.1 x 0.1 | #ce2727 > #c9493b > #7cc191 > #3fdda6 | 0.00 > 0.43 > 0.91 |
| sew1 | stitch | solid | thread | 0.93, 2.47 | 0.3 x 0.1 x 0.1 > 0.4 x 0.1 x 0.1 | #f5fffa > #e0fff0 > #68e5b4 > #219572 | 0.00 > 0.53 > 0.93 |
| sew2 | stitch | solid | thread | 1.00, 2.47 | 0.3 x 0.1 x 0.1 > 0.4 x 0.1 x 0.1 | #f7fffb > #d3ffea > #5ce2af > #219572 | 0.00 > 0.53 > 0.93 |
| sew3 | stitch | solid | thread | 1.07, 2.47 | 0.3 x 0.1 x 0.1 > 0.4 x 0.1 x 0.1 | #f8fffb > #c5ffe4 > #4fdfab > #219572 | 0.00 > 0.53 > 0.93 |
| sew4 | stitch | solid | thread | 1.13, 2.47 | 0.2 x 0.1 x 0.1 > 0.4 x 0.1 x 0.1 | #f9fffc > #affdda > #4fdfab > #219572 | 0.00 > 0.53 > 0.93 |
| sewn | prick | neon | - | 1.17, 1.30 | 2.3 x 1.6 x 0.5 > 4.1 x 2.9 x 1.0 > 4.6 x 1.7 x 1.0 | #fbfffd > #e3fff1 > #c8ffe5 > #a7ffd8 | 0.00 |
| cord | cord | solid | thread | 1.33, 1.70 | 10.2 x 0.1 x 0.1 > 10.6 x 0.2 x 0.2 > 4.4 x 0.1 x 0.1 | #ffffff > #e9fff4 > #d3ffea > #b3ffdd | 0.00 |
| twang | pull c0..c0 | shell | brush_fill | 1.37, 1.50 | 12.0 x 1.0 x 0.1 > 12.5 x 1.1 x 0.1 > 13.0 x 0.6 x 0.1 | #ffffff > #f2ffff | 0.00 |
| pull1 | pull c0..c7 | shell | brush_fill | 1.40, 1.87 | 2.6 x 0.6 x 0.1 > 7.5 x 0.9 x 0.1 > 7.8 x 0.6 x 0.1 | #ffffff > #8df0c6 > #38c594 > #12352b | 0.00 |
| pull1_edge | pull c1..c7 | shell | brush_edge | 1.60, 1.87 | 7.6 x 0.8 x 0.1 > 7.8 x 0.6 x 0.1 | #ffffff > #f1ffff > #e3fffa > #c2ffe6 | 0.00 |
| pull2 | pull c0..c7 | shell | brush_fill | 1.43, 1.90 | 2.2 x 0.4 x 0.1 > 5.5 x 0.6 x 0.1 > 5.8 x 0.3 x 0.1 | #ffffff > #89efc4 > #37c291 > #12352b | 0.00 |
| pull2_edge | pull c1..c7 | shell | brush_edge | 1.63, 1.90 | 5.6 x 0.5 x 0.1 > 5.8 x 0.3 x 0.1 | #ffffff > #efffff > #e1fff9 > #c0ffe4 | 0.00 |
| pull3 | pull c0..c7 | shell | brush_fill | 1.47, 1.93 | 2.4 x 0.3 x 0.1 > 4.2 x 0.4 x 0.1 > 4.4 x 0.3 x 0.1 | #ffffff > #a0f7d1 > #32b286 > #12352b | 0.00 |
| pull3_edge | pull c1..c7 | shell | brush_edge | 1.67, 1.93 | 4.2 x 0.4 x 0.1 > 4.4 x 0.3 x 0.1 | #ffffff > #eaffff > #dbfff5 > #b9ffe0 | 0.00 |
| petal1 | petal | shell | petal | 1.70, 2.43 | 0.4 x 0.1 x 0.1 > 2.2 x 0.2 x 0.7 > 1.6 x 0.1 x 0.2 | #ffffff > #3edba4 > #33be90 > #219572 | 0.00 |
| petal2 | petal | shell | petal | 1.73, 2.43 | 1.2 x 0.1 x 0.4 > 2.2 x 0.2 x 0.7 > 1.7 x 0.2 x 0.3 | #ffffff > #3fdca5 > #34c091 > #229774 | 0.00 |
| petal3 | petal | shell | petal | 1.73, 2.47 | 0.8 x 0.1 x 0.3 > 2.2 x 0.2 x 0.7 > 1.6 x 0.1 x 0.2 | #ffffff > #49dea9 > #32bd8f > #219572 | 0.00 |
| petal4 | petal | shell | petal | 1.77, 2.47 | 1.4 x 0.2 x 0.5 > 2.2 x 0.2 x 0.7 > 1.7 x 0.1 x 0.2 | #ffffff > #3edba4 > #33bf90 > #219573 | 0.00 |
| petal5 | petal | shell | petal | 1.77, 2.50 | 1.1 x 0.1 x 0.4 > 2.2 x 0.2 x 0.7 > 1.5 x 0.1 x 0.1 | #ffffff > #3fdca5 > #32bc8e > #219572 | 0.00 |
| petal6 | petal | shell | petal | 1.77, 2.50 | 0.7 x 0.1 x 0.2 > 2.2 x 0.2 x 0.7 > 1.6 x 0.1 x 0.2 | #ffffff > #4ddfaa > #32bd8f > #219572 | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| dashes | dash 2x2 | 1.50, 16 | 0.6 to 1.05 | 0.83 to 3.06 | 0.139 > 0.667 > 0.556 > 0.0 | [0.0, -4.17, 0.0], 1.5 | #ffffff > #b3ffdd > #3fdda6 > #219572 | spread 70, box [8.89, 0.83, 0.56], FacingCamera, RotSpeed [-200, 200] |
| glints | glint 1x1 | 1.16, 4 | 0.18 to 0.36 | 0.28 to 1.67 | 0.139 > 0.889 > 0.0 | [0.0, 1.11, 0.0], 0 | #ffffff > #ffffff | spread 180, box [1.67, 1.39, 0.28], FacingCamera, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| dash | 256 |
| glint | 128 |
| petal | 256 |
| thread | 256 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| stitch | 1 | 168 | 2.92 x 2.91 x 0.27 |
| cord | 1 | 96 | 2.78 x 0.11 x 0.12 |
| needle | 1 | 40 | 2.21 x 0.18 x 0.10 |
| swish | 8 | 128 | 2.78 x 2.78 x 0.00 |
| pull | 8 | 192 | 2.78 x 2.78 x 0.00 |
| wound | 8 | 96 | 2.78 x 0.72 x 0.00 |
| prick | 1 | 80 | 4.37 x 3.11 x 1.01 |
| petal | 1 | 8 | 2.78 x 0.31 x 0.89 |
