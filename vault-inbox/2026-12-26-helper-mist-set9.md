# Set 9 in main: Mist 13, 14, 15 with accessories, 2026-12-26 (helper, tag KuraiMistSet9)
**In main's Edit. Not saved by me, not published, no play test.** Picture: `progress/clothing/set-9.jpg`.

| Look (Mist) | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `tide` "Toggle Jacket" (13), was Tide | darktop, gathered, tie, waistwrap, pinarm, pincuff, acc_hip_caneflask, acc_legs_togglepouch, head band inkblue | 9,160 | 5 |
| `fog` "Kimono Jacket" (14), was Fog Coat | undertop, tightshort, fog, boundcuff, band_cord (plate on the waist cord), acc_hip_drawbag | 8,306 | 5 |
| `flak_fit` "Diagonal Tunic" (15), was Fitted Flak, chunin | stripesleeve, mottled, fit, darkcuff, acc_hands_work and head band inkblue, acc_legs_thighcase, acc_back_canetube | 9,050 | **7** |

- **New look, id and colour ids kept, for everyone:** `tie.mist`, `fog.mist`, `fogshort.mist` (the same without the skirt), `fogskirt.mist` (skirt of 14 with its waist band), `fit.mist` (still from chunin).
- **New .mist:** `darktop`, `gathered`, `waistwrap`, `pinarm` "Pinstriped Arms", `pincuff` (13); `undertop`, `tightshort`, `boundcuff` (14); `stripesleeve`, `mottled`, `darkcuff` (15).
- **New for everyone:** `acc_legs_togglepouch`, `acc_hip_caneflask`, `acc_hip_drawbag`, `acc_back_bandscroll`, `acc_hip_wraproll`, `acc_back_canetube`, `acc_hair_stickcloth`, `acc_legs_thighcase`; headbands `band_ties.<village>` "Tied Band", `band_cord.<village>` "Waist Cord". New colours: `inkblue` on Work Gloves and `band_head.mist`, `tide` #4b5d76 on the Neckerchief.
- Old and new catalogue compared: 461 to 496 ids; no id, colour id or look gone, no part hides its own piece, only these three looks changed. Two skirts at once: tried every belt piece with the four garments; none with fog, fogshort (only its own fogskirt) and fit. With `tie` a skirt can be worn, one.
- **Side effect:** tide and fog were for women only. Now men too, so Mist student and genin NPCs may get other clothes than before (as with set 7).

## Colours, seen at clock 8.3 (changed from the measured list, for set 10 and 11)
On the finished sheets the greys still came out reddish. Used: black-dark **#2b3444** (was #2d313c), skirt grey **#5c687c** (#666a7c), trousers of 13 **#363f50** (#2f3340), tunic **#424b5c** (#44485a), stripes **#636f84** (#6a6e82), mottled **#7b8496** (#757a8c). Right as they were: slate #4b5d76, teal #2c4a5a, linen #c6c9cf.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v13 | 105402329135546 | 72021817916196, 81853393920566, 91267657199633, 89200258246014 |
| v14 | 109158766169300; TealWrap **127149257766822**; FogWrapFront 83291044489752, Back 140153435402873 | 104789303526638, 134127429029339, 135575171817868, 78722087936816 |
| v15 | 102401267056893; DiagTunicFront 73411643878065, Back 137901937816298 | 107505042736745, 92129199776300, 81233961557686, 77984436940888 |
| ms (Mist shared, all parts) | 101257170629730 | 109021043673707, 98431563679236, 85808162845710, 83843314382992 |
| mw (acc waist, all eleven) | 87431572683304 | 104032128541808, 109939508526242, 98152879397356, 98774521116690 |
| mu (acc upper, all six) | 120143038334732 | 89143312545662, 105412854358901, 108251918516205, 91252543021985 |

Drawn: mist14_pants 94166024952660; the rest are ids already in use. 40 new Kit parts, no old one replaced. Bones: 14, 14, 11, 11, none missing.
**By hand:** `Bare` PegJacket .1, DiagTunic .1, TealWrap .3 (estimates). TiedBand and WaistCord: `Part` = Headband, `Band` = Tied / Cord, attachment Symbol_Plate.
**Fixed in the model of 14:** the halves of the back met with a hairline; from straight behind, where the camera stands, the linen shirt showed as a white line. They overlap now (`src/mist_14hd.py`, `tealwrap`).

## Moving cloth
Four lines in `ClothMotion.Garments`, on disk and in main (39,185 characters, the same). Dry test: 0 in the leg in stand, walk, sprint, slide, high kick; leg straight out to the side .31 (14), .07 (15); sweep .08 (14).

## Hide rules
- Toggle Jacket: as the Cord Jacket, but the Neckerchief stays. Belts and waist wraps go over it.
- Kimono Jacket: takes off every other belt and skirt; sleeves as the Open Robe. The Waist Cord stays on it.
- Diagonal Tunic: as the Split Dress of Sand 7; the Thigh Case stays.
- Toggle Pouch: off with what hangs at the same place (back pouches, bag, bandage roll). Banded Scroll and Scroll Tube take off the flask. Bandage Roll: off with every belt. Stick Cloth: off with every headband on the forehead and every hat.

## Undo
Backups `KuraiCombatOld.<Name>_mistset9_2026-12-26`: KuraiClothingCatalog, KuraiClothMotionModule, KuraiClothFar (switched off: switch on); also KuraiClothingWear and KuraiClothingWardrobe (not changed). Put the first three back and remove the Kit parts of sets v13, v14, v15, ms, mw, mu. FogCoat, FogSkirt, TieTunic, FitVest are still in the Kit. If the scripts were edited later, take out only what is marked KuraiMistSet9.

## Checked
Each look front, side, back; sprint from the front and from behind and above, slide. Motion check, 312 moments each: **not 0:** 6 to 8 points in every clip. Looked up where they are (13 and 14): all in the open side of the new sandal, where the foot is meant to show, and one in the V of the neck of 14. No holes in the clothes.

## Small faults
- **15, sprint from the front: the flat top of the striped sleeve is a pale, blurred block** (`MistStripeSleeve`, top cap). Colour is off there: should be darker, about a quarter, or striped. Not seen from behind. Not repainted, as agreed; 16 wears it too.
- 14: a thin light upright line in the middle of the skirt in front, above the slit; from very close a dotted hairline in the front of the jacket just above the band. In a slide the front skirt bunches up at the belly.
- 15: in a slide the front panel stands up before the belly. The case of the Thigh Case is brown, drawn black. Seven sheets is a lot.
- Pinstripes of 13 are faint from a normal distance.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, other dyes, scarf, Tied Band, Stick Cloth, Banded Scroll and Bandage Roll on a figure, small body, far version, high kick, sweep, next to Leaf 2 and 43.

## Next import (16, 17, 18, 54)
1. **Uploaded already:** ms, mw, mu. Still to put in the Kit: MistStripeShin, MistCordShin, MistMottleLegShort; HipGourd, ToggleCoil, PaperUmbrella (dye #4b5d76), ReedMat, MediCase; CrossStraps. Centres: `mistshared_parts.json`, `gen_maw.py`, `gen_mau.py`. **NoseCloth not from mu:** a corrected one comes as `hq_mist_nosecloth`.
2. Ids to add: `cuffsandal`, `stripecuff`, `cordcuff` (.mist), short mottled trousers of 17. Slots of all shared and accessory parts are in `slots.json`.
3. Hide block "KuraiMistSet9: the accessories of 13 to 15" in the Catalog: add the new hip and back pieces beside CaneFlask and CaneTube.
4. Look at a figure from exactly behind (x 0): a hairline between two halves shows only there.
5. Test stage: StageS5 with own folder and spot; the hairs used: 12 (bob), 27 (ponytail).
