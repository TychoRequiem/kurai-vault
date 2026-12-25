# Folded Return (Ninjutsu)

A sheet of chakra folds itself round an enemy jutsu, becomes a swallow and flies back.

Length 2.75 s. **24 parts in total, at most 13 visible at once, 2 emitters (20 particles), 4 sheets, 2946 triangles in the file.** Debris after 3.0 s.

- **Import:** `folded_return.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.42 open palm, 0.85 pushed back, 1.12 handsign, 1.35 sends it off. Target: 0.24 throws, 1.80 blown back, 2.18 lands.

**Mind:** `panel` is one triangle used eight times; the four `corner*` turn on the sides of the inner square. `body`, `ember`, `trail_c`, `bolt*` take the colour of the caught element (here fire). The swallow follows the target: use the timeline for shape and wings, own code for the flight. The enemy fireball in the film is not part of it.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| inner1 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| corner1 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| inner2 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| corner2 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #5e9eef > #5e9eef > #ffffff | 0.04 |
| inner3 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| corner3 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| inner4 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #65aaff > #a4baf3 > #ffffff | 0.04 |
| corner4 | panel | shell | panel | 0.37, 1.30 | 2.2 x 0.1 x 2.2 > 1.3 x 0.1 x 1.3 | #ffffff > #5e9eef > #5e9eef > #ffffff | 0.04 |
| ember | ember | neon | - | 0.80, 1.30 | 1.7 x 1.2 x 1.7 > 2.1 x 1.5 x 2.1 > 1.0 x 0.5 x 1.0 | #ffe8bb > #ffd59b > #ffbf6f > #ffad38 | 0.00 |
| catch | star | neon | - | 0.80, 0.93 | 4.3 x 3.8 x 1.2 > 5.9 x 5.2 x 0.9 | #ffffff > #e1edff > #b1d4ff | 0.00 |
| hatch | star | neon | - | 1.23, 1.37 | 1.7 x 1.5 x 0.5 > 4.5 x 3.6 x 1.1 > 4.7 x 2.8 x 0.8 | #ffffff > #ffddb8 | 0.00 |
| body | body | shell | panel | 1.27, 1.77 | 2.4 x 0.3 x 0.7 > 5.4 x 0.7 x 1.6 | #ffffff > #ffffe7 > #ffd680 > #ffcb59 | 0.00 |
| wingL | wingL | shell | panel | 1.27, 1.77 | 1.0 x 0.1 x 1.7 > 2.2 x 0.3 x 4.0 | #ffffff > #e9f9ff > #87baff > #65aaff | 0.00 |
| wingR | wingR | shell | panel | 1.27, 1.77 | 1.0 x 0.1 x 1.7 > 2.2 x 0.3 x 4.0 | #ffffff > #e9f9ff > #87baff > #65aaff | 0.00 |
| trail_l | tail c0..c0 | shell | brush_fill | 1.33, 1.73 | 2.1 x 0.7 x 0.1 > 7.7 x 0.7 x 0.1 | #ffffff > #a2d6ff > #85c0ff > #65aaff | 0.00 |
| trail_r | tail c0..c0 | shell | brush_fill | 1.33, 1.73 | 2.1 x 0.7 x 0.1 > 7.7 x 0.7 x 0.1 | #ffffff > #a2d6ff > #85c0ff > #65aaff | 0.00 |
| trail_c | tail c0..c0 | shell | brush_fill | 1.33, 1.73 | 2.9 x 0.9 x 0.1 > 10.6 x 0.9 x 0.1 | #ffffff > #fff4d0 > #ffe2ab > #ffbf45 | 0.00 |
| hit | star | neon | - | 1.73, 1.87 | 5.0 x 4.4 x 1.4 > 7.9 x 6.3 x 1.5 | #ffffff > #ffeee2 > #ffcea2 | 0.00 |
| bolt1 | bolt c0..c7 | shell | brush_fill | 1.73, 2.20 | 4.7 x 1.0 x 0.1 > 6.5 x 1.3 x 0.1 > 7.2 x 0.9 x 0.1 | #ffffff > #ffaf3e > #c76022 > #1a1a24 | 0.00 |
| bolt1_edge | bolt c0..c7 | shell | brush_edge | 1.90, 2.20 | 6.6 x 1.2 x 0.1 > 7.2 x 0.9 x 0.1 | #ffffff > #fffbdd > #ffe3ad > #ffc561 | 0.00 |
| bolt2 | bolt c0..c7 | shell | brush_fill | 1.73, 2.20 | 3.2 x 0.9 x 0.1 > 5.8 x 1.3 x 0.1 > 6.5 x 0.9 x 0.1 | #ffffff > #ffb541 > #d66721 > #1a1a24 | 0.00 |
| bolt2_edge | bolt c1..c7 | shell | brush_edge | 1.93, 2.20 | 6.1 x 1.1 x 0.1 > 6.5 x 0.9 x 0.1 | #ffffff > #ffffe3 > #ffe7b6 > #ffca71 | 0.00 |
| bolt3 | bolt c0..c7 | shell | brush_fill | 1.77, 2.20 | 4.3 x 1.2 x 0.1 > 4.6 x 1.3 x 0.1 > 5.1 x 0.9 x 0.1 | #ffffff > #ffa63a > #e46e21 > #1a1a24 | 0.00 |
| bolt3_edge | bolt c1..c7 | shell | brush_edge | 1.93, 2.20 | 4.8 x 1.1 x 0.1 > 5.1 x 0.9 x 0.1 | #ffffff > #ffffe8 > #ffeabd > #ffcf7e | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| scraps | panel 1x1 | 1.74, 15 | 0.6 to 1.0 | 4.44 to 10.0 | 0.278 > 0.694 > 0.556 > 0.0 | [0.0, -10.0, 0.0], 2.2 | #ffffff > #ffcb7c > #65aaff > #457ced | spread 62, box [0.83, 1.39, 0.83], FacingCamera, RotSpeed [-320, 320] |
| glints | glint 1x1 | 1.26, 5 | 0.14 to 0.3 | 0.56 to 2.78 | 0.167 > 1.0 > 0.0 | [0.0, 0.0, 0.0], 0 | #ffffff > #ffffff | spread 180, box [1.67, 2.22, 0.83], FacingCamera, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| glint | 128 |
| panel | 512 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| panel | 1 | 2 | 2.78 x 0.00 x 2.78 |
| body | 1 | 20 | 4.44 x 0.58 x 1.33 |
| wingL | 1 | 6 | 1.83 x 0.25 x 3.28 |
| wingR | 1 | 6 | 1.83 x 0.25 x 3.28 |
| tail | 8 | 160 | 5.83 x 0.97 x 0.11 |
| bolt | 8 | 192 | 6.11 x 1.11 x 0.00 |
| star | 1 | 88 | 4.85 x 4.24 x 1.32 |
| ember | 1 | 8 | 5.56 x 5.56 x 5.56 |
