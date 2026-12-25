# Shoulder, arm and head accessories of Sand 8, 9, 10, 49, 52, 53 (helper, sand-acc-upper), 2026-12-25
**Seven items modelled offline, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/sand-acc-upper-wip.jpg`.

| Draft | Item | Id (proposal) | Slot | Kit parts | Triangles | Dye in the picture |
|---|---|---|---|---|---|---|
| 52 | Layered Plates | `acc_arms_layerplates` | Shoulders | LayerPlatesR/L | 434 + 434 | #989286 |
| 49 | Twin Plates | `acc_arms_twinplates` | Shoulders | TwinPlatesR/L | 298 + 298 | #989286 |
| 9 | Round Caps | `acc_arms_roundcaps` | Shoulders | RoundCapR/L | 246 + 246 | #aaa598 |
| 8 | Laced Guard (right) | `acc_hands_laceguard` | Hands | LaceGuardR | 352 | #574b46 |
| 10 | Desert Cloth | `band_desert.<village>` with plate; plain one without | Headband | DesertCloth, DesertPlate | 566 + 80 | #d0cfcb |
| 9 | Nape Cloth | `acc_hair_napecloth` | Hair | NapeCloth | 264 | #bfbdb7 |
| 53 | Linen Cap | `acc_head_linencap` | Head | LinenCap | 288 | #d0cfcb |

- **Sheet:** one new one, `hq_sand_acc_upper_*` (1024 in the game), used to y 1462 of 2048.
- **Files:** `world-art/clothing/src/sand_acc_upper.py`, `build_sau.ps1 [-Paint] [-NoBuild] [-Looks '52','09',..]` (names in quotes), `look_sau.py`, `look_sau_make.py`, `pic_sau.py`, `gen_sau.py` (part list); `models/hq_sand_acc_upper.glb`, `sand_acc_upper_parts.json` (centres, sizes).
- **Dyes:** leather and linen take the dye. Always the same: band and knot #463c38, cord #7d6a55, rivets and plate #8c8f8a. #574b46 came out orange in the game on the sandals of 7: try #463c38 first for the guard.
- **Shoulders:** fixed to the ARM, like the plates of Leaf 43; they end at arm x -.42 (world 1.08), so beside the torso. With a raised arm they turn down and outward, away from the head. Lowest distance .085 to .13 off the arm: fits sleeves up to about .07.
- **Twin Plates are an item of their own:** other lower edge, cords. Same paintings.
- **Head cloth:** plate is a separate part, middle at head y .40, front at z -.73. It is for the head cloth only, not the present headband.
- **Not moving:** the hanging part of both head cloths is stiff. Desert Cloth ends at head y -.60 behind, -.25 at the sides; Nape Cloth at -.91.

## Hair under the cap: no
Measured on the 14 hairstyles of 23 December (`world-art/hair/models`): at the height of the cap's edge (head y .4) hair reaches .72 to .99 from the middle, a high ponytail 1.47; the top lies between y .65 and 1.16. The cap is .70 wide. A cap over all that hair would float round a bald head. The scripts can only hide all hair or none (`HidesHair`). So it takes the hair off, like the present hats. Another way needs script work: a wider second cap for short hair. Not made.

## Reused
- **50:** Linen Headscarf of 44 (HeadScarf) in wine #664548: tried on 50, fits, good enough. New dye.
- **12:** Work Gloves of 47 in #463c38: tried on 12, fit below the wide sleeves. Without the finger rings and fingertips of the drawing.
- **Headbands:** the present ones. For 9 the old model `Headband` stood in, put at y .40 by me.

## Hide rules (proposal, not tested)
- Three shoulder items: as LamedPauldron (NightCape both, HalfCape and CapeArmL the left one). Off under ToggleVest (10, has its own flaps) and TownVest (50).
- LaceGuardR: hides BracerR, PlateGuardR, ArmGuardR, NightGloveR, StripeWrapR, CordWrapR, WorkGloveR. Wide sleeves (DuneSleeve, TownDressSleeve, sleeves of 12) hide it.
- DesertCloth: `HidesHair`; rules as HeadCloth. LinenCap: `HidesHair`; rules as HeadScarf (takes off everything on the forehead and in the hair). Full masks and hoods take both off, with the plate.
- NapeCloth: NO HidesHair. Off with every hood, hat, head cloth, half and night cape, shawl, DuneCowl.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_sau.py`. No ThinScale or ThinShift.
2. DesertCloth as on Kit part HeadCloth: Part = Headband, Band = Wrap. DesertPlate: attachment Symbol_Plate at the front of the plate, size as HeadCloth. Check that Wear finds it on a second part; if not, join the two parts.
3. Catalog lines and rules above; new dyes #989286, #aaa598, #d0cfcb, #664548 if they are not there yet. KuraiClothFar: shoulders, guard and Nape Cloth SMALL; cloth and cap stay, as the hats.
4. Looks: 8 laceguard; 9 roundcaps + napecloth + headband; 10 desert cloth; 12 work gloves; 49 twinplates; 50 headscarf; 52 layerplates; 53 linencap.
5. Look once at each: standing, sprint, raised arm.

## Other than drawn
- 52: on R6 the plates start at the arm, not halfway the shoulder. 49: cords short, end at the edge of the top instead of on it.
- 9: caps less round; Nape Cloth about a third shorter, narrower at the top, its upper edge goes into the hair under the knot.
- 8: laced in front, no buckles, lower and straighter than drawn. 10: cloth shorter, no hair at the temples. 53: no hair, no ear flaps (they are only in the accessory drawing).

## Small faults
- Raised arm: tips of the cords of the Twin Plates stick out under the shoulder.
- Nape Cloth stands well off the neck, to stay clear of a ponytail; with short or no hair a gap shows. The tail of a low ponytail comes out below it.
- Laced Guard: a thin light line in the slit above the lacing, from close by.
- Sprint: the hem of the Desert Cloth comes very close to the back flaps of 10. Linen Cap: a small gap round the head from below.
- Nape Cloth and Linen Cap are under the 350 triangles asked for: they are that simple.

**Seen (Blender, light and poses are estimates):** each on its own outfit and on one other: front, side, back, sprint (head tipped back 20 degrees), raised arms (one sideways 150, one forward 165) for shoulders and guard. On the other outfit only from the front and back at an angle, sprint and raised arms. Three rounds.
**Not checked:** Studio, real animations, slide and kick, real headbands, real head shape and face, hide rules, other dyes, small body, far version, other hair than long loose and low ponytail.