# Set 12 in main: Mist 57, 58, 59 with accessories, 2026-12-26 (helper, tag KuraiMistSet12)
**In main's Edit. Not saved by me, not published, no play test.** Pictures: `progress/clothing/set-12.jpg`, all twelve of Mist `mist-village.jpg`, 59 with rain cape and Woven Hat `mist-59-rain.jpg`.

| Look (Mist), all three new | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `funneltop` "Funnel Collar" (57) | stripesleeve, straightshort, funneltop, knotsash, stripecuff, band_ties, acc_back_togglesatchel, acc_hip_lunchbox | 10,528 | 5 |
| `splitcoat` "Split Coat" (58, group Flak: from chunin, because of the vest) | splitcoat, gathered, waistvest, plainsash, boundcuff, neck band inkblue, acc_hands_work inkblue, acc_back_lacquertube | 10,578 | 6 |
| `boatfolk` "Crossed Jacket" (59, townsperson) | boatjacket, rolled, boatsash, strawthong, acc_hair_linenband | 7,784 (with rain cape 8,664) | 3 |

- **New .mist:** `funneltop` (over), `knotsash` (belt), `straightshort` (legs); `waistvest` (over, Need Chunin, in `Catalog.FlakParts`), `splitcoat` (**top**), `plainsash` (belt); `rolled` (legs).
- **New for every village:** `boatjacket` (top), `boatsash` (belt), `strawthong` (feet), `acc_arms_strawcape`, `acc_hair_linenband`, `acc_hip_bailscoop`, `acc_hip_cloakroll`, `acc_hip_lunchbox`, `acc_back_lacquertube`, `acc_back_togglesatchel`. New dyes for accessories: squall #424b5c, fjord #2c4a5a, haze #6f8198.
- **A `top` may carry parts with bones:** nothing had to be changed. Dressing treats every slot the same, and the cloth script finds panels by the attribute `Part`, not by slot.
- **59 wears only the Linen Band:** the straw cape hides half of the jacket and is a second eye-catcher beside the sash. Registered, not worn: rain cape, scoop (59), rolled cloak (58).
- Old and new catalogue compared: 530 to 547 ids; no id, colour, rank or look gone or changed, 199 old looks show the same parts, no old hide rule changed, no part hidden in the three new ones.
- **Side effect:** Mist has three more looks, so NPCs may wear them.

## Colours, seen at clock 8.3
- Top of 57 **#7a91b0** (#6f8198 was right in hue but darker and greyer than drawn). Vest of 58 **#667488** (#5f6a7e went violet, #667c8d teal).
- 59: jacket **#4c5a72** (#3f4a66 looked the same as Leaf navy #3c4766, compared side by side), sash **#b4bfcd**, trousers **#677587** (#a2acba and #758296 were seen as nearly the same grey); straps of the sandals as the jacket.
- Right as they were: teal #2c4a5a, trousers #363f50, black sash #2b3444, stripes #636f84, all accessories, straw and wood. No painted sheet changed.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v57 | 139092857160798; FunnelTopFront 111768816273465, Back 130053625065599 | 106989753012629, 90003074132430, 80921965823672, 80768127131570 |
| v58 | 83150630408480; SplitCoatFront 73025717611786, Back 117081127765474 | 120496205083138, 114997756959909, 114780975541150, 108004768121732 |
| v59 | 86781145637990; BoatJacketFront 136141351241648, Back 76436365587747, BoatSashEnds 83551416920384 | 139647268236675, 112975335555497, 126321876211773, 140506030030576 |
| mc (accessories) | 133554269262318 | 135463769129572, 137671646659944, 115199297842055, 81852861856644 |

Drawn: mist58_shirt 91338694255091, mist59_shirt 90836680751839, mist59_pants 130792699343943. 36 new Kit parts, no old one replaced. Bones 8, 8, 14, 14, 8, 8, 8, unrotated.
**By hand:** `Bare` FunnelTop .1, WaistVest .1, SplitCoat .3, BoatJacket .2 (estimates). `HeadbandNeck.Under` + ` SplitCoat:Coat` (the ring made for 18 fits between the two collars). **`DoubleSided` off on FunnelTop and BoatJacket:** with it on, the inside of the collar showed as a dark patch under its edge at the back. Do the same with other collars that show this.

## Moving cloth
Seven lines in `ClothMotion.Garments`, on disk and in main (40,990 characters); all three also in `dry-test/garments.js`. Dry test: 0 in the leg in stand, walk, sprint, slide, jump; high kick .03 (57, 59); sweep .06 to .11; leg straight out to the side .14 (57), .19 (58), .26 (59).

## Hide rules (block "KuraiMistSet12", last one in the Catalog)
- Funnel top as the high vest of 16, also neck headband and scarves; only the Knotted Sash and the Toggle Satchel go over it.
- Split coat and crossed jacket are shirts: over-pieces that take off the work top of 56 take them off (the waist vest leaves the split coat). They take off skirts and aprons. A skirt that is also sold as a belt piece takes off their tails only.
- Waist vest as the vest of 43. Sashes as the rope sash. Sash ends off under long coats, tunics and skirts.
- Sleeves of the split coat as those of 18, Work Gloves stay. Short sleeves of the jacket take off shoulder plates and long gloves.
- Rain cape as the half cape, takes off everything on the back and all scarves; off with puffed sleeves and high collars. Linen Band as the Stick Cloth, but stays under the Woven Hat.
- Scroll tube as the bamboo one, Rolled Cloak may stay. Satchel as the older one, Lunch Box and scoop may stay.

## Undo
Backups `KuraiCombatOld.<Name>_mistset12_2026-12-26`: KuraiClothingCatalog, KuraiClothMotionModule, KuraiClothFar (switched off: switch on); also KuraiClothingWear and KuraiClothingWardrobe (not changed). Put the first three back, set `HeadbandNeck.Under` to `DuneCowl DuskTop HighRobe:In TideCoat:Coat HighVest:In`, remove the Kit parts of sets v57, v58, v59, mc. If the scripts were edited later, take out only what is marked KuraiMistSet12.

## Checked
Each look front, side, back and from exactly behind (no hairlines); sprint from the front and from behind and above, slide. Every accessory once on a figure, standing. Neck headband between the two collars: the plate is free. Motion check, 312 moments each: 59 **0**; 57 and 58 6 to 7 points in every clip, low on the legs, the same numbers as sets 9 to 11 (open side of the sandal).

## Small faults
- Slide: the front panels bunch at the belly, trousers show beside them (all three).
- Sprint: the flat top of the sleeves of 58 and 59 catches the light as a paler patch, as in set 11.
- 57: long hair (12) sticks through the collar at the back and sides, spiky hair (3) a little.
- 58: the cord of the scroll tube crosses the closing between the toggles; on the back it sinks partly into the vest.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, other dyes, coat without vest, jacket without sash, rolled trousers in boots, rain cape in movement, small body, far version, high kick and sweep by eye, next to Leaf 2 and 43.