# Stone 23, garments (open long vest in mustard over a dark long shirt), 2026-12-26, stone-23
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-23-wip.jpg` (drawings, front, side, back, walk, sprint three times, slide, high kick, shirt alone, close). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneOpenVest (body, collar band) | Torso | 1,288 | #9a7a48 (new mustard, was #8c7c4e) |
| StoneOpenVestFront (two loose halves), StoneOpenVestBack (split) (**with bones**) | Torso | 528 each | #9a7a48 |
| StoneLongShirt (body of the shirt, to the hip) | Torso | 740 | #303136 |
| shared: MistWaistWrap (belt) | Torso | 342 | #5f3944 |
| shared: NightSleeveR/L (v09) | arms | 496 each | #303136 |
| existing: WorkGloveR/L (s47, accessory) | arms | 344 each | #303136 |
| shared: SandGatherHip, SandGatherLegShortR/L | | 440, 492 each | #463c38 |
| shared: SandShinWrapR/L, MistCuffSandalR/L, SandFootR/L | legs | 216, 388, 271 each | #303136, #303136, skin |

**Own parts 3,084; whole look 8,280 with gloves; one new sheet v23 (1024 x 1024 in the game); 2 panels, 28 bones.** No stand-ins.
**Painted, not dyed:** the brown band along neck and front edges, the same as a dye of #463c38. It stays brown when the vest changes colour.
**Shirt:** made as a shape of its own, because it has to show in the opening down to the hip (hem y -.93). Drawn shirt under it: `templates/stone23_shirt.png` (new) #303136; trousers `leaf43_pants` #463c38.

**Files** (`world-art/clothing/src/`): `stone_23hd.py` (shape, paint, `SPEC`, weights), `sim_t23.py`, `skirt_fbx23.py`, `gen23.py`, `looks23.py`, `look_t23.py`, `look_t23*.json`, `pic_t23.py`, `build_t23.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t23,t23z,t23s,t23n` (call with `&`). In `models/` (glb, fbx and maps on this PC only): `hq_v23.glb`, `hq_v23_stoneopenvestfront` / `_stoneopenvestback` `.fbx` and `.glb`, `hq_v23_*_1k.png`, `stone23_parts.json`, `stone23_bones.json`. Sheet free for the accessories from y 1700 down (of 2048).

## Moving panels: from the hinge to mid-thigh, round both corners
Body and panels meet in one line at y -.47, under the sash (-.08 to -.50), and read one painting, so the vest is also whole without the sash. Front open in the middle: .60 wide at the sash, .73 at the hem. Back: one cloth, split from y -1.05 to the hem. Bones unrotated, + about X = forward, -Z = front.

| Bone row | Y | Z front / back | Y in the part | Z in the part, front / back |
|---|---|---|---|---|
| hold (x 0), r1 = hinge | -.470 | -/+.5590 | +.565 | -.2392 / +.2408 |
| r2 | -.830 | -/+.6146 | +.205 | -.2948 / +.2964 |
| r3 | -1.190 | -/+.6559 | -.155 | -.3361 / +.3377 |
| hem, no bone | -1.600 | | | |

- **Columns** front c1 to c4 x .90, .40, -.40, -.90; back .90, .30, -.30, -.90. c1 c2 = right leg, c3 c4 = left leg.
- **Prefix** `OVF` and `OVB`: `OVF_root` (part centre, no weights) > `OVF_hold` > `OVF_c1_r1` > .. `r3`; 14 bones each. In the back c2 and c3 run into each other above the split.
- **Part centre** .0023, -1.035, -.3198 / -.0020, -1.035, .3182; **size** 2.427 x 1.130 x .840 / 2.389 x 1.130 x .836.
- **Entries for `ClothMotion.Garments`** (shared file not changed):
  `StoneOpenVestFront = { Bones = "OVF_c%d_r%d", Side = -1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Edge = 0.05 },`
  `StoneOpenVestBack = { Bones = "OVB_c%d_r%d", Side = 1, Columns = 4, Rows = 3, Cut = { 2 }, Follow = 1, Air = 0.95, Edge = 0.05 },`
- For `dry-test/garments.js`: `['Stone 23', 'stone23_bones.json', { StoneOpenVestFront: 'hq_v23_stoneopenvestfront', StoneOpenVestBack: 'hq_v23_stoneopenvestback' }]`.
- **Dry test with the cloth script on disk** (own copy, 26 Dec), deepest point in a bare leg below the hinge zone: stand, walk, sprint, stop, slide, high kick, jump, sitting, thrown, our walk, sprint, stop, jump **0**; leg out to the side .05; side kick .33; sweep .10, our sweep .26; our kick .15. All but our kick at the side edge of the back. Mist 58 (same layout, in the game) in the same run: side kick .19, sweep .05, our sweep .12, our kick .14.

## Room for accessories (not mine: maroon head cloth with plate, blanket roll, canteen, bead necklace, gloves)
- **Collar:** inner radius .67 to .70 at the neck, top y 1.245 behind, 1.07 at x .455 in front. The ends of the head cloth hang behind the collar above y 1.25, or .75 and more from the middle.
- **Necklace:** the opening is .29 to .34 to each side of the middle; shirt front at z -.53 to -.54, front edges of the vest up to z -.61. Beads inside the opening down to about y .5, or over the bands from z -.64.
- **Vest off the body**, front / back: y .72 .124/.116; .40 .128/.116; .02 .136/.128 (widest, over the sash); -1.0 .152; hem .216. Side .050 to .070 beside the arm, .122 at y -1.0, .186 at the hem.
- **Blanket roll:** on the back, flat from y .9 to .1, z from .63. **Canteen:** at the hip lies moving cloth below y -.47: hang it from the sash, at least .25 off the body, or on the leg under the vest it goes through.

## Ids (nothing changed; map: "bouldershort, jacket -> 23 open jacket")
| Id | What | |
|---|---|---|
| `jacket.stone` (over) | "Open Long Vest": StoneOpenVest, StoneOpenVestFront, StoneOpenVestBack, own #9a7a48 | **new look, id stays** |
| `bouldershort.stone` (over, was "Male") | same kit, own #574b46 as a start | **new look, id stays**, for everyone |
| new, top slot, e.g. `longshirt.stone` | StoneLongShirt, NightSleeveR/L, `stone23_shirt`, own #303136 | new |
| sash, trousers, shin wrap, sandals | see the shared set | shared |

- **To decide:** two old ids get the same garment; keep both (nobody loses anything) or show only one in the shop.
- Look `boulder_slate` in the catalog also uses `bouldershort`: look at it once.

## Other than the drawing
- R6 is short, so the vest is .1 to .2 higher on the thigh than a scaled drawing and less trouser shows; the hem ends level with Stone 20 (y -1.60).
- The band is a little wider than drawn in proportion to the mustard, so that the opening shows the shirt.
- The split has a turned edge and a small bar tack on top. Gloves have the tie of the Work Gloves; no thumb.
- Trousers under the vest and sleeves as the shared set has them.

## Small faults
- **High kick and slide:** the parts that wrap round the corner curl into a round flap at the side, with the lining in sight; in the slide a narrow point of cloth stands beside the belly. Mist 58 curls the same way in the dry test.
- **Side kick, sweep:** trousers through the side of the back panel for a moment.
- Side: front and back sway apart at the side seam in a sprint; trousers show there.
- Neck of the shirt comes to a soft point in the middle, rounder in the drawing.
- Shirt without the vest: two faint upright shades on the chest (painted shade of the vest), a hair of skin along the shoulder edge from above, open at the sides under the sash.
- Shared parts, not changed: light speck at the shoulder corner of NightSleeve in a sprint, line across the trousers at the hip.

## Checked and not checked
- Checked: the views in the picture; vest without the sash (standing); glb and fbx read back (14 bones each, places within .0001, no turn, at most 4 bones per point, none on the root); dry test above.
- Not checked: Studio, game light, other dyes, vest over other shirts and trousers, hair on the collar, real accessories, small body. Poses in the picture are the sums of `sim_t23.py`, not the game.

## Left for Studio
1. Upload `hq_v23.glb`, the two panels as FBX (count 14 bones, unrotated), the four `_1k` maps, `stone23_shirt.png`. v09 and s47 have to be there too.
2. `gen23.py slots`, Kit (4 parts), the two cloth entries.
3. Ids and looks above, backups first.
4. Hide rules: vest body as TideCoat of Mist 18, panels never with other long skirts, aprons or coat tails. The shirt stays under open vests, off under closed tops.
5. Look first: mustard in our light, band against vest, then sprint, slide, kick once.
