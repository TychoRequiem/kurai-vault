# Stone 21, garments (one-shoulder maroon robe, black high-neck top, laced leather belt), 2026-12-26, stone-21
**Ready offline: modelled, painted, posed. Nothing uploaded, Studio not opened.** Picture: `progress/clothing/stone-21-wip.jpg` (drawing, front, back, both sides, walk, sprint five times, slide, high kick, close views, the top alone). White preview light, start colours of `OUTFIT-BRIEF.md`, not tuned.

| Part | Limb | Triangles | Dye |
|---|---|---|---|
| StoneHighNeck (sleeveless top, whole, can be worn alone) | Torso | 1,000 | #303136 |
| StoneOneRobe (right shoulder, chest, back, waist to the hinge, stitched band) | Torso | 1,136 | #5f3944 |
| StoneOneRobeFrontR, StoneOneRobeFrontL (**with bones**) | Torso | 264 each | #5f3944 |
| StoneOneRobeBack (**with bones**) | Torso | 492 | #5f3944 |
| StoneOneSleeveR (**right arm only**, there is no L) | Right Arm | 546 | #5f3944 |
| StoneLaceBelt (belt, cord painted, not dyed) | Torso | 956 | #463c38 |
| reused: SandGatherHip, SandGatherLegShort tan #989286; SandShinWrap, MistCuffSandal, HalfGlove #303136; SandFoot skin | | 3,678 | |

**Own parts 4,658; whole look 8,336; one new 1024 sheet v21; 3 panels, 27 bones.** Free on the sheet (2048 numbers): everything under y 1800, and x 840 up from y 1510. Drawn underneath: existing `leaf3_shirt` #303136, `leaf43_pants` tan.

**Files** (`world-art/clothing/src/`): `stone_21hd.py` (shape, paint, `SPEC` of the bones), `sim_t21.py` (panels posed with the sums of the cloth script), `skirt_fbx21.py`, `gen21.py` (part list; `slots` adds the slots), `looks21.py`, `look_t21.py`, `pic_t21.py`, `build_t21.ps1 [-Paint] [-NoBuild] [-Fbx] -Looks t21,t21z,t21a,t21s` (call with `&`). In `models/` (this PC only): `hq_v21.glb` (still parts), `hq_v21_stoneonerobefrontr / _frontl / _back` `.fbx` and `.glb`, `hq_v21_*_1k.png`, `stone21_parts.json`, `stone21_bones.json`.

## How it is built
- **The band is one ribbon** of 41 columns, laid on the robe from belt to belt over the shoulder, .215 wide. The robe ends under it, so the edge has no seam between chest, shoulder and back.
- The robe is closed at the right side under the arm, the sleeve has a closed top: nothing opened there in walk, sprint, slide and kick. The left shoulder and side are the black top.
- The robe is whole under the belt, so the belt can be a separate item.

## Moving panels, "two fronts, one back" (as Sand 12, shorter)
Hinge y -.40, just under the belt; hem y -1.54. Torso space, + about X = forward, bones unrotated. The fronts lie over the back in the middle of the side (.2 overlap).

| Part | Prefix | Columns x | Rows y (r1, r2, r3) | Z of the rows | Tail |
|---|---|---|---|---|---|
| StoneOneRobeFrontR | ORR | c1 +.90, c2 +.28 | -.40, -.78, -1.16 | -.5750, -.6279, -.6723 | .38 |
| StoneOneRobeFrontL | ORL | c1 -.28, c2 -.90 | same | same | .38 |
| StoneOneRobeBack | ORB | c1 +.62, c2 0, c3 -.62 | same | +.5690, +.6099, +.6552 | .38 |

- `ORR_root` (part centre, no weights) > `ORR_hold` > `ORR_c1_r1` > `r2` > `r3`. Bones 8, 8, 11. Hold: x +.59 / -.59 / 0, at the height and depth of r1.
- Centre / size: FrontR .6655, -.9700, -.3284 / 1.315 x 1.14 x .857; FrontL -.6698, -.9700, -.3284 / 1.324 x 1.14 x .857; Back 0, -.9700, .3175 / 2.543 x 1.14 x .835.
- **Entries for `ClothMotion.Garments`** (not added, shared file):
  `StoneOneRobeFrontR = { Bones = "ORR_c%d_r%d", Side = -1, Columns = 2, Rows = 3, Follow = 1 }`, `StoneOneRobeFrontL` the same with ORL, `StoneOneRobeBack = { Bones = "ORB_c%d_r%d", Side = 1, Rows = 3, Follow = 1, Air = 0.95 }`.
- Panels against a **bare** leg, sums copied from the script (version of 25 Dec): walk, sprint, slide, both sides: free by .026 or more. High kick: .165 deep at the still top edge of the front.

## Ids (nothing changed; Catalog copy of 25 December, compare with main first)
| Id | What | |
|---|---|---|
| `tie.stone` (over) | was Side-Tie Tunic, becomes "One-Shoulder Robe": StoneOneRobe, the three panels, StoneOneSleeveR, own #5f3944 | **new look, id stays** |
| `highneck.stone` (top) | "High-Neck Top": StoneHighNeck, `leaf3_shirt`, own #303136 | new |
| `lacebelt.stone` (belt) | "Laced Belt": StoneLaceBelt, own #463c38 | new |
| trousers (tan), shin wrap (dark), cuff sandal, half gloves #303136 | shared pieces, use the Stone ids the other helpers name | not mine |

- Colour ids of `tie.stone` that must stay: own, clay, slate, rust, peat. Only own is rendered.
- Look `redclay` "Red Clay" (starter) wears `tie$` in rust and changes by itself: proposal, keep the id and make it the whole of 21. `tie` was for women, without `Gender` it is for everyone. The part TieTunic is used by other villages: do not remove it.

## Accessories to make, and the room for them
- **Headband, hair pin:** nothing in the way. **Neck:** collar radius .634 at the top, y 1.26 behind and 1.20 in front; the band of the robe starts at .68 beside the neck, so no headband at the neck.
- **Pouch:** belt y +.05 to -.375, .094 off the body at the side, .122 to .142 in front, .132 behind. Everything below -.40 is moving cloth.
- **Stone bracelet:** left wrist is bare above y -.415 (top of the half glove). On the right the sleeve covers it to y -.55.

## Other than the drawing
- Belt in #463c38 instead of #574b46, which turns orange in the game. Cord ends shorter, so they lie on the belt and just under it, not on the moving cloth.
- Hem of the sleeve straight, not slanted; wrist and glove as short as R6 allows. Hem of the robe at the middle of the thigh, less trouser shows than drawn.
- A seam down the middle of the back below the belt, as on the other robes. Trousers have a middle seam in front (shared piece).

## Small faults
- **Slide:** a small patch of tan trousers comes through the raised front panel (trousers are thicker than the bare leg the sums use). High kick: the panel stands up beside the thigh and the hip shows.
- The outer side of the band stands up a little on top of the shoulder, seen from above; a tiny notch where it turns onto the back.
- From below behind, the bare arm shows inside the wide sleeve, as with the other wide sleeves.

## Not checked
Studio, game light, other dyes, the present cloth script itself (another helper is changing it), our own sweep, throw and punch, hair on collar and band, robe without the belt, mixes, small body. Leg and arm angles are the estimates of Sand 7.

## Left for Studio
1. Upload `hq_v21.glb`, the three panels as FBX (count 8, 8, 11 bones), the four `_1k` maps. Judge maroon and belt in our light first.
2. `gen21.py slots`, Kit (7 parts), the three cloth entries, `pack.ps1`.
3. Catalog and look as above, backups first.
4. Hide rules: robe as OpenRobe of 12, panels always with it; StoneOneSleeveR hides only sleeves on the **right** arm, never the half glove; StoneHighNeck hides Collar and HeadbandNeck; StoneLaceBelt as the wide sashes.
5. KuraiClothFar as Sand 12; one motion check, sprint, slide, kick.
