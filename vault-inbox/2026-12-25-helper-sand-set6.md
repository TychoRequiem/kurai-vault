# Set 6 in main: Sand 10, 11, 12, two repairs in set 5, better cloth script, 2026-12-25 (helper, tag KuraiSandSet6)
**In main's Edit. Not saved by me, not published, no play test.** Pictures: `progress/clothing/set-6.jpg`, `set-5.jpg` (renewed; the old one is `set-5-before-repair.jpg`), `moving-cloth-better-studio.jpg`.

| Look (Sand) | Worn | Triangles, all in | Sheets |
|---|---|---|---|
| `flak` "Toggle Vest" (10), Chunin | longsleeve, seamed, flak, opensandal, band_desert | 7,604 | 3 |
| `wound` "Shoulder Drape" (11), starting look, everyone | ribneck, shortgather, wound, linensandal, longwrap, acc_back_doubleroll, head band night | 10,166 | 6 |
| `desert` "Open Robe" (12) | net, gathered, coat_desert, opensandal, acc_hands_work in loam, head band night | 8,560 | 5 |

- **Changed, id and colour ids kept:** `flak.sand` "Toggle Vest" (Need Chunin stays; three parts in `Catalog.FlakParts`), `wound.sand` "Shoulder Drape" (now for everyone), `cut.sand` (same parts, `Old = true`: the clothing screen lists it only for who has it), `coat_desert` "Open Robe". `acc_hands_work`: extra dye loam #463c38.
- **New:** `longsleeve`, `seamed`, `ribneck`, `shortgather`, `linensandal`, `net` (all .sand), `acc_back_doubleroll`, `band_desert.<village>` (all 8 villages, Genin).
- **My choice, not asked for:** seven other Sand looks wore these pieces with belts that are now hidden, so I put them together again: cut "Dusk Drape", patrol, wound_rust, flak_light, flak_sash "Bound Flak", flak_dark, flak_panels "Pale Flak". Seen once, small, from the front (patrol got other trousers after that).
- Old and new catalogue compared: no id, colour id or look gone; no part hides another of its own piece; all looks point to existing pieces and dyes.
- **Name:** the sleeves of the robe are `OpenSleeveR/L` in the Kit; `RobeSleeveR/L` was already the Loose Shirt.

## Repairs in set 5
- **8:** new Kit part `HeadbandNeckLow` (same mesh, smaller, fixed to the torso so it stays in the cowl in a sprint). `HeadbandNeck` has the attribute `Under = "DuneCowl"`; Wardrobe.Build and KuraiWardrobe.Dress then take the Low part. Without the cowl the normal band is used (tested).
- **9:** Nape Cloth turned 15 degrees in round its top edge. It was not off centre: that was the angle of the camera on a cloth that stood off. A ponytail will now come through it more easily.

## Better cloth script: loaded, judged, kept
- **Sand 7: better.** Sprint and jump: the front hangs down further. Sweep: the hole is gone; the back panel lies over the belts and half the scroll case for a moment, which reads as cloth flying up.
- **Sand 10: the sweep was worse** with it (the strip flew up over the pockets and the thigh still showed). `Edge = 0.15` on ToggleFront and ToggleBack, in main and in `cloth-motion/ClothMotion.luau` on disk: the strip stays lower. Still not better than before in the sweep: thigh shows at the back in both. Slide about the same. Only a longer vest or bones higher up solve it.
- Main = disk (38,534 characters). 8, 9, 11, 12 seen with it in one sprint moment only; dry test not run again after the .15.

## Colours, seen at clock 8.3
Robe **#5f3944** (was #664548): wine red. Sandals of 11 **#463c38** (was #574b46). The rest as in the notes of 10, 11, 12.

## Assets
| Set | Models | Maps c, n, r, m |
|---|---|---|
| v10 | 87779437567319, ToggleFront 111660660735004, ToggleBack 138815272875970 | 110487843883702, 112458989122004, 116792583519711, 112996035303870 |
| v11 | 130925947963766, DrapeFront 81286011994694, DrapeBack 95233669279276 | 95500266356892, 74816210844328, 108868250420623, 140524350669404 |
| v12 | 119547161784225, RobeFrontR 124855521806708, RobeFrontL 76027802766385, RobeBack 134341996887703 | 108562064906737, 114220570016428, 117116495518987, 73979835148982 |

Mesh shirt 85992947111228. From the shared models: DoubleRoll (aw), DesertCloth, DesertPlate (au), SandGatherLegShortR/L (ss).

## Undo
Backups `KuraiCombatOld.<Name>_sandset6_2026-12-25`: KuraiClothingCatalog, KuraiClothFar (switched off: switch on), KuraiClothingWardrobe, KuraiWardrobeDress (= StarterGui.KuraiWardrobe.Dress), KuraiClothMotionModule (= KuraiWardrobeNet.ClothMotion; this one alone undoes the cloth script). Old NapeCloth in folder KuraiKitParts_sandset6_2026-12-25. Put them back, take the attribute `Under` off HeadbandNeck, remove HeadbandNeckLow and the new Kit parts (sets v10, v11, v12; DoubleRoll, DesertCloth, DesertPlate, SandGatherLegShortR/L). If the scripts were edited later, take out only what is marked KuraiSandSet6.

## Checked
Each look front, side, back; sprint at two moments (front and behind) and one slide with moving cloth; bones 8, 8, 14, 14, 8, 8, 14, all attached. Motion check, 312 moments each: **skin 0 for all three** (10 and 12: 4 to 5 points of drawn shirt in the neck opening). Server and clothing screen code build the same parts.

## To look at in a play test: pieces that do not hang on
In the editor an accessory gets its weld from the engine only after up to half a second. When many figures were made at once, about 1 in 80 pieces got no weld, or was welded to the head instead of its limb (a trouser leg on the head, a vest that stayed behind). Made one at a time: 0 faults in 6 figures. Probably what set 5 saw too. **Not known whether it happens in the game** with a crowd of NPCs; if it does, `Wear.Dress` should make the weld itself.

## Small faults
- 11, sprint from behind: a sliver of trousers comes through the drape at the right hip (seen with the old cloth script).
- 10, slide: vest edge crumples, a patch of trousers shows at the hip. The plate of the Desert Cloth is greyer than the other headbands. Beyond 200 studs the head cloth is not drawn and the head is bald there (as with Head Cloth).
- 11: the sandals of Leaf 4 (closed instep, as in look_ss11.json) cost a sheet; SandOpenSandal would save 1,146 triangles.
- Desert Cloth only as a headband with plate; the plain one from the note was not made.

**Not checked:** play test, clothing screen by eye, high kick, other dyes, small body, far version, hide rules by eye, mixes, Nape Cloth on other hair, cost of the new cloth script.

## Next import (48 to 53)
1. Uploaded already: ss (SandCrossSandal), aw (ToggleBelt, PegPouches), au (LayerPlates, TwinPlates, LinenCap).
2. Check every new part name against the Kit first: `KuraiClothTool_Add` replaces a part with the same name.
3. Every piece in the slot belt is hidden by vest 10, drape 11 and robe 12 by itself. PegPouches, LayerPlates, TwinPlates, LinenCap: add by hand to the hide lists.
4. Pictures: field of view 11 from 38 studs, figures at x -4.6, 0, 4.6: no slant. Sheet: `src/studio/main-2026-12-25-sandset6/sheet.py`. Wait .6 s after S.Make and check the welds before posing.
