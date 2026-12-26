# Stone 60, garments (maroon fitted top with stand-up collar and knotted loops), 2026-12-26, stone-60s-a
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-60-wip.jpg` (drawings, front, both sides, back, walk, sprint four times, slide, close). White light, no colours tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneKnotTop (body, collar, three knots) | Torso | 2,390 | #5f3944 |
| shared: MistWaistWrap | Torso | 342 | #574b46 |
| shared: PlainSleeve**R** only, LongGlove**L** only | arms | 480, 598 | #5f3944, #303136 |
| shared: SandGatherHip, StoneBalloonLegR/L | | 440, 556 each | #5f3944 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #463c38, #303136, skin |

**Own part 2,390; whole look 7,112; one new sheet v60, 1024 x 512 in the game; no panels, no bones.** Size and centre: `models/stone60_parts.json`.
**Sides, as the drawing:** closes on the wearer's right, sleeve right, bare arm with glove left.
**Painted, not dyed:** the knots (as a dye of #3e2f2a, the same as the leather of 22).
Drawn: `stone19_shirt.png` (as it is) and `leaf43_pants` in #5f3944.

**Files** (`world-art/clothing/src/`): `stone_60hd.py`, `gen60.py`, `looks60.py`, `look_t60.py` (also for 61 and 62), `look_t60*.json`, `pic_t60.py`, `build_t60.ps1 [-Paint] [-NoBuild] -Looks t60,t60z` (call with `&`). In `models/` (this PC only): `hq_v60.glb`, `hq_v60_*_1k.png` (colour = `color_game_1k`).

## Room for accessories (headband only in the drawing)
- Top off the body, front / back: .098 at the shoulder, .112/.104 at y .40, .136/.126 at y .02 (bags over the sash), side .050 to .078. Knots stand .12 in front of the cloth: y .775, .52, .255, x .06 to .70 on the right. Left half of the chest is free.
- Collar top y 1.340 behind, 1.215 in front: nothing at the neck.

## Ids (nothing changed; all new, numbers from 42 up)
Over or top slot, e.g. `knottop.stone`: StoneKnotTop, own #5f3944. The rest: the shared set; `onesleeve.stone` of 19 and 22 brings shirt and sleeve. No `Need`.

## Other than the drawing
- **No black hand band on the right.** `HalfGlove` and `LongGlove` are thicker than `PlainSleeve` and come through it (both tried). The game needs a hide rule: with PlainSleeve on an arm, no HalfGlove, LongGlove or WorkGlove on that arm. The table of the shared pieces names HalfGloveR for 60: do not use it.
- Two pieces instead of the suit of the garment drawing; the sash covers the join. Straight sleeve hem, as worn.
- Less shin shows (R6 legs).

## Small faults (all in shared parts)
Thin skin lines at the corners of LongGlove; stripes on the top of PlainSleeve in a sprint; a line across the trousers where the hip lies over the leg.

## Not checked
Studio, game light, kick, top without the sash (hem y -.40, edge is finished), other dyes, hair on the collar.

## Left for Studio
Upload `hq_v60.glb` and the four `_1k` maps, `gen60.py slots`, Kit (1 part), id, look, the hide rule above (rest as StoneLoopJacket of 22).