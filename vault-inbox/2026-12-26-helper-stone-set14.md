# Stone set 14 in main: Stone 22, 23, 24, 2026-12-26 (helper stone-set14)
**In main, saved as v1417 (undo: v1414; 1415 and 1416 were not saved by me). Not published, no play test.** Tag in the scripts: KuraiStoneSet14. Picture: `progress/clothing/set-14.jpg` (made by `src/pic_set14.py`).

| Look (Stone), for everyone, no rank | Worn | Triangles, all in (accessories) | Sheets |
|---|---|---|---|
| `loop` "Loop Jacket" (22), **new look** | onesleeve, shortgather night, flak, dropsash, longwrapl, boundcuff, band_ties night, acc_arms_rivetshoulder, acc_hands_laceguardl, acc_back_woodcase | 9,522 (1,666) | **9** |
| `jacket` "Open Long Vest" (23), was Short Jacket | longshirt, shortgather, jacket, waistwrap, boundcuff night, band_cloth maroon, acc_neck_stonebeads, acc_hands_work night, acc_back_blanketroll, acc_hip_woodcanteen | 10,800 (2,622) | 8 |
| `boulder` "Shoulder Wrap" (24), was Quilted Coat (men); start look | highneck, balloonlong, boulder, longcloth, opensandal, longwrap, band_neck night, acc_arms_bronzering, acc_hip_plaitbelt, acc_back_framepack bark | 10,630 (1,374) | **9** |

## Ids
- **New look, id and colour ids kept:** `flak.stone` = Loop Jacket (no rank); `jacket.stone` and `bouldershort.stone` = the Open Long Vest; `boulder.stone` = wrap with its sleeve. `cut.stone` not touched. `bouldershort.stone` has `Old = true`: the shop shows it only to who already has it (as cut.sand).
- **New .stone:** `flakvest` (the old Flak Vest, from chunin), `dropsash`, `longwrapl`, `longshirt`, `longcloth` (dye for the cloth, belt always leather), `balloonlong`, `opensandal`, `longwrap`. **New for everyone:** `acc_arms_rivetshoulder`, `acc_arms_bronzering`, `acc_hands_laceguardl`, `acc_neck_stonebeads`, `acc_back_woodcase`, `acc_back_blanketroll`, `acc_hip_woodcanteen`, `acc_hip_plaitbelt`. Colours added: maroon on `band_cloth.stone`, night on `acc_hands_work`, dye burlaptan.
- **The rank vest, my decision:** `Catalog.RankVest(village)` gives `flakvest.<village>` if it exists, else `flak.<village>`. Used by `Wardrobe.Promote`, by `Wardrobe.Clean` (a chunin who changes village keeps a rank vest) and by the five flak looks of Stone, which look as before. Tried for six villages, men and women: everybody gets a vest with rank Chunin.
- **Side effect:** a chunin of Stone who has `flak.stone` in saved clothes now wears the Loop Jacket and has to pick the Flak Vest once.
- Old and new catalogue compared: 563 to 579 ids; no id, colour id or look gone. One old hide rule taken out on purpose: the high-neck top no longer hides the neck band (`HeadbandNeck` now takes its Coat shape there and in the open vest: attribute `Under`). The part BoulderCoat is in no item any more, still in the Kit. `boulder_slate` is now "Slate Vest" with jacket.stone slate. The Whirlpool, which shares its looks with Stone, keeps its own.

## Colours, measured at clock 8.3 (dye > seen; drawing)
| What | Dye | Seen | Drawing |
|---|---|---|---|
| Mustard of 23 | **#857d62** (#93845f came out lighter: #b2894d) | #a18051 | #947851 |
| Tan cloth of 24 | **#878576** (#999580: #a68c68) | #967e60 | #927b60 |
| Bronze ring | painted, a dye does nothing | #866345 | #826946 |
| Leather belt of 24 | **#544b45** (#46403c: #33292b) | not measured after the last change | #3e322a |
| Blanket roll | #878576 | not measured after the last change (#999580: #a58a64) | #8e7557 |
| Brown jacket of 22, maroon, linen | as set 13 | #634c3d, #633131, #b29e8a | #5c4f43, #654241, - |
The mustard of 20 keeps #93845f: side by side both look the same.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v22 | 94086826664202; StoneDropFront 130805275024360, Back 80456227290973 | 71308046172409, 92029158674128, 117857137326619, 106909909104272 |
| v23 | 133737191615181; StoneOpenVestFront 90898973199371, Back 107637676888701 | 83846484757697, 118304957348954, 96019582216202, 75722472575411 |
| v24 | 132050409566909; StoneLongClothFront 114168412162060, Back 124076812040424 | 119552148808028, 84907235121015, 117780929487537, 100407721738532 |
| **st** (stoneshared) | 119343226271798 | 139973135329545, 72656833108639, 102587706782696, 88792102226249 |
| au (LaceGuardL) | 97915312222154 | as LaceGuardR |

Drawn: stone23_shirt 102077228655994. Trousers under 24: leaf43_pants (118881347112203) instead of leaf4_pants, whose blue showed under other wide legs. 22 new Kit parts, no old one replaced; bones 10, 10, 14, 14, 14, 14, unrotated. `Bare` estimated: jacket .1, vest .2, wrap .2, long shirt .5.
**Names:** the bead necklace is `PebbleNecklace` in the Kit (StoneNecklace and BeadNecklace were taken); in the uploaded model its mesh is still StoneNecklace. Six lines in `ClothMotion.Garments`, disk and main the same.

## Checked
Each look front, side, back, sprint at two moments and once from behind, slide, high kick; beside Stone 20 and Leaf 43; 24 also on a woman with long hair. Seven mixes once from the front (slate vest, two flak looks, long shirt alone, jacket without sash, vest over high neck, cape with drop sash). Motion check, 312 moments each: 23 as before (7 points low on the legs), 24 nothing, 22 the same plus the bare left arm that belongs there. All 3,947 scripts compile. Test folder gone, clock 8.3, view and ShowDevelopmentGui back, SaveInStudio true, TravelServer on, PlaceRole Menu.

## Small faults
- **24, high kick:** the front cloth stands up beside the raised leg up to the foot, dark lining in sight. Slide: front and back cloth stand out.
- 23, slide and high kick: the corner of the vest curls into a flap at the side; at the kick a tiny yellow tip shows above the shoe.
- 22: guard and shoulder plate hide most of the black bandage; 22 and 24 use nine sheets.
- 23: blanket roll and canteen are small on the back; the head cloth takes off all hair (as in Leaf 6).
- Sprint: flat tops of the sleeves catch the light as a paler patch (as before).

**Not checked:** play test, clothing screen, most hide rules by eye, other dyes, sweep, small body, far version, blanket roll with long hair.

## Next import (60, 61, 62)
1. **st is uploaded:** StoneBalloonLeg is in model 119343226271798, not in the Kit yet (centres -/+.0904, .4150, .0006). StoneBalloonLong is in.
2. su and sw as in the note of set 13. `StoneBeadsL` (64) is free, `StoneNecklace` is not.
3. `ways` and `OWN`: the table OWN.Stone is a copy since this set; put changes in `OWN.Stone.<look>` below the line with the Whirlpool.
4. `patch.py`, `sh.py` and the other working files: scratchpad `560354463193/scratchpad/st14`.

## Undo
Backups `KuraiCombatOld.<Name>_stoneset14_2026-12-26`: KuraiClothingCatalog, KuraiClothingWardrobe, KuraiClothFar (switched off: switch on), KuraiClothMotionModule; KuraiClothingWear not changed. Put them back, remove the 22 Kit parts (sets v22, v23, v24, st, and by name RivetShoulderL, BronzeRingL, PebbleNecklace, LaceGuardL, WoodCase, BlanketRoll, WoodCanteen, PlaitBelt) and take " StoneHighNeck:Coat StoneOpenVest:Coat" off `HeadbandNeck.Under`. Or main v1414.