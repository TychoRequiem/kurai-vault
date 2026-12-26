# Stone set 13 in main: village plans, cloth fix, Stone 19, 20, 21, 2026-12-26 (helper stone-set13)
**In main, saved as v1414 (before: v1408). Not published, no play test.** Tag in the scripts: KuraiStoneSet13. Picture: `progress/clothing/set-13.jpg` (made by `src/pic_set13.py`).

## 1. Village plans: done
- `KuraiNPC.MistPlan` (41,343 characters, from Mist) and `SandPlan` (39,539, from Sand) are in main, the same character for character, compile and run. Nothing in main loads them (looked through all scripts). Old copies: `MistPlan_plans_2026-12-26`, `SandPlan_plans_2026-12-26`.

## 2. Cloth fix: in main
- `KuraiWardrobeNet.ClothMotion` was the same as `ClothMotion_main_2026-12-26.luau`; now the version on disk. Backup `KuraiClothMotionModule_clothkick_2026-12-26`.
- **Sweep, .5, floor flat and 1.2 studs nearer (as a step):** Leaf 44 and Sand 7 hang down in front. With the old script and the near floor the front stood up over the belly: so the near floor was the cause.
- **Sweep, .35, seen from behind:** the BACK panel still stands out flat, and on a step up to the shoulders (Leaf 44; Sand 7 less). Same as before the fix.
- **High kick .3, .45, .55:** the cloth goes up with the leg, as the note said; no crumpling. **Slide, Mist 16:** the front lies on the belly and thigh, calm.
- **Walk and sprint:** every bone in the same place as before (0.0000), on flat ground. Sand 7 in a sprint with a floor 1.2 nearer: .12 different at most.
## 3. Stone 19, 20, 21
| Look (Stone), all three for everyone, no rank | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `flak_fit` "Toggle Jacket" (19), was Fitted Flak from chunin | onesleeve, shortgather dark, fit, boundcuff, longglovel, band_ties night, acc_hip_ringcoil, acc_legs_togglepouch | 9,058 | **8** |
| `ridge` "Hooded Cape" (20), was Ridge Coat | nightsleeve, shortgather, ridge, waistwrap, boundcuff loam, band_ties night, acc_neck_ringcloth, acc_hip_netflask, acc_legs_ropesack | **12,728** (without accessories about 10,900) | 7 |
| `redclay` "One-Shoulder Robe" (21), was Red Clay | highneck, shortgather tan, tie, lacebelt, boundcuff night, halfglove, band_ties night, acc_hair_bonepin, acc_hands_stonebangle, acc_legs_hornpouch | 9,306 | 7 |

- **New look, id and colour ids kept:** `fit.stone` (no rank, no gender), `ridge.stone` (cape + tunic, the dye is for the cape), `ridgeshort.stone` (tunic alone), `tie.stone` (robe with its sleeve; high neck and belt are items of their own), `onesleeve.stone`.
- **New .stone:** `longglovel`, `shortgather`, `boundcuff` (the dye is for the shin wrap, sandal always black), `nightsleeve`, `waistwrap`, `highneck`, `lacebelt`, `halfglove`. **New for everyone:** `acc_hands_plategloves` (not worn in a look: the work glove takes off the long glove that 19 has in the drawing), `acc_neck_ringcloth`, `acc_hair_bonepin`, `acc_hands_stonebangle`, `acc_hip_ringcoil`, `acc_hip_netflask`, `acc_legs_ropesack`, `acc_legs_hornpouch`. Dyes mustard, burlap; `night` on `band_ties.stone`.
- Old and new catalogue compared: 547 to 563 ids; no id, colour id or look gone; no old hide rule changed (the part RidgeCoat is in no item any more, still in the Kit); 195 looks the same. Four other Stone looks get the new sleeve and a bare left arm (patrol, runner, flak_light, boulder_slate): looked at once.
- **One line in `KuraiClothing.Wardrobe` (Promote), my addition:** a woman of Stone who becomes chunin now gets the Flak Vest; without it she would have got the Toggle Jacket.
- **Side effect:** ridge and redclay are start looks for men too now, so NPCs may get other clothes; women of chunin rank have one flak look less.

## Colours of Stone, measured at clock 8.3 (dye > seen in the game; drawing)
| What | Dye | Was | Seen | Drawing |
|---|---|---|---|---|
| Maroon | **#5f4246** | #5f3944 (wine of Sand, too red) | #6b3634 to #6d3a3b | #623e3e to #6e4342 |
| Brown jacket | **#5c5751** | #574b46 (went red brown) | #554339 | #594b40 |
| Trousers of 19 | **#413f3e** | #3f3a39 | #3c302d | #403734 |
| Brown trousers, sleeves, wraps of 20 | **#46403c** | #463c38 | #3a2c28 | #463730 |
| Leather belt of 21 | **#4e4640** | #463c38 | not measured after the last change | #483b32 |
| Mustard | **#93845f** | #9a7a48 (orange, #ab7131) | #a47c42 to #c79c52, hue 36 to 38 | #967b54, hue 35 |
| Tan | **#999580** | #989286 (pinkish) | #967d5a | #977e62 |
| Linen | **#bfbdb7** | #b5ad98 (yellow) | #b4a08c | #c1b3a7 |
| Black | #303136 | the same | #2c272a | #393534 |

Accessories, nothing repainted: stone bangle seen as #756a69 (grey; looks a little blue beside the skin), iron ring light grey, bone cream, clay flask red brown; sack in burlap #6a6353. **Bronze is only in sets 14 and later: not measured.**

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v19 | 103091552309966; StoneThighFront 94881392412815, Back 82886421479444 | 100463986292473, 128459391082914, 119942050333202, 132017627607518 |
| v20 | 80411566959139; StoneWrapTunicFront 138781292649940, Back 72918986462730 | 117628009862214, 79724199821401, 109543642058727, 126641937052240 |
| v21 | 121923022397203; StoneOneRobeFrontR 102092182291286, L 81555933819987, Back 93602160033554 | 114284647659899, 132170863127485, 91825710672507, 91593592041502 |
| su (acc upper, all but the laced guard) | 126476866390199 | 98912139073003, 82757092451303, 102913198707528, 71841196840508 |
| sw (acc waist, all seventeen) | 131623460129680 | 133587294574900, 71184073298803, 71428108433636, 125286072271351 |

Drawn: stone19_shirt **128327586208290** (126289440889129 not used: its neck hole sat 32 pixels beside the middle, put right in `stone_19hd.py`). 25 new Kit parts, no old one replaced; bones 10, 10, 11, 11, 8, 8, 11, unrotated. `Bare` estimated: jacket .1, tunic .2, robe .2, cape 0, high neck .5.

## Moving cloth and hide rules
- Seven lines in `ClothMotion.Garments`, on disk and in main the same; not added to `dry-test/garments.js`, dry test not run again.
- Catalog block "KuraiStoneSet13", last one. Jacket: every belt off, Ring Coil and Toggle Pouch stay. Cape: off what lies on neck, shoulders and back, not the Ring Neckcloth. Tunic as the High-Collar Robe, robe as the Open Robe but keeps the Laced Belt. Bone Pin stays with headbands, off with hats, hoods and head cloths. Bangle off under long sleeves.

## Undo
Backups `KuraiCombatOld.<Name>_stoneset13_2026-12-26`: KuraiClothingCatalog, KuraiClothingWardrobe, KuraiClothFar (switched off: switch on), KuraiClothMotionModule (= with cloth-kick, without Stone); KuraiClothingWear not changed. Put them back and remove the Kit parts of sets v19, v20, v21, su, sw. Or main v1408.

## Checked
Each look front, side, back, sprint at two moments from the front and one from behind, slide; next to Leaf 43 and Sand 48. Motion check, 312 moments each: 6 to 7 points in every clip, low on the legs, as sets 9 to 12 (open side of the sandal). All 3,947 scripts compile. Test folder gone, clock 8.3, view and ShowDevelopmentGui back, SaveInStudio true, TravelServer on, PlaceRole Menu.

## Small faults
- Slide: the front of tunic and robe stands up at the belly, trousers show (as Mist).
- 21, sprint: a small tip of the tan trousers comes through the robe at the right hip. With a high ponytail the Bone Pin is half hidden.
- 20 is over the 11,200 triangles; 19 has eight sheets.
- Sprint: flat tops of the sleeves catch the light as a paler patch (as before).
- Sack and flask of 20 are small on the back.

**Not checked:** play test, clothing screen, hide rules by eye, mixes, other dyes, high kick and sweep of 19 to 21, small body, far version, men's and women's bodies both.

## Next import (22, 23, 24)
1. **Name clash:** the Kit already has a `StoneNecklace` (item `acc_neck_stone`). `KuraiClothTool_Add` would replace it: give the bead necklace of 23 another name first, also in the glb.
2. Uploaded already: su, sw. In the Kit still to come: RivetShoulderL, BronzeRingL, WoodCase, BlanketRoll, WoodCanteen, PlaitBelt and the rest. The laced guard has its own glb. `hq_stoneshared` is not uploaded (24, 60 to 62, 64 need it).
3. Use the dyes of the table above, not those of OUTFIT-BRIEF.
4. Black high-neck top for 24: `highneck.stone`.