# Waist, back, leg and carried accessories of Stone 19 to 24 and 60 to 65 (helper, stone-acc-waist), 2026-12-26
**Seventeen items modelled offline, five reused, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/stone-acc-waist-wip.jpg`.

## Per outfit
| Outfit | Drawn | What it becomes | Dye in the picture |
|---|---|---|---|
| 19 | hard pouch with toggle | reused: Toggle Pouch (Mist 13), over the belt of the Ring Coil | #463c38 |
| 19 | rope coil with ring | **new** Ring Coil, with its own belt | belt #463c38 |
| 20 | sack on a rope; netted flask | **new** Rope Sack, Net Flask | sack #574b46 |
| 21 | pouch with horn toggle | **new** Horn Pouch | #463c38 |
| 22 | wooden scroll case | **new** Wooden Scroll Case | #463c38 (ends, loops) |
| 23 | tan blanket roll; round canteen | **new** Blanket Roll, Wooden Canteen | blanket #989286 |
| 24 | plaited rope belt | **new** Plaited Belt | none |
| 24 | backpack frame with bundle | reused: Frame Pack (Leaf 46, FramePack + FrameStraps) | #574b46, straps #463c38 |
| 60 | belt with two pouches; round shield | **new** Pouch Belt, Round Shield | belt #463c38 |
| 61 | leather hip flaps | **new** Hip Flaps | #463c38 |
| 61 | gourd | reused: Hip Gourd (Mist 17) | none |
| 62 | wicker back basket | **new** Wicker Basket | straps #5f3944 |
| 62, 65 | cloth pouch | reused: Drawstring Bag (Mist 14) | #574b46 |
| 63 | walking staff; blanket roll | **new** Walking Staff, Hip Roll (the Rolled Cloak of Mist 58 fits, but its cords are painted blue) | roll #574b46 |
| 63 | bronze ring on a loop | already on the cloak (see stone-acc-upper) | |
| 64 | lacquered scroll box; bamboo map case | **new** Scroll Box, Map Case (the Bamboo Scroll Tube of Mist 15 would run its cord over the pegs of the jacket) | cord #5f3944; strap and cap #303136 |
| 65 | tool belt with mallet | **new** Mallet Belt | #463c38 |

## New (all on the Torso; + z = behind, + x = wearer's right)
| Item | Id (proposal) | Slot | Kit part | Triangles | y from / to | z from / to |
|---|---|---|---|---|---|---|
| Ring Coil | `acc_hip_ringcoil` | Hips | RingCoil | 818 | -.68 / -.05 | -.65 / .91 |
| Rope Sack | `acc_legs_ropesack` | Leg gear | RopeSack | 568 | -.50 / -.03 | .57 / 1.02 |
| Net Flask | `acc_hip_netflask` | Hips | NetFlask | 604 | -.49 / -.03 | .57 / 1.00 |
| Horn Pouch | `acc_legs_hornpouch` | Leg gear | HornPouch | 406 | -.39 / .09 | .56 / .88 |
| Wooden Scroll Case | `acc_back_woodcase` | Back | WoodCase | 752 | -.50 / .04 | .55 / .94 |
| Blanket Roll | `acc_back_blanketroll` | Back | BlanketRoll | 900 | -.25 / 1.13 | -.70 / 1.11 |
| Wooden Canteen | `acc_hip_woodcanteen` | Hips | WoodCanteen | 560 | -.47 / -.02 | .56 / .79 |
| Plaited Belt | `acc_hip_plaitbelt` | Hips | PlaitBelt | 564 | -.43 / -.11 | -.81 / .70 |
| Pouch Belt | `acc_hip_pouchbelt` | Hips | PouchBelt | 752 | -.54 / -.12 | -.90 / .67 |
| Round Shield | `acc_back_roundshield` | Back | RoundShield | 432 | -.33 / 1.13 | -.69 / .77 |
| Hip Flaps | `acc_legs_hipflaps` | Leg gear | HipFlaps | 716 | -1.37 / -.27 | -.69 / .64, x to 1.32 |
| Wicker Basket | `acc_back_wickerbasket` | Back | WickerBasket | 800 | -.23 / 1.13 | -.69 / 1.33 |
| Walking Staff | `acc_back_walkstaff` | Back | WalkStaff | 406 | -.08 / 2.16 | -.68 / .87 |
| Hip Roll | `acc_hip_hiproll` | Hips | HipRoll | 650 | -.50 / -.01 | .55 / 1.01 |
| Scroll Box | `acc_hip_scrollbox` | Hips | ScrollBox | 292 | -.48 / -.01 | .56 / .96 |
| Map Case | `acc_back_mapcase` | Back | MapCase | 720 | -.26 / 1.13 | -.68 / .91 |
| Mallet Belt | `acc_legs_malletbelt` | Leg gear | MalletBelt | 778 | -.49 / .07 | -.91 / .72 |

- **One item per slot,** chosen so that everything of one outfit can be worn together.
- **Straps:** Round Shield, Walking Staff and Map Case hang on one strap over the left shoulder (x -.775), because closures or the cloak are on the right. Blanket Roll and Wicker Basket have two straps, outside the collar.
- **Moving cloth:** everything stays above -.50 where cloth moves under it. Ring Coil goes to -.68: there the jacket of 19 covers the hinge.
- **Hip Flaps** are fixed to the torso at the side: they hang straight while a leg swings. They could become moving cloth later.
- **Sheet:** one new one, `hq_stone_acc_waist_*` (1024 in the game), used to y 1824 of 2048. Leather, sack, blanket, basket straps and the cord of the box take the dye; rope, wood, bamboo, clay, iron and dark straps are painted.
- **Files** (`world-art/clothing/src/`): `acc_stone_acc_waist.py`, `build_stw.ps1 [-Paint] [-NoBuild] [-Looks 19,23_big ..]` (call with `&`), `look_stw_make.py`, `look_stw.py`, `pic_stw.py`, `gen_stw.py`, `clear_stw.py` (how far the clothes of all twelve stand off the body). In `models/`: `hq_stone_acc_waist.glb` and maps (this PC only), `stone_acc_waist_parts.json`.

## Hide rules (proposal, from positions; not tested in the game)
- **At the back on the right** (RopeSack, HornPouch): off with TogglePouch, DrawBag, BackPouch, HipPouch, PegPouches, WrapRoll, ReedMat, WoodCase, ScrollBox and each other.
- **At the back on the left** (RingCoil, NetFlask, WoodCanteen, HipRoll): off with CaneFlask, HipGourd, ToggleCoil, CloakRoll, BandScroll, WoodCase and each other.
- **Own belt** (RingCoil, PlaitBelt, PouchBelt, HipFlaps, MalletBelt): off with other accessory belts and with each other. PouchBelt and MalletBelt also off with front pouches (MediCase, TwinPouches, ToolBelt).
- **All Back items:** hidden by capes, open coats and other packs, as FlatScroll. Only WalkStaff is made for the cloak of 63. WickerBasket and BlanketRoll also off with long hair.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_stw.py`; add the seventeen to `slots.json` as `Acc`. No ThinScale or ThinShift.
2. Catalog: `gear` for hips, back, legs; Turn = 180 except for PlaitBelt, PouchBelt, MalletBelt; rules above. KuraiClothFar: all SMALL, perhaps not the shield and the basket.
3. Put them in the looks as in the first table. Look once: standing, sprint, slide, kick.

## Other than drawn
- 20: the sack is much smaller, because it has to fit between the cape and the moving tunic. 22: the case lies across the sash; no strap over the chest (pegs right, shoulder guard left).
- 23: the roll got two shoulder straps. 24: a flap pack on a frame instead of the bare bundle. 61: flaps at the sides instead of in front, where a leg would go through them.
- 63: the staff is carried on the back instead of in the hand, so weapons and jutsu keep the hand free. It is 3.2 long.

## Small faults
- **61:** standing, the arms hide the flaps except for the tips; they show in a sprint and slide.
- **65:** the iron ring hardly stands out from the dark belt. **24:** the ring in the plaited belt is small.
- **62:** the basket stands .8 out behind and its inside is only modelled halfway down. **63:** the staff strap runs close to the cord of the cloak.
- 24: the back of the plaited belt goes .02 into the frame. 65 and 61: the cords of bag and gourd go into the shirt or guard above the belt.
- Rope and bamboo are rather light in this white light: look at them first in the game light.

**Seen (Blender, white preview light):** each on its own outfit: front, side, back, sprint from the front and behind, slide from the front, close from four sides. The first item was checked on 19 before the rest was made. Three rounds.
**Not checked:** Studio, game light, high kick, hide rules, mixes with other outfits, other dyes, hair, far version, and these together with the pieces of stone-acc-upper (strap of 23 beside the necklace, case of 22 under the shoulder guard).