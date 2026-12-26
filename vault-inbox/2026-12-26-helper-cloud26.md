# Cloud 26, garments (white crossover top with crimson collar, thick double rope belt), 2026-12-26, cloud-25-27
**Ready offline: modelled, painted, posed, dry-tested. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-26-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White preview light, start colours of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudWrapTop** (body, collar) | Torso | 1,344 | #d0cfcb |
| **CloudRopeBelt** (two turns, knot) | Torso | 1,836 | #d0cfcb |
| **CloudRopeEnds** (the two loose ends, **with bones**) | Torso | 368 | #d0cfcb |
| shared: CloudPleatHip, CloudPleatLegR/L (own bones, on the legs) | | 440, 876 each | #2b2b2e |
| shared: CloudStripeArmR/L | arms | 216 each | #5f3944 |
| shared: SandOpenSandalR/L, SandFootR/L | legs | 332, 271 each | #2b2b2e, skin |

**Own parts 3,548; whole look 7,378; one new sheet v26, only 1024 x 512 in the game; 1 moving part, 8 bones** (and the trouser legs, 8 each). Drawn: **new `cloud26_shirt.png`** (white, V in front, no sleeves; `cloud_26hd.py cloth`), dye white, also for 27; `leaf43_pants` #2b2b2e.
**Painted, not dyed:** the crimson of the collar (as a dye of #5f3944). White: see `white()` in the note of [[2026-12-26-helper-cloud25]]. The white stripes of CloudStripeArm are still the yellower linen: give `cloudshared` the same treatment if white is approved.
**Sides:** left side lies over the right, closes on the wearer's right, as both drawings.

**Files** (`world-art/clothing/src/`): `cloud_26hd.py`, `looks_c26.py`, `look_c26.py`, `sim_c26.py 26`, `dry_c26.py 26`, `skirt_fbx_c26.py`; `build_c25.ps1 -Nr 26 [-Paint] [-NoBuild] [-Fbx] -Looks c26,c26z` (call with `&`), `pic_c25.py 26`, `gen_c25.py 26`. In `models/` (this PC only): `hq_v26.glb` (still parts), `hq_v26_cloudropeends.fbx` and `.glb`, `hq_v26_*_1k.png`; `cloud26_parts.json`, `cloud26_bones.json`.
`lay()` in `cloud_26hd.py` lays a three-strand rope along any line (also for the rope over the chest of 28).

## Moving part: CloudRopeEnds
Hinge y -.50, just under the lower turn; ends at y -1.08. Bones unrotated, + about X = forward, at most 4 per point.

| Bone row (c1 x +.17, c2 x -.17) | Y | Z | Y in the part | Z in the part |
|---|---|---|---|---|
| hold (x 0), r1 | -.50 | -.7426 | +.2369 | -.0138 |
| r2 | -.69 | -.7269 | +.0469 | +.0019 |
| r3 | -.88 | -.7223 | -.1431 | +.0064 |

- `CRE_root` (part centre, no weights) > `CRE_hold` > `CRE_c1_r1` > `r2` > `r3`. Centre -.0025, -.7369, -.7288; size .788 x .686 x .174. Tail .20.
- Entry for `ClothMotion.Garments` (shared file not changed): `CloudRopeEnds = { Bones = "CRE_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1, Margin = 0.23 },`
- **Dry test with the present cloth script** (`dry_c26.py 26`, own copy): deepest point in a bare leg below the hinge zone **0** in all 19 movements. In the sums for the picture: .12 at the hinge in a high kick, else free.

## Room for accessories
- **Neck plate:** collar crest y 1.19, inner side .64 from the middle behind and at the sides. Between neck (.60) and collar there is about .04: a plate on a band has to stand above y 1.0 to 1.2 **inside** a slightly wider collar or lie over it; in front the V is free down to y .52.
- Rope: outside .25 off the body in front and behind (knot .39), .16 at the side; y -.10 to -.52. The hanging ends reach x +/-.40, y -1.08.

## Ids (nothing changed; Catalog copy of 25 December, compare with main first)
| Id | What | |
|---|---|---|
| `summit.cloud` (over) | was "Mountain Kimono", becomes "Crossover Top": CloudWrapTop, own #d0cfcb | **new look, id stays** |
| `tie.cloud` (over) | was "Side-Tie Tunic": the same new look (REDESIGN-MAP names both); colour ids own, grey, storm, wheat, dusk stay | **new look, id stays** |
| `ropebelt.cloud` (belt) | "Rope Belt": CloudRopeBelt and CloudRopeEnds, own #d0cfcb | new |
| `hakama.cloud` (legs) | the pleated trousers of the shared set, black as own? | main chat decides |
- Look `summit` (starter) wears `summit$`, `summitsleeve$`, `hakama$`, `obi$`: make it the whole of 26. `evening` wears `tie$`. The part TieTunic is used by other villages: do not remove it.

## Other than the drawing
- V a little higher and the crossing in the middle of the chest, so the band stays readable on the R6 chest; rope two turns lying against each other, ends straight cut with a wound cap (garment drawing).
- Trousers and forearms as the shared set made them.

## Small faults
- Behind, the lower edge of the collar shows as a short step on the back between x -.3 and .3.
- In a sprint the end over the raised thigh folds short; in the slide both ends bunch before the knot.
- With an arm swung back, the strands at the side of the belt look longer than in front.

## Not checked
Studio, game light, `motion_check`, other dyes, top without the rope (its hem y -.50 then shows, plain), belt over other tops, hair (long braid) on the collar.

## Left for Studio
1. Upload `hq_v26.glb`, `hq_v26_cloudropeends.fbx` (count 8 bones), the four `_1k` maps and `cloud26_shirt.png`. Judge white and collar first.
2. `gen_c25.py 26 slots`, Kit (3 parts), the cloth entry, ids and look as above, backups first.
3. Hide rules: belt and ends always together, not with other sashes, aprons or long fronts; top as DuskTop of 49.
