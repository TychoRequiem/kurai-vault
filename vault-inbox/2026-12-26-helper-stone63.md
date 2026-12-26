# Stone 63, garments (mustard tunic, big dark brown cloak over the right arm), 2026-12-26, stone-60s-b
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-63-wip.jpg` (drawings, all sides, walk, sprint five times, slide, high kick, close, and the tunic without the cloak). White light, start colours, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneSideCloak (shoulder, chest, back, side; cord and wooden ring) | Torso | 972 | #463c38 |
| StoneSideCloakArmR (**right arm only**) | Right Arm | 688 | #463c38 |
| StoneSideCloakHang (**with bones**, front and back in one part) | Torso | 644 | #463c38 |
| StoneRoundTunic (body to y -.50, neck band) | Torso | 1,656 | #9a7a48 |
| StoneRoundTunicFront, StoneRoundTunicBack (**with bones**) | Torso | 416 each | #9a7a48 |
| shared: MistWaistWrap #5f3944, LongGlove**L** #303136, SandGatherHip, SandGatherLegShortR/L #989286, SandShinWrapR/L #463c38, MistCuffSandalR/L #303136, SandFootR/L skin | | 342, 598, 440, 492, 216, 388, 271 | |

**Own parts 4,792; whole look 8,906; one new 1024 sheet v63; 3 panels, 30 bones.** No stand-ins. Free on the sheet (2048 numbers): x 1700 to 2048, y 1790 to 2048.
**Sides, as the worn drawing:** cloak right, glove and bare shoulder left, ring at the left of the neck. Right arm bare under the cloak. Drawn: `leaf3_shirt` #9a7a48, `leaf43_pants` #989286. Painted, not dyed: ring, cord, light stitches.

**Files** (`world-art/clothing/src/`): `stone_63hd.py`; for 63, 64 and 65 together, always with the number: `build_t63.ps1 -Nr 63 [-Paint] [-NoBuild] [-Fbx] -Looks t63,t63z,t63c` (call with `&`), `sim_t63.py`, `dry_t63.py`, `looks63.py`, `look_t63.py`, `pic_t63.py`, `skirt_fbx63.py`, `gen63.py`. In `models/` (this PC only): `hq_v63.glb`, `hq_v63_<panel>.fbx` and `.glb`, `hq_v63_*_1k.png`; `stone63_parts.json`, `stone63_bones.json`.

## How the cloak works
- One shape and one painting, three parts. Down to y -.50 it is still on the torso, with the side under the arm closed too; the arm has its own part with the closed round shoulder of Stone 20, hem just under the hand (y -1.05), inner side closed with lining.
- From y -.50 to the knee (-1.95) it moves: front, outside and back of the right leg are one skin. It meets the still part in one line, same points and normals: no step, also when it swings.
- **New for the cloth script, but nothing has to be changed in it: `Sides` on the torso** (until now only on a leg). Column 1 = front, column 2 = back.

## Moving panels
Bones unrotated, + about X = forward, -Z = front. All rows at the same heights, so tunic and cloak move together.

| Row | Y | Tunic Z front / back | Cloak Z front / back |
|---|---|---|---|
| hold, r1 | -.50 | -/+.5810 | -/+.6950 (hold: x .68, z 0) |
| r2 | -.86 | -/+.6198 | -/+.7440 |
| r3 | -1.22 | -/+.6539 | -/+.7933 |
| hem, no bone | tunic -1.58, cloak -1.95 | | |

- **Columns:** tunic +.50, 0, -.50 (`SMF_`, `SMB_`, 11 bones each); cloak x .70 front, .66 back (`SC_`, 8 bones). `<pre>_root` (part centre, no weights) > `_hold` > `_c1_r1` > ..
- **Part centre and size:** tunic front .0001, -1.0400, -.5084; 2.371 x 1.080 x .417; back -.0007, -1.0400, .5084; 2.368 x 1.080 x .417; cloak .8425, -1.2423, .0050; 1.085 x 1.485 x 1.891.
- **Entries for `ClothMotion.Garments`** (shared file not changed). The `Margin` values keep the tunic under the cloak:
  `StoneRoundTunicFront = { Bones = "SMF_c%d_r%d", Side = -1, Rows = 3, Follow = 1, Edge = 0.15, Margin = 0.13 },`
  `StoneRoundTunicBack = { Bones = "SMB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95, Edge = 0.15, Margin = 0.13 },`
  `StoneSideCloakHang = { Bones = "SC_c%d_r%d", Sides = { -1, 1 }, Rows = 3, Follow = 1, Edge = 0, Margin = 0.27, Tail = 0.73 },`
- **Dry test with the real cloth script** (`dry_t63.py 63`, own copy), deepest point in a bare leg below the hinge zone: **0** in stand, walk, sprint, stop, slide, high kick, jump, thrown, sitting and our own walk, sprint, stop, jump; .04 sweep, .08 side kick, .17 our kick (cloak, 1% of its points).

## Room for accessories (not mine: headband)
- Neck: tunic band radius .68, top y 1.10; cord round the left side of the neck, radius .69, y 1.10; ring at x -.41, y .90, about .19 in front of the body.
- Hip: only the left side is free, over the sash; below y -.50 is moving cloth. Nothing fits on the right hip or the back under the cloak.
- **Weapon in the right hand:** the cloak covers the hand to .05 under it, .3 in front; a long weapon sticks out of it.

## Ids (nothing changed)
| Id | What |
|---|---|
| new, over, e.g. `sidecloak.stone` | the three cloak parts, own #463c38 |
| new, top, e.g. `roundtunic.stone` | the three tunic parts, own #9a7a48 |
| sash, glove (left only), trousers, shin wraps, sandals | shared set |

## Other than the drawing
- Cloak in two steps: over the arm it ends under the hand, over the leg at the knee (an R6 arm swings as a whole).
- Its front edge is slightly hollow instead of straight. Tunic split at both sides, as on the garment drawing.
- Ring dull wood, not brass.

## Small faults
- Sprint: the arm's shoulder makes a point on the chest and back, as Stone 20 and Leaf 42.
- High kick with the right leg: the thigh comes through the still cloak at the hinge, .3.
- Slide: a tiny bit of tunic shows through the lifted cloak. High kick: tunic front folds up over the leg.
- Without the cloak: a faint paler strip on the tunic just under the neck.
- Shared parts, not changed: thin skin line along the corners of the glove; line across the trousers at the hip.

## Checked and not checked
- Checked: the views in the picture; glb and fbx read back (places within .0001, no turn, at most 4 bones per point, none on the root); dry test.
- Not checked: Studio, game light, other dyes, arm straight up or to the side, tunic without sash, other tops and trousers under the cloak, hair on the cloak, weapon, small body.

## Left for Studio
1. Upload `hq_v63.glb`, the three panels as FBX (count 11, 11 and 8 bones), the four `_1k` maps.
2. `gen63.py 63 slots`, Kit (6 parts), the three cloth entries.
3. Ids and look above, backups first.
4. Hide rules: cloak as HalfCape / StoneCape; StoneSideCloakArmR hides sleeves and wraps on the **right** arm only; cloak parts always together, never with another cape or long coat; tunic as StoneWrapTunic, panels always with it.
5. Look first: `Sides` on the torso (does front and back move?), then sprint and slide once.
