# Clothing into main, then the last Cloud models, 2026-12-26 evening (helper clothing-import)
Owner: "can we start importing the clothing with a subagent? even if its not finished the current options can be in the game. then i want that subagent to continue making the remaining models after".

## State: done as far as the drawings go
| Step | State |
|---|---|
| **Stone 60 to 65, all Stone accessories** | in main, saved v1422; pictures `progress/clothing/set-15.jpg` (60, 61, 62), `set-16.jpg` (63, 64, 65) |
| **Cloud 25 to 30, 66 to 70, 18 new accessories** | **in main, saved v1427**; pictures `set-17.jpg` (25, 26, 27), `set-18.jpg` (28, 29, 30), `set-19.jpg` (66, 67, 68), `set-20.jpg` (69, 70) |
| Tester roles and pass rule (asked in between) | in main, saved v1424: KuraiAccess.Roles = the three waves, Staff, Founder; `missions/patch_pass.luau` run. Backups `KuraiAccess_waves_2026-12-26`, `AppearanceHandler_pass_2026-12-26` |
| **Waiting** | garments of 71 and accessories of 70 and 71: no drawing until the image credits are back (27 December, 01:00; prompts at the end of `prompts.txt`) |

Not published. No play test. Undo everything: main v1417 (but that also takes the roles and the pass rule away). The numbers in between are saves that Team Create makes when a place closes.
**Next for 71:** garment drawing, model, then one more block in `CloudSet`. 70 wears the Linen Headscarf and Face Cloth in black until its own are drawn.
**Both Studios open:** free memory drops to 1.0 GB while Leaf is in use, about 2.2 GB otherwise. Close main when it stays under 1.5.

## Cloud in main (tag KuraiCloudSet17)
| Look (Cloud, for everyone, no rank) | Outfit | Was |
|---|---|---|
| `flak_fit` Slant Vest | 25 | Fitted Flak, chunin, women |
| `summit` Crossover Top; `evening` the same in storm | 26 | Mountain Kimono; Evening |
| `jacket` Cropped Jacket | 27 | Short Jacket |
| `slopes` Straight Vest; `slopes_storm` | 28 | One Shoulder Vest; Storm Vest |
| `cut` Open Short Jacket | 29 | Half Wrap |
| `longcoat`, `hoodvest`, `tabard`, `townsfolk` (Tea House), `shellplates`, `nightcowl` | 30, 66, 67, 68, 69, 70 | new |

- **The Catalog is nearly full:** a script may have 200,000 characters in Studio, it has 193,035. So all of Cloud is in a module of its own, `KuraiClothing.Catalog.CloudSet` (pieces, accessories, rules, looks). **Put the next outfits in a module like that too.** The villages get the whole folder KuraiClothing, so it goes along.
- **Ids kept, new look:** fit, summit, tie, jacket, flak, slopes, cut (.cloud), with all colour ids. `tie` and `slopes` have `Old = true`: same garment as summit and flak, the shop shows them only to who has them. hakama, obi and summitsleeve stay as they were.
- **Rank vest:** `flakvest.cloud`, from chunin (as Stone). A chunin of Cloud with `flak.cloud` in saved clothes now wears the Straight Vest and has to pick the Flak Vest once.
- **Compared with before:** 609 to 667 pieces, no id, colour or look gone; the 185 looks of the other villages the same. Rules gone only for SummitKimono and SummitVest: no item uses those parts any more (still in the Kit).
- **Neck band under the tabard:** `HeadbandNeck.Under` + ` CloudTabard:In` at the end (the last match wins).
- **Dyes, clock 8.3 (seen; drawing):** white #d0cfcb (#c3b4b1; #c6bcb7) on the neutral Cloud sheets, on warm sheets #c6c9cf (sash, balloon trousers) and #c3c5ca (bandages); grey #96979a (#959aa3 went lavender, #929990 green); shirt and trousers grey #8a98a8; pleated grey #98a4ab; charcoal #444649; black #2b2b2e; wine #5f4246; straw #aba585. After the last change of the greys: looked at, not measured again.
- **Assets** (models | c, n, r, m). cloudshared 113075723764378, legs R 139037636337022, L 108864704809737 | 80544860503724, 86125310211694, 77451099289167, 102951940873691. v25 87409308373066 | 129144929392399, 116681025522410, 89318299457406, 123927342201615. v26 119015233499925, ends 104201651507362 | 136271164723415, 116194908733568, 97485287094112, 124754562892779. v27 72596597759093, front 83925630063757, back 113206361380559 | 96681741320081, 132330069906560, 131180302234135, 73253396787242. v28 99730564397185 | 101438824301478, 116264868339568, 99437992287868, 74646699580612. v29 131021006612023, front 109299413590883, back 85094073088258 | 126603337438472, 115868267060554, 119332295005184, 75021936271220. v30 117228228482633, front 134509843673766, back 130040590547617 | 105090783263627, 92552760198600, 122106171167486, 119780938950069. v66 128402264662036 | 80918206541705, 113950291333762, 86115647946214, 111337713985302. v67 103964210347436, front 114570084184957, back 125735823891875 | 120649128925270, 138094792205850, 117844719551465, 106604145510268. v68 88794114888098, front 106380445763122, back 100402098740703 | 137737755689148, 114474335225425, 91238588618959, 102027355192018. v70 71411328704532, front 97341043347729, back 101531697265085 | 112399362017242, 89352406094083, 107801086980864, 129261571567281. Accessories 87135334769780, bundle from 140427346027159 | 95856308960631, 112406677609586, 77546987834140, 117166736632018. Drawn: cloud26_shirt 74059704239549, cloud28_shirt 140011933300556, cloud29_shirt 78516947528006.
- **Backups:** `KuraiCombatOld.<Name>_cloudset17_2026-12-26` (KuraiClothingCatalog, KuraiClothFar switched off, KuraiClothMotionModule), first bundle in `KuraiKit_cloudset17_2026-12-26`. Undo: put them back, remove `Catalog.CloudSet`, the 77 Kit parts of sets cs, ca, v25 to v30, v66 to v68, v70, and ` CloudTabard:In`.
- **Looked at:** each front, side, back; sprint; walk from behind. **Not checked:** slide, kick, sweep, `motion_check`, play test, clothing screen, most hide rules by eye, mixes, other dyes, small body, far version; Hand Drum and Black Straw Hat never seen in the game light (not worn in a look). In the pictures the strips of 25 to 30 and the front views of 25, 26, 27, 30 and 66 are from before the last grey, and the walk strip of 67 shows the neck band before its repair.
- **Small faults:** one more part of bare arm shows between the shell plate and the chest in a sprint (69); the sling of the bundle (29) lies close to the jacket; coat and wide trousers of 30 move as four cloth parts on one person (44 bones).

## Cloud accessories (`src/cloud_acc.py`, one sheet, 72 to 560 triangles)
New: braidcuff, ironrings, shellplates (with strap), ringpendant, cordbow, cordpin, inkhat, lacquerflask, lacecincher, paperlantern, teapot, platebelt, writeboard, spintop, lacquerbottle, handdrum, teatray, bundlebag, creampack. Reused for what else was drawn: Tied Band, neck band, Toggle Pouch (night, cloudgrey), Work Gloves. In the shop already and close to the drawing, not worn in a look: Folding Fan, Lunch Box, Bells, Bamboo Flask, Lacquer Tube, Scroll Holder. The hand drum clashes with the rope of 28: shop only. Not made: wrapped hand mirror (67). Build: `build_cac.ps1 [-Paint] -Looks 25,69`.
## Stone in main (tag KuraiStoneSet15)
| Look (Stone, for everyone, no rank) | New pieces |
|---|---|
| `knottop` Knotted Top (60) | knottop, balloon |
| `laceguard` Laced Guard (61) | shorttee, laceguard, flatbelt |
| `townsfolk` Folk Tunic (62) | folktunic, tiesleeves, waistapron; colour loam on `strawthong` |
| `sidecloak` Side Cloak (63) | sidecloak, roundtunic |
| `elder` Peg Jacket (64) | pegjacket, oddsleeves (the dark left sleeve keeps its colour), elderclothes |
| `craftsfolk` Stonecutter (65) | workshirt, cutterapron, laceboot |

- **New accessories:** cordwhistle, ironforearm, stonebeads, fieldhat (not worn in a look), dustcloth, pouchbelt, hiproll, scrollbox, roundshield, wickerbasket, walkstaff, mapcase, hipflaps, malletbelt. Colours added: mustard on the headscarf, loam and burlap on the drawstring bag.
- **Rules:** loose sleeves (PlainSleeve) take off half, long and night gloves, Work Gloves stay; Dust Cloth off with stand collars; the neck band lies inside the collar of the Peg Jacket (`HeadbandNeck.Under`, + `StonePegJacket:In`). Compared with before: 579 to 609 pieces, no id, colour or rule gone, 203 of 203 old looks the same.
- **Dyes, measured at clock 8.3:** mustard trousers #7f7966 (#93845f was #b38642, drawing #987d54), tunics of 62 and 63 #8a806a (seen #937048, drawing #997d51), maroon trousers of 60 #584349. The rest as in set 13.
- **Assets** (models | c, n, r, m): v60 110946263112841 | 90080487636029, 125673644982544, 105007721372561, 133909063586075. v61 110236964521921 | 86865522610644, 95064917710576, 120675080072423, 76685011922652. v62 92682608636402, front 101190250967787, back 98432751431876, apron 114379189029476 | 103092937388025, 129858103801546, 121666006874902, 91218813169305. v63 126028083957133, front 108641706395740, back 107261411178121, cloak 103249216375718 | 93297068377799, 97462027096879, 76022092059095, 128996294508543. v64 107201488523285, front 137529885934143, back 92635427339515 | 82632002024079, 111892234298632, 130722210181832, 100680968566033. v65 78498964350061, skirt 86897802533734 | 103886315509077, 112534790532159, 87429528358541, 110936685646764.
- **Backups:** `KuraiCombatOld.<Name>_stoneset15_2026-12-26` of KuraiClothingCatalog (attribute `HeadbandNeckUnder` = old value), KuraiClothFar (switched off), KuraiClothMotionModule. Undo: put them back, remove the 46 Kit parts of sets v60 to v65 and by name StoneBalloonLegR/L and the accessories above.
- **Patch on disk:** `src/studio/main-2026-12-26-import/` (Stone15.luau = pieces, gear, rules, looks; Look.luau = test helper; `pack.ps1` puts them where Studio can read them). Cloth entries: `cloth-motion/ClothMotion.luau`, disk and main the same.
- **Looked at:** each front, side, back; sprint, walk from behind, slide. **Not checked:** kick, sweep, `motion_check`, play test, clothing screen, mixes, other dyes, small body, far version.
- **Small faults:** the gourd of 61 hangs partly over the guard; tan trousers of 63 a little pale; slide: cloth of 62 to 65 flies up, as in earlier sets.
## Cloud 70 (new: skirt and belt; the rest is reuse)
| Part | Limb | Triangles | Dye |
|---|---|---|---|
| **CloudSlitSkirtFront, CloudSlitSkirtBack** (14 bones each) | Torso | 1,132 each | #2b2b2e; openings and lining painted ash |
| **CloudAshBelt** (three cords, bow) | Torso | 444 | #9a9b9b |
| CloudServerBlouse, CloudServerSleeve (68) | | 1,948 | #434346 |
| DuneCowl (Sand 8) | Torso | 1,434 | #2b2b2e |
| SandGatherHip, SandGatherLegShort, CloudAshArm, CloudAshShin, MistCuffSandal, SandFoot | | | charcoal, black |

Whole look 9,600; sheet v70 (1024 x 512). Files: `src/cloud_70hd.py`, `looks_c70.py`, `build_c70.ps1 [-Paint] [-Fbx]`, `dry_c70.py`; `models/hq_v70*`, `cloud70_parts.json`, `cloud70_bones.json`.
- Entries for the cloth script: `CloudSlitSkirtFront = { Bones = "NSF_c%d_r%d", Side = -1, Follow = 1, Edge = 0.05, Margin = 0.24 }`, `CloudSlitSkirtBack = { Bones = "NSB_c%d_r%d", Side = 1, Follow = 1, Air = 0.95, Edge = 0.05, Margin = 0.24 }`.
- Dry test: 0 in stand, walk, sprint, stop, slide, high kick, jump, sitting and our own walk, sprint, stop, jump; sideways .39, our sweep and kick .41.
- The openings are deep folds in one skin: a leg cannot come through them.

## Cloud 69: only pieces that exist
StoneHighNeck #2b2b2e, MistWaistWrap crimson, SandGatherHip + StoneBalloonLeg white, SandShinWrap #2b2b2e, CloudArmGuard light grey, MistCuffSandal, SandFoot: 5,772 triangles. The white trousers come out cream (sheet of stoneshared): bluer dye in the game light.

