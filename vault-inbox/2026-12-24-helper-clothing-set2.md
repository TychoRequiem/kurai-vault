# Clothing, set 2 (helpers J and N), 2026-12-24: handover
**State: garments and accessories of Leaf 4, 5 and 6 are in main, saved v1215, not published, not play-tested.** After this: the owner approves each set of three, no Sand.

## The plan the accessories were made from (done, see the last part)
New file `world-art/clothing/src/acc_46.py`, one sheet `a46` (painted at 2048, 1024 in the game), at most 600 triangles each. Take `lathe` and `hose` (turned bodies, cords) from `villagegear.py`, the rest from `hd.py`; `SETS.clear()` after the import. Order from the main chat: strap, head cloth, holster of 5 first, then 6, then 4. Each its own item (a `gear(...)` line in the Catalog, names of 14 letters at most), shown apart.

| Draft | Item | Slot | Notes |
|---|---|---|---|
| 5 | Buckle Strap | a_arms | his left shoulder to his right hip, 3 buckles (`buckle` in leaf_5hd) |
| 5 | Head Cloth | band, every village | attributes Part = Headband, Band = Wrap, HidesHair = true and the attachment Symbol_Plate, as on the Kit part `BandCap` |
| 5 | Bound Holster | keep id acc_legs_thighkit and colour id linen, Kit part ThighKit | new HD model that fits over the wide trousers: their cloth stands .07 to .13 off the leg |
| 5 | Bedroll, Layered Shoulder, Rope Hank | a_back, a_arms, a_hip | |
| 6 | Scroll Carrier, Wooden Beads, Dark Glasses, Woven Hat, Ear Hoops | a_back, a_hands, a_eyes, a_head, a_eyes | arm band: the present Left Arm Band, already in the look |
| 4 | Satchel, Neck Warmer, Canteen, Plate Cuffs, Tag Necklace | a_back, a_neck, a_hip, a_hands, a_neck | headband exists |

- On the torso: model over a vest (front at z about -.735), attribute `ThinScale` about (1, 1, .80); at the hips `ThinOn = "Hip"`. See `KuraiWardrobeNet.Fit`. Head: about .63 each way, plate at y .419, eyes at y .045.
- Then the look `flak` in `OWN.Leaf` gets strap, head cloth and holster. Cargo pockets are parts of their own, hidden under thigh gear (`Catalog.Hides`).
- One small view of each outfit without accessories also still has to go into the pictures.

## Done
- **Set 1:** flat soles with tread, dark lining in the skirt, clean ends of sleeves and legs, the end of the side sash lies on the leg. The Wrap Sandals use the new soles, wraps and toes.
- **Leaf 4:** `cut.leaf`, `jacket.leaf` (no sleeves), `long.leaf` (cargo shorts), new `netlong.leaf`. **Leaf 5:** `flak.leaf`, `shirt.leaf`, `legs.leaf`, `guards.leaf`, `guard1.leaf`. **Leaf 6:** `layer.leaf` (long), `layershort.leaf`, new `ribbed`, `braid`, `strapped`, `forewrap` (all .leaf). All old ids and colour ids stay valid (checked by script).
- `draft()` in the Catalog replaces a piece with the same id. Belts are hidden under the jacket of 4 and the vest of 5: their hems cover them. The elite look keeps the steel guards.
- **Points of the main chat:** Leaf 5 square neck and flat pocket flaps: done. Leaf 6 darker, cooler green and no step at the hip: done. Leaf 6 white bits below the hem: smaller, two tiny tips of trim remain in the slide (from low behind) and the air move. Leaf 4 gold sliver at the thigh in the slide: smaller, not gone.

## Triangles without accessories, sheets, motion
| | Triangles | 1024 sheets | Memory (calculated, 4.2 MB a sheet) |
|---|---|---|---|
| Leaf 4 | 9,246 | h4, l4 | 8.4 MB |
| Leaf 5 | 10,780 | s5, l5, l4 (wraps, soles, toes) | 12.6 MB |
| Leaf 6 | 10,932 | c6, l5 (trousers, shafts, bandage), l4 (soles, toes) | 12.6 MB |

- Motion check, 312 moments each: Leaf 4 and 5 nothing open; Leaf 6 no skin, "flat" 22 points = the open front, as drawn. For 4 and 5 the script ran before the last shape changes (hem of 4, neck and pockets of 5); those I saw only in the eight poses.
- No leg through the coat of 6 in the eight poses.

## Undo (`ServerStorage.KuraiCombatOld`)
`KuraiClothingCatalog_leaf4hd_ / _leaf5_ / _leaf6_2026-12-24` = the state before each outfit; same names for `KuraiClothFar` and `KuraiClothingKit` (old parts).

## Ids in use
| Set | Model | Colour, normal, rough, metal |
|---|---|---|
| d1 | 118319157337367 | 103349024705662, 120911565550205, 119042220218983, 108024313723164 |
| d2 | 115468376689697 | as before |
| d3 | 131119377643765; sash 80314915009532 | 121970765550354, 106717813361278, 126286486454248, 95586983935402 |
| h4 | 86734595724393; jacket 87485059790515 | 110672239365832, 86331479080174, 134986033071841, 75712591559685 |
| l4 | 74267214283563 | 129507320127793, 104622461245536, 84023413564374, 89008264248253 |
| s5 | 70685582867473 | 129517427664034, 110950014363278, 100330945459171, 75471991035045 |
| l5 | 70572601776566 | 87533518060574, 104628579207281, 135827090580554, 111537143807641 |
| c6 | 138130678571165 | 134358577701609, 90196355435930, 117753648584826, 120113016073354 |

Shirt, trousers: leaf4 76980955517175, 129634169236826; leaf5 85161796291783, 103457594787307; leaf6 shirt 77853554132926. `KuraiCombatOld.ClothHDTest` may be deleted.

## Method for HD
1. `src/leaf_<n>hd.py` paints and models, tools in `hd.py` and `draft.py`. `src/hd.ps1 leaf_5hd.py -A "paint" -Small s5,l5 -Look look5h.json -Out d5h.jpg` builds, halves the maps and renders (with the lock); -A also takes cloth, top, low. `src/zz.py d5h.jpg 0,2` enlarges two views. In look5h.json the parts of Leaf 6 on l5 are not hidden yet.
2. `src/up.ps1 <new tag> <sets> t:<template>`, then in Studio `KuraiClothTool_Add` (`src/studio/add.luau`): `A.Images(tag, list)` uploads, `A.Add{...}` puts parts in the Kit (old part to the backup, attributes stay). Models through `open_cloud_invoke`, id by GET on the operation; `gen_add.py` prints the part list.
3. Catalog: one `draft("Leaf", n, {...})`, the look in `OWN` or `CUTS`, `Hides`, KuraiClothFar.
4. `KuraiClothTool_Stage`: `S.Make`, `S.Row`, `S.Sheet` (eight poses), `S.Turn(25, 0)` and `S.Turn(205, -30)`, `S.Load` before each picture, `S.Camera(true / false)`. `KuraiClothTool_Motion`: `M.Check(rig)`, about 30 s. `src/sheetpic.py` puts pictures together.
5. Kurai's light is warm: tints greyer and bluer than the drawing.

## Pitfalls
- Cloth on the leg that runs on from the body reads the body's painting at the same place, or the hip shows a step (`tail_` in leaf_6hd).
- `LongCoat`, `LongTail` and the skirt parts of Leaf 1 need `DoubleSided = false`, or the dark lining does not show. `A.Add` sets it to true: put it back after each replace.
- A hidden layer is a part of its own (`CoatLining`), or it shows under a short version.

## Not checked
Play test, walking in the game itself, clothing screen, character creation, townspeople, small bodies, the far version on screen, the short coat again after its lining became a separate part. Too modern to model as drawn: 42 bag with window, 43 metal glasses, 46 knitted hat and sweatbands, 47 safety gloves.

## Accessories 4 to 6 (helper Q, 2026-12-24, tag KuraiAcc46)
16 items, 19 parts, all for everyone. Pictures in `progress/clothing/`: `leaf-4-6-accessories.jpg`, `leaf-4-6.jpg`, `leaf-4-6-acc-motion.jpg`, `leaf-4.jpg` (old one: `leaf-4-old.jpg`). List with slots and triangles: `world-art/clothing/REDESIGN-MAP.md`.
- **Method:** `src/acc_46.py` (paint and model; places on the sheet depend on `SPEC` only), `look5a / look5b / lookA to D.json` for Blender, then `up.ps1` and `KuraiClothTool_Add`. `look.py` has `heady`: 0 = the head at the height of the game.
- **Ids:** model 119961053521847; Rope Hank 119883528456721, Layered Guard 75815997486855. Maps a46: 78839090450858, 76682300731894, 132550335471675, 118784697154088 (one 1024 sheet, 4.2 MB calculated).
- **New in the fit (`KuraiWardrobeNet.Fit`):** attribute `Bare` on 27 garments in the Kit, measured with rays: 0 = as thick as a flak vest, 1 = shirt only. It replaces the fixed .55 for coats, so ALL torso accessories now sit by the real thickness, the older ones too. Those I did not look at again.
- **Rules:** Satchel hides Rope Hank, Back Pouch, Tool Roll, Waist Pouch, Hip Scrolls; Woven Hat hides what the Straw Hat hides; Neck Warmer hides neck band and collar; masks hide Head Cloth and Dark Glasses; coat tails hide the holster as before.
- **Look "Wrap Vest" (`flak`, Leaf)** now wears Head Cloth (indigo), Buckle Strap and Bound Holster.
- **Undo:** `KuraiCombatOld`: `KuraiClothingCatalog_acc46_`, `KuraiWardrobeFit_acc46_`, `KuraiClothFar_acc46_`, `KuraiClothingKit_acc46_` (old holster), all 2026-12-24. The attribute `Bare` does nothing with the old Fit.
- **Looked at in Edit:** all 16 loose and worn; strap on 5 outfits (bare shirt, Leaf 3 to 6), holster on 4 (the long coat hides it), man and woman; eight poses: Leaf 5 front and back, Leaf 4 back, woman front, Leaf 6 back. By eye, `M.Check` not run (it measures bare skin, not accessories). Most items were seen on one or two outfits, not three.
- **Not checked:** Buckle Strap together with the Satchel (made to cross over it), play test, clothing screen, the far version on screen, other villages' vests with pockets (the strap probably runs under pockets and scroll tubes), hats and head cloth with real hair hidden (the test hair is not hidden by the tool).
- **Differs from the drawing:** Head Cloth hides all hair (drawn: hair under it at the neck); bandages in two bands as on the figure, not a full sleeve; the present Leaf headband and arm band were used for 4 and 6; Rope Hank hangs at the back of the hip, because in front the leg swings through it.
- **Pictures:** in the loose sheet the Layered Guard still has rivets standing off its edge, and the motion sheets of 4, 5 and the woman have the first, lighter steel; both changed afterwards.
- **Open:** lining of the short coat, gold sliver of 4, two light tips of 6 (step 4): not done.
