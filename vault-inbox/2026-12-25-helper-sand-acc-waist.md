# Waist accessories of Sand 7, 11, 48, 51 (helper, sand-acc-waist), 2026-12-25
**Six items modelled offline, nothing in Studio.** For everyone, no rank. Picture: `progress/clothing/sand-acc-waist-wip.jpg`.

| Draft | Item | Id (proposal) | Slot | Kit part | Triangles | y from / to | Off the body |
|---|---|---|---|---|---|---|---|
| 7 | Ring Belt | `ringbelt` | Belt | BroadBelt | 388 | -.42 / -.08 | .125, side .10 |
| 7 | Slant Belt | `acc_hip_slantbelt` | Hips | SlantBelt | 256 | -.605 / -.38 | .108, side .084 |
| 7 | Flat Scroll Case | `acc_back_flatscroll` | Back | FlatScroll | 608 | -.48 / -.07 | own strap .10; case to z .91 |
| 11 | Double Scroll Rolls | `acc_back_doubleroll` | Back | DoubleRoll | 668 | -.59 / -.09 | own strap .17 front, .14 back; rolls to z .92 |
| 48 | Toggle Belt | `togglebelt` | Belt | ToggleBelt | 460 | -.54 / -.20 | .098, side .084; toggle further out, x within .20 |
| 51 | Peg Pouches | `acc_hip_pegpouches` | Hips | PegPouches | 380 | -.61 / -.29 | from .112 to z .83, back only |

All stay above y -.63, clear of the moving panels.

- **Together:** 7 wears all three (Belt + Hips + Back). Ring Belt goes with Double Scroll Rolls, Toggle Belt with Peg Pouches. The strap of the scroll case disappears under the Ring Belt.
- **Sheet:** one new one, `hq_sand_acc_waist_*` (1024 in the game), a good part of the lower half is free.
- **Files:** `world-art/clothing/src/acc_sandwaist.py`, `build_saw.ps1 [-Paint] [-NoBuild] [-Looks ..]`, `look_saw.py`, `pic_saw.py`, `gen_saw.py`; model `models/hq_sand_acc_waist.glb`, sizes `models/sand_acc_waist_parts.json`.
- **Dyes:** leather takes the dye; cord, wood, iron, paper have their own colour. In the picture: belts #463c38, the rest #574b46. In the game #574b46 came out orange on the sandals of 7 (moving-cloth note), so start all with #463c38 and keep #574b46 as second; further night #303136, #64503e.
- **Reused:** none of the five could be a present item with a dye. Buckled Belt and Back Pouch have modern buckles; the Work Belt of 47 has a ring but is narrow, sits .15 off (too thick under the coat of 48) and brings leg pouches. For the other things in the accessory drawings, try first: 11 hat = Woven Hat, 11 blanket roll = Bedroll, 48 gourd = Gourd, 51 bottle = Canteen (by name, models not compared).

## Hide rules (proposal, by measured distances; not tested in the game)
- What hides `Belt` also hides BroadBelt and ToggleBelt.
- **SlantBelt** off with ToggleBelt, WorkBelt, TieBelt, PlateSash, ScoutBelt, BraidBelt and all sashes and waist wraps (same height).
- **FlatScroll and DoubleRoll** hide PegPouches, BackPouch, HipPouch, ToolRoll, HipScrolls. DoubleRoll also ScrollHolder, LineReel.
- **TravelCoat (48), OpenRobe (12):** hide all except ToggleBelt.
- **ShoulderDrape (11):** hides all except DoubleRoll. **LinenWrap (12):** hides all.
- **CordJacket (51):** hides BroadBelt, FlatScroll, DoubleRoll. **ToggleVest (10):** hides both belts, SlantBelt, FlatScroll, DoubleRoll (front pockets).
- HalfCape, NightCape, ShortCape: hide FlatScroll and DoubleRoll, as they do the Frame Pack.

## Left for Studio
1. Upload the glb and the four `_1k` maps; Kit with KuraiClothTool_Add, list from `python gen_saw.py` (it does not touch `slots.json`: add the six there). No ThinScale or ThinShift: all sizes are for the garments above as they are.
2. Catalog: `add{ Slot = "belt" }` for the two belts, `gear` for a_hip and a_back (Turn = 180 for the three at the back), the rules above. KuraiClothFar: all six SMALL.
3. Put them in the looks: 7 ringbelt + slantbelt + flatscroll; 11 doubleroll; 48 togglebelt; 51 pegpouches.
4. Look once: standing, sprint, slide, kick, on the own outfit and on a plain shirt.

## Other than drawn
- 7: ring with a leather end instead of the buckle; scroll case with cords and wooden pegs (as in the accessory drawing) instead of straps with snaps; slant belt much less steep, because it must stay above y -.62; small ring instead of its buckle.
- 11: strap is a thin one and shows in front across the drape (the drawing has no belt in front); it runs above the knot. Bow in the cord instead of hanging ends.
- 48: ring and toggle a little larger.
- 51: short strap between the pouches, over the tie belt, at the back only.

## Small faults
- On a plain shirt the belts stand about .1 off the body; from the side a small ledge.
- On the back of 7 the case covers most of the belt; belt and case are nearly one colour from far away.
- Peg Pouches have no strap in front: without a belt they hang on the waistband.
- Slant Belt is under the 350 triangles asked for: it is that simple.

**Seen (Blender, light of the game roughly copied):** each on its own outfit and on one other (three of 7 on a plain shirt; Double Scroll Rolls with Ring Belt on the dress of 7; Toggle Belt with Peg Pouches on the tunic of 48): front, side, back, sprint from the front and behind, close up. Nothing seen coming through. Two rounds of fixes.
**Not checked:** Studio, slide and high kick (raised panels of 7 may touch the Slant Belt), hide rules, Toggle Belt over the dress of 7, other dyes, long hair, far version.
