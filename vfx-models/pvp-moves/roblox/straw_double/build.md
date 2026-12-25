# 14 Straw Double (B)
**Numbers:** only while running. Press 0; at 0.10 s the run goes on as a copy: your own figure, same running clip in the same step, 41 studs/s straight on, 1 s. You: brake to 30 % for 0.06 s (only if the enemy is in front, so you come out from behind the copy), cut away 55 degrees, full speed at 0.26 s. No damage. The copy bursts on a blow, a thrown thing, when it runs into someone, or after 1 s.
**Fist in the straw:** free 0.80 s after the punch started instead of 0.62 (own choice; with 0.62 your answer lands with only 0.07 to 0.12 s left).
**Tells:** no shadow, no footsteps (in the film: no dust at its feet; you do kick up dust).
**The dummy:** goes on with the runner it was watching for 0.25 s after the split, then nearest / straight ahead / the one with a shadow (from 0.45 s). Punch 0.20 + 0.20 s, box 3.25 at 3 studs, as in the game.
**Tested (8 times slower):** see MOVES.md, 14.
**Meshes** (`src/straw.py`, plain Python, every stalk its own tube, twisted rope; picture `straw.png` 512): trunk 4,448, head 2,292, limb 2,700 triangles (4 x), only for 0.06 s; then trunk_open 1,872, limb_open 988 (4 x), loose0/1 260/180 (6 x), rope 456, floor 1,240. All gone 1.8 s after the burst.
**Emitters (3):** step dust 1 per step, straw dust 5, chaff 10.
**For the game:** upload meshes and picture, `AGE = 1`; clone the figure once at the start of the fight, not at the press; the server moves only one point for the copy. The grey of the dummy is only for this film.