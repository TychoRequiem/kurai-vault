# Cloud 68, garments (tea house server, townswoman: straw blouse, crimson waistcoat, white sash, long pleated moving skirt, cloth shoes), 2026-12-26, cloud-66-68
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-68-wip.jpg` (drawings, front, side, back, walk, sprint four times, slide, high kick, close). White preview light, start colours, not tuned. For everyone, no gender.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudServerBlouse** (crossover, stitched collar; ends flat under the sash) | Torso | 1,024 | #c4b78f |
| **CloudServerSleeveR/L** (wide, to the elbow) | arms | 462 each | #c4b78f |
| **CloudWaistcoat** (open, no collar) | Torso | 1,084 | #5f3944 |
| **CloudPleatSkirtFront, CloudPleatSkirtBack** (**with bones**) | Torso | 1,024, 720 | #434346 |
| **CloudClothShoeR/L** (with the white sock, painted, not dyed) | legs | 620 each | #2b2b2e |
| shared: MistWaistWrap | Torso | 342 | #d0cfcb |

**Own parts 6,016; whole look 6,358; one new sheet v68, 1024 x 1024 in the game; 2 panels, 28 bones.** The sheet is nearly full.
Drawn: `cloud29_shirt` #c4b78f, `leaf43_pants` **in the dye of the skirt** (#434346): when the skirt flies open you see an underskirt, not bare legs.
**Sides:** the wearer's left front of the blouse lies on top (both drawings).

**Files** (`world-art/clothing/src/`): `cloud_68hd.py` (shape, paint, `SPEC`), `looks_c68.py`; with number 68: `build_c66.ps1 -Nr 68 [-Paint] [-NoBuild] [-Fbx] -Looks c68,c68z`, `sim_c66.py`, `dry_c66.py`, `skirt_fbx_c66.py`, `pic_c66.py`. In `models/` (this PC only): `hq_v68.glb`, `hq_v68_cloudpleatskirtfront` / `_cloudpleatskirtback` `.fbx` and `.glb`, `hq_v68_*_1k.png`, `cloud68_parts.json`, `cloud68_bones.json`.

## Moving skirt
Two whole panels. **Both go round the whole side** (front to z +.44, back to z -.44, the front .056 outside the back), so in a walk no leg shows, only sock and shoe. The hem of each rises towards its hidden edge (.22 front, .30 back): that corner sinks when a leg swings. The pleats are real steps in the hem, sewn down to y -.9. Bones unrotated, + about X = forward, at most 4 per point.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.47 | -/+.5610 | +.97 | -/+.3656 |
| r2 | -.97 | -/+.6429 | +.47 | -/+.4475 |
| r3 | -1.47 | -/+.7015 | -.03 | -/+.5061 |
| r4 | -1.97 | -/+.7539 | -.53 | -/+.5585 |
| hem, no bone (tail .51) | -2.48 | | -1.04 | |

- **Columns** c1 x +.55, c2 0, c3 -.55. **Prefix** `PSF` and `PSB`; 14 bones each (root without weights, hold, 3 x 4). Still top edge y -.40 to -.47 under the sash.
- **Part centre** 0, -1.440, -/+.1954; **size** front 2.649 x 2.080 x 1.271, back 2.538 x 2.080 x 1.271.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `CloudPleatSkirtFront = { Bones = "PSF_c%d_r%d", Side = -1, Follow = 1, Edge = 0.05 },`
  `CloudPleatSkirtBack = { Bones = "PSB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Edge = 0.05 },`
- **Dry test with the present cloth script** (`dry_c66.py 68`, own copy), deepest point in a bare leg below the hinge zone: **0** in stand, walk, sprint (.003), stop, slide, high kick, jump, sitting, our walk, sprint, stop and jump. Fighting moves with a leg out to the side go through the part that lies round the side: thrown .04, leg out in a kick .05, sweep .14, slide with a leg out .27, our kick .34, our sweep and side kick .42. What comes through has the colour of the skirt.

## Room for accessories (tray, teapot, hairpins)
- Nothing on the head. Collar top y 1.24 behind, out to .67. Hands and forearms free below arm y -.04; sleeve hem .23 off the arm.
- An apron would have to lie on this grid (columns, rows as above). Sash .13 to .15 off the body.

## Ids (nothing changed; from 42 up all new)
| Id, proposal | What |
|---|---|
| `serverblouse.cloud` (top) | blouse and both sleeves, own #c4b78f |
| `waistcoat.cloud` (over) | CloudWaistcoat, own #5f3944 |
| `pleatskirt.cloud` (legs) | both panels, `leaf43_pants` in the same dye, own #434346 |
| `clothshoes.cloud` (feet) | CloudClothShoeR/L, own #2b2b2e; SandFoot off |

- Skirt and blouse need a sash over y -.08 to -.50, without one the join shows.

## Other than the drawing
- Four pleats in front, three behind and one on each side; sleeves reach the elbow, not the middle of the forearm. Crimson is the wine red of the brief.

## Small faults
- **The sash comes out cream, with grey streaks,** next to the drawing: the sheet of `mistshared` still has its warm cast (I was not to change it). The same correction as for `cloudshared` (`white_c66.py`) would help, but Mist outfits use that sheet too: to decide.
- Sprint: the front corner of a side hangs down in a point; from behind you see the dark inside of the other panel. High kick and slide: the front flies up.
- Standing, from the side: a small step in the hem where the front lies over the back.

## Not checked
Studio, game light, `motion_check`, other dyes, single items and mixes, waistcoat without the blouse (its neck is open inside), long hair on the collar.

## Left for Studio
1. Upload `hq_v68.glb`, the two panels as FBX (count 14 bones each), the four `_1k` maps. Slots: blouse and waistcoat Chest, sleeves Shoulder, panels Waist, shoes Feet.
2. The two cloth entries, dry test, `pack.ps1`; `KuraiClothFar` as WrapSkirtFront and WrapSkirtBack.
3. Ids, look, hide rules (skirt never with trousers that stand off the leg, shin guards or other skirts; shoes hide every sandal and SandFoot), backups first. Look first: straw and white in our light, then walk, sprint, slide, kick once.
