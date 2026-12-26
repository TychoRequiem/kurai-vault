# Set 11 in main: Mist 54, 55, 56 with accessories, 2026-12-26 (helper, tag KuraiMistSet11)
**In main's Edit. Not saved by me, not published, no play test.** Pictures: `progress/clothing/set-11.jpg`, the mask in the hood `mist-54-mask.jpg`.

| Look (Mist), all three new | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `tiejacket` "Hooded Jacket" (54) | highneck, gathered, tiejacket, panelwrap, cordcuff, longwrap, tiehood | 10,814 | 4 |
| `halfskirt` "Half Skirt" (55) | bare slate, halfskirt, slatetop, waistwrap, boundcuff, longglove, head band inkblue, acc_arms_ironlayers, acc_legs_togglepouch | 8,816 | **7** |
| `townsfolk` "Long Apron" (56, townsperson) | crosstop, kneegathered, longbib, plainboot, acc_head_headscarf frost, acc_back_fishtray, acc_legs_stripetowel | 9,382 | 4 |

- **New .mist:** `tiejacket`, `tiehood` (head), `highneck`, `panelwrap`, `longwrap`; `slatetop`, `halfskirt` (legs, with its trousers); `crosstop`, `kneegathered`. The high neck of 54 is `highneck.mist`: `closeneck.mist` was taken by 18.
- **New for every village:** `longbib` (belt), `plainboot` (feet), `acc_arms_ironlayers` (plates and strap), `acc_legs_ironshin`, `acc_legs_stripetowel`, `acc_face_plainmask`, `acc_hip_capsulebelt`, `acc_hands_splints`, `acc_back_fishtray`. New colours: `slate` on `bare.mist`, `frost` on the Linen Headscarf.
- Everything for everyone, no rank. Registered, not worn: mask, whistle, capsule belt, splint bracers (54), shin guards (55), purse = Drawstring Bag (56).
- Old and new catalogue compared: 512 to 530 ids; no id, colour or look gone or changed, 196 old looks show the same parts, no part hidden in the three new ones.
- **Side effect:** Mist has three more looks, so NPCs that pick a look may wear them.

## Colours, seen at clock 8.3
- Jacket, hood, panels #2c4a5a; high neck **#5b5f69** (#586276 went violet on the drawn shirt). Half skirt #6f8198: right, calmer than the linen. Work top #5b6b80, apron #2c3d50, trousers of 56 #586276: right.
- Boots **#39373a** (#463c38 went red brown in the sun).
- **Iron cannot be dyed (the dye is for the leather), so painted again** in `mist_acc11.py`: #40536e, an eighth metal instead of a quarter. #59626f was beige. Also on shin guards and splints.
- **Wood of the mask** painted #9c7f58 (#ad9f87 was cream).
- **Dark wrap, bands and edges of 54** painted bluer in `mist_54hd.py`: DARK #1a2d50, TRIM and CORD #0a1b38. `asdye()` comes out brown in the game: use these values for painted #363f50 and #2b3444.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v54 | 90084570626509; WrapPanelR 81160215715042, L 76873624938580, Back 129408212427566 | **125319447721906**, 75093100827030, 73943685265624, 93002148965823 |
| v55 | 90391824993791; HalfSkirtFront 92692287692734, Back 119687073428642 | 124243228547513, 113183705572560, 123772892675023, 87353964901692 |
| v56 | 118880492060629; LongBibSkirt 113101519143890 | 118328544145899, 117418006061237, 87603706855005, 128986626203511 |
| ma (accessories) | 77613592308309 | **104206740799481, 115960132553233, 107351279761629, 123187132811562** |

Drawn: mist54_shirt 99130786485713, mist56_shirt 109415088326009. Not used any more: 113369477455780 (colour of v54); 132767477854163, 123541243711458, 118254117514142, 84489691046630 (ma). 33 new Kit parts (with SandGatherLegR/L from ss), no old one replaced. Bones 8, 8, 11, 10, 10, 14, unrotated.
**By hand:** `Bare` TieJacket .25 (brings the whistle to the jacket: gap about .015), SlateTop .4 (estimates). TieHood `HidesHair`.

## Moving cloth
Six lines in `ClothMotion.Garments`, on disk and in main (40,201 characters); all three also in `dry-test/garments.js`. Dry test: 0 in the leg in stand, walk, sprint, slide, high kick; leg straight out to the side .30 (54), .35 (55), .20 (56); sweep .06 to .09; our kick .03 (55).

## Hide rules (block "KuraiMistSet11", last one in the Catalog)
- Tied Jacket as the Toggle Jacket of 13; its neck stays. Hood as NightHood: eared masks take it off, hawk and wooden mask not. Hip-panel wrap as the skirt of 14; Capsule Belt goes over it.
- High-Neck Top as the turtleneck of 17; Crossed Straps and the plates stay.
- Half skirt: every other skirt, apron, tunic, vest and long coat takes it off, its trousers stay. It takes off gear on the right thigh.
- Long Apron as the Leather Apron of 53. Work top as the Split Shirt. Puffed sleeves take off shoulder plates. Boots take off shin guards.
- Plates as those of Sand 52; the strap goes off where the Crossed Straps do, the plates can then be worn without it. Towel off with every belt except the two aprons. Tray off with capes and coats, takes off straps.

## Undo
Backups `KuraiCombatOld.<Name>_mistset11_2026-12-26`: KuraiClothingCatalog, KuraiClothMotionModule, KuraiClothFar (switched off: switch on); also KuraiClothingWear and KuraiClothingWardrobe (not changed). Put the first three back and remove the Kit parts of sets v54, v55, v56, ma and SandGatherLegR/L. If the scripts were edited later, take out only what is marked KuraiMistSet11.

## Checked
Each look front, side, back and from exactly behind (no hairlines); sprint from the front and from behind and above, slide. Every accessory once on a figure, standing (not the purse). Motion check, 312 moments each: 56 **0**; 54 and 55 6 to 7 points in every clip, the same places low on the legs as sets 9 and 10 (open side of the sandal); 55 also 4 points on the bare shoulder between plate and strap, meant to show. 54 and 56 have 4 and 2 "flat" points at the top of the chest: the V of the neck.

## Small faults
- 55 and 56, sprint: the flat top of the plate and of the puffed sleeve catches the sun and stands out as a pale patch. That is light, not paint. In the middle of each one tiny light speck (a hole of .02, as the Rain Coat had).
- 55, sprint: the front of the half skirt ends in a point beside the leg. Slides: the panels bunch at the hip, trousers show.
- 54: the wrap is a little bluer than the trousers.
- 55: seven sheets is a lot.
- `kneegathered` is made for the boot; trousers with a longer leg (`longgathered`) do not fit in Soft Leather Boots, no rule for that.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, other dyes, hood with hawk or fox mask, purse on 56, small body, far version, high kick and sweep by eye, next to Leaf 2 and 43.

## Next import (57, 58, 59)
1. Painted undyed colours: do not trust `asdye()`; take the bluer values above. Undyed iron: #40536e, metal .12.
2. Test figure: the tool does not hide hair under hoods and scarves; make it without hair.
3. Stage: StageS5 with own folder and spot, helper code in the notes of set 10.