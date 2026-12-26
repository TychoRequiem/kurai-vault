# Cloud 25, garments (white one-shoulder vest with tied strap over a black high-neck top), 2026-12-26, cloud-25-27
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-25-wip.jpg` (drawings, front, both sides, back, walk, sprint four times, slide, close). White preview light, start colours of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudSlantVest** (vest, strap over the right shoulder, two tied cords) | Torso | 1,852 | #d0cfcb |
| reused: StoneHighNeck (Stone 21, sheet v21) | Torso | 1,000 | #2b2b2e |
| shared: LongGloveR/L (sheet d3) | arms | 598 each | #2b2b2e |
| shared: MistWaistWrap | Torso | 342 | #5f3944 |
| shared: SandGatherHip, SandGatherLegShortR/L | | 440, 492 each | #434346 |
| shared: MistPlainShinR/L, MistCuffSandalR/L, SandFootR/L | legs | 168, 388, 271 each | #2b2b2e, skin |
| shared: CloudShinGuardR/L, over MistPlainShin | legs | 496 each | #9a9b9b |

**Own part 1,852; whole look 8,460; one new sheet v25, only 1024 x 512 in the game; no moving panels, no bones.** Free on the sheet (2048 x 1024): everything below y 545 except x 0 to 220. Drawn underneath: `leaf3_shirt` #2b2b2e, `leaf43_pants` #434346. Painted, not dyed: the black cords.
**Sides:** strap on the wearer's right, in both drawings.

**White cloth:** the painted cloth of all our sheets is warm, which turns the white dye into linen. `white()` in `cloud_25hd.py` takes 70% of that cast out of the dyed part of the colour map (brightness stays). Outfits 26 and 27 do the same. **To check in the game light, and then the same for shared white parts** (SandShinWrap, white stripes), which stay yellower.

**Files** (`world-art/clothing/src/`): `cloud_25hd.py`; for 25, 26 and 27 together, always with the number: `build_c25.ps1 -Nr 25 [-Paint] [-NoBuild] -Looks c25,c25z` (call with `&`), `look_c25.py`, `pic_c25.py 25`, `gen_c25.py 25`; `looks_c25.py`. In `models/` (this PC only): `hq_v25.glb`, `hq_v25_*_1k.png` (colour = `color_game_1k`), `cloud25_parts.json`.

## Room for accessories (not mine: headband only)
- Nothing on the head or neck. Collar top y 1.26 behind, 1.20 in front, so no headband at the neck.
- Vest off the body: chest .11, just over the sash .16 in front and .15 behind; knots stick out to .19 at x .63, y .74 (front) and x .74, y .63 (back). Strap top y 1.07.

## Ids (nothing changed; Catalog copy of 25 December, compare with main first)
| Id | What | |
|---|---|---|
| `fit.cloud` (over) | was "Fitted Flak", becomes "Slant Vest": CloudSlantVest, own #d0cfcb | **new look, id stays** (as in REDESIGN-MAP) |
| `highneck.stone` or a general `highneck` (top) | StoneHighNeck in #2b2b2e | shared with Stone 21 |
| arm sleeves, sash, trousers, shins, sandals | shared set | see [[2026-12-26-helper-cloud-shared]] |
- **To decide:** `fit.cloud` needs Chunin; the drawing is no rank vest, so without `Need` and `Gender`? Look `flak_fit` wears it with `Flak = true` and changes by itself.

## Other than the drawing
- Finer twill instead of the coarse weave; seams quiet. Bow with two loops and two ends as on the garment drawing (the worn one has a single loop).
- Less shin shows, and the slant is a little flatter in front, both from the R6 body. Crimson is the wine red of the brief, calmer than drawn.

## Small faults
- From the side the strap is a thin white line round the bare arm; in a sprint its edge shows as a flat band over the shoulder.
- LongGlove (shared, not changed): a hairline of skin along the corners of the arm in a sprint.
- Trousers and hip: a line across at the top of the legs, as with every use of these shared parts.

## Not checked
Studio, game light, `motion_check`, other dyes, the vest without sash or without the high-neck top (its upper edge then shows about .05 above the skin), hair on the strap, arms raised high.

## Left for Studio
1. Upload `hq_v25.glb` and the four `_1k` maps. Judge the white first.
2. `gen_c25.py 25 slots`, Kit (1 part), id and look as above, backups first.
3. Hide rules: vest as other sleeveless `over` pieces; with StoneHighNeck nothing hides. Look once at sprint, slide and a kick.
