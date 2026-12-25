# Tipping Stone (Taijutsu)

You stomp one end of a paving slab and the far end flings the enemy up.

Length 2.5 s. **30 parts in total, at most 22 visible at once, 3 emitters (35 particles), 7 sheets, 4628 triangles in the file.** Debris after 2.7 s.

- **Import:** `tipping_stone.glb` (all meshes, in studs for a 5 stud R6 character; names below) and the PNG sheets. Origin of the effect: the ground, x towards the target, y up. How to set up a shell, neon or solid part: `../../../ROBLOX-SETUP.md`.
- **Exact movement:** `timeline.json`, 30 values a second per part. The table is the summary.

**Poses (s):** Caster: 0.20 knee high, 0.33 stomp, 0.80 stands on the low end, 1.18 hops off, 1.42 lands low. Target: 0.52 thrown, 0.95 to 1.35 hangs on his back (air combo), 1.76 lands.

**Mind:** Tint `slab*` and `rock*` with the colour of the ground under the caster. Flat ground only: the low end sinks through the floor. The `chips` can stay out on weak PCs.

| Part | Mesh | Sort | Sheet | From, to (s) | Size in studs (first > last) | Colour | Transparency |
|---|---|---|---|---|---|---|---|
| pit | pit | shell | pit | 0.43, 2.40 | 13.7 x 0.1 x 3.6 > 14.4 x 0.1 x 5.4 > 13.0 x 0.1 x 0.6 | #292429 | 0.00 |
| slab1 | slab1 | solid | stone | 0.43, 2.47 | 2.6 x 0.8 x 3.8 | #cbc8cb | 0.00 |
| slab2 | slab2 | solid | stone | 0.43, 2.47 | 3.4 x 0.8 x 3.8 | #cbc8cb | 0.00 |
| slab3 | slab3 | solid | stone | 0.43, 2.47 | 3.6 x 0.8 x 3.8 | #cbc8cb | 0.00 |
| slab4 | slab4 | solid | stone | 0.43, 2.47 | 3.3 x 0.8 x 3.8 | #cbc8cb | 0.00 |
| slab5 | slab5 | solid | stone | 0.43, 2.47 | 2.5 x 0.8 x 3.8 | #cbc8cb | 0.00 |
| seam | seam c0..c7 | shell | seam | 0.33, 1.50 | 12.2 x 0.1 x 4.2 | #ffffff > #ff9b2f > #ff9d2f > #ffbf4c | 0.00 > 0.38 > 0.00 |
| stomp | burst | neon | - | 0.33, 0.47 | 2.4 x 1.3 x 1.0 > 5.4 x 1.8 x 2.3 | #ffffff > #fff0df > #ffd495 | 0.00 |
| flash | burst | neon | - | 0.43, 0.57 | 3.7 x 2.0 x 1.6 > 8.3 x 5.0 x 3.6 | #ffffff > #fff6ef > #ffd4ab | 0.00 > 0.19 |
| lines | lines | neon | - | 0.47, 0.80 | 2.3 x 6.2 x 1.6 > 2.3 x 6.8 x 1.6 > 0.8 x 2.3 x 0.6 | #fffef9 > #fffae9 > #ffe0b7 > #ffbd56 | 0.00 |
| sweep_ink | sweep c0..c7 | shell | brush_fill | 0.43, 1.00 | 8.7 x 8.1 x 0.4 > 11.2 x 10.5 x 0.5 | #ffffff > #ffa834 > #e1721d > #1d181a | 0.00 |
| sweep_hot | sweep c0..c6 | shell | brush_fill | 0.47, 0.73 | 9.2 x 8.6 x 0.4 | #ffffff > #fffff5 > #fff5cd > #ffda98 | 0.00 |
| sweep_edge | sweep c0..c7 | shell | brush_edge | 0.67, 1.00 | 10.9 x 10.1 x 0.5 > 11.2 x 10.5 x 0.5 | #ffffff > #ffdd9f > #ffa934 > #eb7f22 | 0.00 |
| gust_f1 | gust c0..c7 | shell | brush_fill | 0.43, 0.90 | 9.4 x 0.3 x 1.6 > 13.2 x 0.4 x 3.1 | #ffffff > #ffc258 > #d76e1c > #1d181a | 0.00 |
| gust_f1_edge | gust c0..c7 | shell | brush_edge | 0.57, 0.90 | 12.6 x 0.6 x 2.8 > 13.2 x 0.4 x 3.1 | #ffffff > #ffe3ab > #ffa934 > #eb7f22 | 0.00 |
| gust_b1 | gust c0..c7 | shell | brush_fill | 0.47, 0.90 | 11.4 x 0.5 x 2.3 > 13.1 x 0.4 x 3.1 | #ffffff > #ffaf37 > #e3761e > #1d181a | 0.00 |
| gust_f2 | gust c0..c7 | shell | brush_fill | 1.30, 1.73 | 11.6 x 0.6 x 2.9 > 13.2 x 0.5 x 3.8 | #ffffff > #ffac36 > #e1721d > #1d181a | 0.00 |
| gust_f2_edge | gust c0..c7 | shell | brush_edge | 1.40, 1.73 | 12.6 x 0.7 x 3.4 > 13.2 x 0.5 x 3.8 | #ffffff > #ffcc77 > #ffab35 > #ed8324 | 0.00 |
| gust_b2 | gust c0..c7 | shell | brush_fill | 1.30, 1.77 | 11.0 x 0.5 x 2.5 > 13.2 x 0.5 x 3.8 | #ffffff > #ffb338 > #e97d22 > #1d181a | 0.00 |
| slamflash | burst | neon | - | 1.30, 1.40 | 5.2 x 2.2 x 2.2 > 5.6 x 2.0 x 2.4 > 6.1 x 1.5 x 2.5 | #ffffff > #ffefe0 > #ffc162 | 0.00 |
| stone1 | rock1 | solid | stone | 0.47, 1.87 | 0.7 x 0.6 x 0.6 | #b1acb1 | 0.00 |
| stone2 | rock2 | solid | stone | 0.47, 1.90 | 0.6 x 0.5 x 0.5 | #b1acb1 | 0.00 |
| stone3 | rock3 | solid | stone | 0.47, 1.77 | 0.8 x 0.5 x 0.5 | #b1acb1 | 0.00 |
| stone4 | rock1 | solid | stone | 0.47, 1.77 | 0.8 x 0.6 x 0.7 | #b1acb1 | 0.00 |
| stone5 | rock2 | solid | stone | 0.47, 1.77 | 0.9 x 0.6 x 0.7 | #b1acb1 | 0.00 |
| stone6 | rock3 | solid | stone | 1.30, 2.50 | 1.0 x 0.6 x 0.6 | #b1acb1 | 0.00 |
| stone7 | rock1 | solid | stone | 1.30, 2.50 | 0.5 x 0.4 x 0.5 | #b1acb1 | 0.00 |
| slider1 | rock1 | solid | stone | 0.47, 1.30 | 0.4 x 0.3 x 0.3 | #bfbabd | 0.00 |
| slider2 | rock2 | solid | stone | 0.47, 1.30 | 0.5 x 0.4 x 0.4 | #bfbabd | 0.00 |
| slider3 | rock3 | solid | stone | 0.47, 1.30 | 0.7 x 0.4 x 0.5 | #bfbabd | 0.00 |

| Emitter | Sheet | At (s), Emit | Life | Speed | Size | Acceleration, Drag | Colour | Other |
|---|---|---|---|---|---|---|---|---|
| chips_fling | chips 2x2 | 0.43, 16 | 0.45 to 0.8 | 9.72 to 20.83 | 0.361 > 0.306 > 0.0 | [0.0, -41.67, 0.0], 0 | #bbb5b5 > #bbb5b5 | spread 28, box [8.89, 0.0, 3.61], FacingCamera, RotSpeed [-400, 400] |
| chips_slam | chips 2x2 | 1.27, 14 | 0.35 to 0.6 | 5.56 to 13.33 | 0.306 > 0.25 > 0.0 | [0.0, -41.67, 0.0], 0 | #bbb5b5 > #bbb5b5 | spread 45, box [11.67, 0.0, 4.17], FacingCamera, RotSpeed [-400, 400] |
| glints | glint 1x1 | 0.48, 5 | 0.14 to 0.26 | 0.56 to 2.22 | 0.278 > 1.722 > 0.0 | [0.0, 0.0, 0.0], 0 | #ffffff > #ffffff | spread 180, box [3.33, 4.44, 1.11], FacingCamera, RotSpeed [0, 0] |

| Sheet | Pixels |
|---|---|
| brush_edge | 1024 |
| brush_fill | 1024 |
| chips | 512 |
| glint | 128 |
| pit | 512 |
| seam | 1024 |
| stone | 512 |

| Mesh | Copies (cells) | Triangles each | Size at scale 1 |
|---|---|---|---|
| slab1 | 1 | 76 | 2.58 x 0.81 x 3.78 |
| slab2 | 1 | 92 | 3.38 x 0.83 x 3.79 |
| slab3 | 1 | 92 | 3.65 x 0.81 x 3.78 |
| slab4 | 1 | 92 | 3.30 x 0.83 x 3.78 |
| slab5 | 1 | 76 | 2.50 x 0.83 x 3.78 |
| seam | 8 | 24 | 12.22 x 0.00 x 4.23 |
| pit | 1 | 4 | 2.78 x 0.00 x 2.78 |
| sweep | 8 | 272 | 10.73 x 10.00 x 0.44 |
| gust | 8 | 192 | 12.47 x 0.64 x 3.00 |
| burst | 1 | 104 | 5.36 x 2.84 x 2.29 |
| lines | 1 | 56 | 2.29 x 6.18 x 1.59 |
| rock1 | 1 | 44 | 0.73 x 0.55 x 0.63 |
| rock2 | 1 | 44 | 0.79 x 0.56 x 0.63 |
| rock3 | 1 | 44 | 0.89 x 0.55 x 0.59 |
