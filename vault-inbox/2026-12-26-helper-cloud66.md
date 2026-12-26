# Cloud 66, garments (sleeveless white hooded top with a diagonal front and three black knots), 2026-12-26, cloud-66-68
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-66-wip.jpg` (drawings, front, both sides, back, walk, sprint four times, slide, close). White preview light, start colours of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudHoodVest** (body, hood, three knots) | Torso | 2,376 | #d0cfcb |
| shared: CloudStripeSleeveR/L | arms | 288 each | #5f3944 |
| shared: WideHip, WideShortR/L (leaf46hd, sheet v46) | | 168, 616 each | #5f3944 |
| shared: MistPlainShinR/L, MistCuffSandalR/L, SandFootR/L | legs | 168, 388, 271 each | #2b2b2e, skin |
| shared: CloudShinGuardR/L, over MistPlainShin | legs | 412 each | #9a9b9b |

**Own part 2,376; whole look 6,830; one new sheet v66, only 1024 x 512 in the game; no moving panels, no bones.** Free on the sheet (2048 x 1024): x 1290 to 2040, y 580 down. Drawn: `cloud26_shirt` #d0cfcb, `leaf43_pants` #5f3944. Painted, not dyed: ochre edge #a08a55, black knots.
**Sides:** the wearer's left front lies on top, its edge runs down on the right half (both drawings).

**Files** (`world-art/clothing/src/`): `cloud_66hd.py`, `looks_c66.py`; for 66 to 68 together, always with the number: `build_c66.ps1 -Nr 66 [-Paint] [-NoBuild] -Looks c66,c66z` (call with `&`), `pic_c66.py 66`; pictures with `look_c25.py`. In `models/` (this PC only): `hq_v66.glb`, `hq_v66_*_1k.png` (colour = `color_game_1k`), `cloud66_parts.json`.
**White:** `white()` of 25, and `cool()` here does the same for the painted ochre and black.

## Room for accessories (not mine: headband only)
- Hood off the neck: inner edge .65 round the middle of the neck, crest y 1.20 behind; it lies on the back to y .22, .29 off the body. Headband ends may hang to y 1.20.
- Body .10 to .13 off in front and behind, hem y -.74 (front middle -.775). A belt over it needs .14; no belt is drawn.

## Ids (nothing changed; from 42 up all new)
| Id, proposal | What |
|---|---|
| `hoodvest.cloud` (over) | CloudHoodVest, own #d0cfcb |
| `stripesleeves.cloud` (arms) | CloudStripeSleeveR/L, #5f3944 |
| trousers, shins, guards, sandals | shared: see [[2026-12-26-helper-cloud-shared]] |

## Other than the drawing
- Hem at the hip instead of just under it: lower, a raised thigh comes through in every sprint.
- The three knots sit a little closer together (short R6 chest); the hood is flatter. Crimson is the wine red of the brief.

## Small faults
- The hood shows its rings quite strongly from straight behind; in the slide its left end stands a little off the chest.
- WideShort (shared): dark painted fold between the legs in front, line across at the top of the legs.
- High kick: the raised leg hides the hem in the picture; the thigh probably comes through it.

## Not checked
Studio, game light, `motion_check`, other dyes, long hair on the hood, arms raised high.

## Left for Studio
1. Upload `hq_v66.glb` and the four `_1k` maps. Slot of the part: Chest.
2. Hide rules as other sleeveless `over` pieces; nothing with a collar, scarf or cape over the hood.
3. Look once at sprint, slide and a kick.
