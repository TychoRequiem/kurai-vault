# Cloud 28, garments (straight light grey vest, plaited white rope over chest and back), 2026-12-26, cloud-28-30
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/cloud-28-wip.jpg` (drawings, front, both sides, back, walk, sprint, slide, close). White light, start colours, not tuned. **Nothing moves: no panels, no bones.**

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| CloudStraightVest (body, neck band, six bows of cord) | Torso | 1,984 | #9a9b9b |
| CloudPlaitRope (one closed plait with a knot on the chest) | Torso | 2,922 | #d0cfcb |
| shared: MistWaistWrap | Torso | 342 | #2b2b2e |
| shared: SandGatherHip, StoneBalloonLegR/L | | 440, 556 each | #2b2b2e |
| shared: CloudArmGuardR/L | arms | 564 each | #9a9b9b |
| shared: CloudCordShinR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #d0cfcb, #2b2b2e, skin |

**Own parts 4,906; whole look 9,678; one new sheet v28, 1024 x 512 in the game.** No stand-ins.
**Painted, not dyed:** the cords of the vest (as a dye of #2b2b2e).
**Sides, as the worn drawing:** rope over the wearer's right shoulder, down to the left side of the waist, knot on the chest right of the middle.
Drawn: `templates/cloud28_shirt.png` (new, no sleeves, round neck) #9a9b9b; `leaf43_pants` #2b2b2e.

**Files** (`world-art/clothing/src/`): `cloud_28hd.py`, `looks_c28.py`, `look_c28.py`, `look_c28*.json`, `pic_c28.py`, `gen_c28.py`, `build_c28.ps1 -Nr 28 [-Paint] [-Cloth] [-NoBuild] -Looks c28,c28z` (call with `&`). In `models/` (on this PC only, except the json): `hq_v28.glb`, `hq_v28_*_1k.png`, `cloud28_parts.json`. Sheet (2048 x 1024) free from x 1020 to 2030, y 500 down.

## Room for accessories (not mine: headband)
- **Vest off the body**, front / back: y .72 .128/.114; .40 .134/.118; .02 .134/.124; under the wrap .062 to .076. Side .044 to .064. Neck band top y 1.09 at the shoulder.
- **Rope:** .30 wide, up to .25 off the vest, the knot .33. Top y 1.27 on the right shoulder, x .64 to .94. On the left side it lies at y -.06 and partly inside the hanging arm. No shoulder plate on the right, no other strap over the chest.

## Ids (nothing changed; map: "flak, slopes -> 28 one-strap vest")
| Id | What |
|---|---|
| `flak` and `slopes` of Cloud (names from the map, slots not looked up) | "Straight Vest": CloudStraightVest with CloudPlaitRope, own #9a9b9b, rope stays #d0cfcb; **new look, ids stay** |
| wrap, trousers, guards, shins, sandals | shared set |

- **To decide:** two old ids get the same garment. Rope as an item of its own? It is a separate part, so either way works. If `flak.cloud` needs a rank, as `flak.stone` does (not looked up): the drawing is no rank vest.

## Other than the drawing
- The rope is a real plait of three strands (garment drawing); the worn drawing shows a twisted one, as 26 has.
- The wrap is the shared one: .42 high, lower than drawn. Six bows, not eight: on the left the rope covers the lower ones.

## Small faults
- From exactly the side you see dark notches along the inside of the rope: the backs of the strands are left out.
- The rope goes into the hanging left arm for a small part.
- Shared: linen of the shin looks yellowish in this preview.

## Checked and not checked
- Checked: the views in the picture. Not checked: Studio, game light, `motion_check`, high kick, vest without the wrap (hem y -.42), other dyes, hair, small body.

## Left for Studio
1. Upload `hq_v28.glb`, the four `_1k` maps (`color_game_1k`), `cloud28_shirt.png`. 2. `gen_c28.py 28 slots`, Kit (2 parts). 3. Ids above, backups first. 4. Hide rules: vest as StoneLoopJacket of 22; the rope goes off with coats, capes and shoulder plates.
