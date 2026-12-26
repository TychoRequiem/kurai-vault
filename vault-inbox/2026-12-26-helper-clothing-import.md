# Clothing into main, then the last Cloud models, 2026-12-26 evening (helper clothing-import)
Owner: "can we start importing the clothing with a subagent? even if its not finished the current options can be in the game. then i want that subagent to continue making the remaining models after".

## State
| Step | State |
|---|---|
| **Stone 60 to 65 with all Stone accessories** | **in main, saved v1422** (undo: v1417, or the backups below); pictures `progress/clothing/set-15.jpg` (60, 61, 62) and `set-16.jpg` (63, 64, 65). Not published, no play test |
| Cloud 25 to 30, 66, 67, 68 | next: textures are not uploaded yet |
| Cloud 70 | modelled, dry test done, not in main |
| Cloud 69 | needs no model: everything exists (see below) |
| Cloud accessories | not started |

Both Studios open: free memory drops to 1.1 GB while Leaf is in use, about 2 GB otherwise. Close main when it stays under 1.5.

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

## Waiting
- Garments of 71 and accessories of 70 and 71: no drawing until the image credits are back (27 December, 01:00).
