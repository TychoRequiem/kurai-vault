# Waist and back accessories of Mist 13 to 18 (helper, mist-acc-waist), 2026-12-26
**Eleven items modelled offline, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/mist-acc-waist-wip.jpg`.

| Draft | Item | Id (proposal) | Slot | Kit part | Triangles | y from / to | z from / to |
|---|---|---|---|---|---|---|---|
| 13, 16, 17 | Toggle Pouch | `acc_legs_togglepouch` | Leg gear | TogglePouch | 328 | -.59 / -.03 | .56 / .91 |
| 13 | Cane Flask | `acc_hip_caneflask` | Hips | CaneFlask | 524 | -.60 / -.03 | .57 / .94 |
| 14 | Drawstring Bag | `acc_hip_drawbag` | Hips | DrawBag | 612 | -.60 / .06 | .58 / 1.01 |
| 14 | Banded Scroll | `acc_back_bandscroll` | Back | BandScroll | 508 | -.44 / .06 | .58 / .99 |
| 15 | Bandage Roll | `acc_hip_wraproll` | Hips | WrapRoll | 612 | -.60 / -.28 | to .98; own cord round the waist .11 off |
| 15 | Bamboo Scroll Tube | `acc_back_canetube` | Back | CaneTube | 544 | -.38 / 1.12 | to .91; cord in front to -.74 |
| 16 | Rope Coil with toggle ("Toggle Coil") | `acc_hip_togglecoil` | Hips | ToggleCoil | 654 | -.61 / -.05 | to .98; own belt .165 off behind, .172 front |
| 17 | Hip Gourd | `acc_hip_hipgourd` | Hips | HipGourd | 576 | -.60 / -.03 | .57 / 1.01 |
| 18 | Paper Umbrella | `acc_back_paperumbrella` | Back | PaperUmbrella | 702 | -.48 / 1.18 | to 1.03; strap in front to -.71 |
| 18 | Reed Mat | `acc_hip_reedmat` | Hips | ReedMat | 516 | -.48 / .08 | .57 / 1.00 |
| 18 | Medicine Case | `acc_legs_medicase` | Leg gear | MediCase | 524 | -.49 / .09 | -.81 / -.57 (front, wearer's right) |

All above y -.63; those of 18 above -.50, because its coat hinges there.

- **Why Leg gear for the pouch and the case:** one item per slot. 13, 16, 17 have two things at the hip and 18 three behind and in front; so everything of one outfit can be worn together. Bead Pouch of 44 does the same. 15 has its thigh holster in Leg gear: no clash.
- **Together:** the pouch hangs with two loops over the wrap (13, 17) or over the belt of the Rope Coil (16). Umbrella and mat lie free of each other.
- **Sheet:** one new one, `hq_mist_acc_waist_*` (1024 in the game), used to about y 1800 of 2048.
- **Files:** `world-art/clothing/src/acc_mist_acc_waist.py`, `build_maw.ps1 [-Paint] [-NoBuild] [-Looks 13,18_big ..]`, `look_maw.py`, `pic_maw.py`, `gen_maw.py`, `clear_maw.py` (measures how far the clothes of 13 to 18 stand off); model `models/hq_mist_acc_waist.glb`, sizes `models/mist_acc_waist_parts.json`.
- **Dyes:** pouch and belt of the coil #463c38, further #574b46, #2d313c, #64503e. Bag teal #30505f, further #2d313c, #4c5b70, #c6c9cf. Band of the scroll #2d313c, further #30505f, #4a2338. Umbrella blue #435a86 (chosen here, bluer than the coat so it stands out), further #30505f, #74393f, #c6c9cf. Medicine case #3a322f, further #2d313c, #5f4b3f. Flask, gourd, bandage, tube, mat: no dye (`Fixed` white). Cord, wood, bamboo, paper and the strap of the umbrella are painted.

## Reused
**Nothing.** Checked by position in the model lists (Gourd and Bamboo Flask also in their pictures):
- Rope Hank (y -1.49 to -.54), Bamboo Flask (-1.37 to -.53), Drawstring Pouch (-1.53 to -.79, in front): hang below the hinge, in the moving cloth or the swinging leg.
- Gourd: 1.5 high, on the back with its own strap, would lie over the crossed straps of 17; 1,354 triangles.
- Umbrella: another shape, 1,108 triangles; the drawing asks for a new one as the eye-catcher.
- Peg Pouches of Sand 51: two small ones, other shape.

## Hide rules (proposal, by measured distances; not tested in the game)
- **TogglePouch** off with BackPouch, HipPouch, PegPouches, ToolRoll, HipScrolls, DrawBag, WrapRoll, ReedMat, FlatScroll, DoubleRoll (same place, back right).
- **BandScroll** hides CaneFlask, HipGourd, ToggleCoil, ReedMat. **PaperUmbrella** hides CaneFlask, HipGourd, ToggleCoil (handle). **ReedMat** hides nothing of its own outfit. **CaneTube** goes with everything at the hip, except things at the back left (CaneFlask, HipGourd, ToggleCoil).
- **ToggleCoil** (own belt) off with other belts and sashes (BroadBelt, ToggleBelt, WorkBelt, TideSash, KnotBand); over MistWaistWrap it fits by the numbers (.165 against .15). **WrapRoll** off with all belts, sashes and wraps (cord only .11 off).
- **MediCase** off with front pouches (TwinPouches, ToolBelt).
- Capes, open coats and other packs: hide all Back items and what hangs behind, as they do FlatScroll. Crossed straps of 17: not compared with the straps of CaneTube and PaperUmbrella; those are not worn together.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_maw.py` (does not touch `slots.json`: add the eleven there as `Acc`). No ThinScale or ThinShift.
2. Catalog: `gear` for a_hip, a_back, a_legs; Turn = 180 for all except the medicine case; the rules above. KuraiClothFar: all SMALL.
3. In the looks: 13 pouch + flask; 14 bag + scroll; 15 roll + tube; 16 pouch + coil; 17 pouch + gourd; 18 umbrella + mat + case.
4. Look once: standing, sprint, slide, kick. Look at the blue of the umbrella and the bamboo in the game light first.

## Other than drawn
- 13, 16, 17: one pouch for all three, two loops, wooden toggle lying flat (16 has a horn toggle in the drawing).
- 14: scroll lies across the back on the waist band instead of slanting.
- 15: bandage roll hangs from a thin cord round the waist, because the outfit has no belt.
- 16: the coil brings its own narrow belt, for the same reason.
- 18: umbrella with one pale ring in the paper and a leather strap across the chest; medicine case in three layers of dark matt wood instead of the smooth black box.

## Small faults
- **18, slide:** the raised front panel comes over the medicine case and hides it.
- Most of it hangs at the back; from the front only the straps of 15 and 18, the belt of 16 and the medicine case show.
- 16: the belt runs between the second and third toggle of the vest, close to both.
- On a plain shirt the things at the back stand about .17 off the body, and pouch, flask, gourd and bag have no belt of their own.
- The bare back of the pouch has no face (only visible from right beside it).
- Pouch 328 is under the 350 asked for, umbrella 702 just over 700.

**Seen (Blender, light of the game roughly copied, warmer than the game):** each on its own outfit: front, side, back, sprint from the front and behind, slide from the front, close up. The first item was checked on 13 before the rest was made. Three rounds. Nothing seen coming through, apart from the panel over the case. Outfits as they were on 26 December at 00:21 (14 and 18: models of 00:14).
**Not checked:** Studio, high kick, slide from behind, hide rules, mixes with other outfits, other dyes, long hair (ponytail of 14, hair over the umbrella), far version, the headbands and crossed straps of the other helper together with these.
