# Clothing after the drafts, set 1 (Leaf 1-3), helper D, 2026-12-24
**State: Leaf 1, 2 and 3 are in main and saved, not published, not play-tested. Wait for the owner's yes before Leaf 4-6.** Pictures: `progress/clothing/leaf-1.jpg`, `leaf-2.jpg`, `leaf-3.jpg`, `leaf-1-3.jpg`. Map of old to new: `world-art/clothing/REDESIGN-MAP.md`.

## Method, per outfit
1. `world-art/clothing/src/draft.py` = shapes for all drafts: `open_body`, `stand` (collar), `vneck`, `neckband`, `sleeve_`, `sheet` (any cloth round a limb, with hem, slit, lining), `sandal`, `toes`, `capri_paint`, `bandage`, `bag`, `drawn_cloth`, `two` (R and mirrored L). `leaf_<n>.py` = paint and parts of one outfit. It builds on the older `hq6.py` toolkit in Python: cloth is painted as a height field, the coarse part shapes the mesh, the rest is the normal map. Blender 5.3 only renders the check picture.
2. `powershell -File make.ps1 <n> -paint -cloth` = models, maps `models/hq_d<n>*`, half size maps, picture `checks/d<n>.jpg` (front, side, back, step, arms up; setup in `look<n>.json`). Only shapes changed: without `-paint`.
3. Upload with `open_cloud_invoke` (POST /assets/v1/assets, group 10611047): `hq_d<n>.glb` as Model, `_color_game_1k`, `_normal_1k`, `_rough_1k`, `_metal_1k` and `templates/game/leaf<n>_shirt|pants.png` as Image; ids by GET on the operation.
4. `insert_asset` the Model into ServerStorage; `gen_add.py` prints the parts with their centres (slot per part in `slots.json`); feed them to `KuraiCombatOld.KuraiClothTool_KitAdd` (call: SET, MODEL, MAPS, PARTS, REPLACE). Then delete the inserted model.
5. Catalogue: one `draft("Leaf", n, {...})` block, the look in CUTS, `Hides`, the lists in KuraiClothFar. A vest: attribute Part = "Vest" and its name in `FlakParts`.
6. Check with `KuraiCombatOld.KuraiClothTool_Figure` (figure, fresh module copies, poses, row for the picture). Picture: clock 9.25, field of view 30, camera 12.6 studs in front at +z, CastShadow off on the figure. Then `pic.py`. Put clock, camera, field of view and ShowDevelopmentGui back.

Disk copies: before = `src/studio/main-2026-12-24` (Catalog, Wear, Wardrobe, Citizens, Fit, Run, KuraiClothFar), after = `src/studio/main-2026-12-24-set1` (Catalog, Wear, Citizens, Fit, KuraiClothFar, Dress). The one-line toe edits in NPC Looks, creator Figure and load screen Title, and the two tools, are only in Studio. One export call holds 100,000 characters at most: split it.

## Offsets
Offset = centre from `models/leaf<n>_parts.json`, turned 180 degrees round Y (a glb comes in turned). The Handle needs the attachment of its limb, the tag `KuraiCloth` and the attributes Limb, Offset, Part, Slot, Set. The tool does this.

## Pitfalls
- Pieces in the sheet that do not wrap start at x >= 16; wrapped ones need 14 px free on both sides. Check for overlap: it happened twice.
- A skirt over hips and legs reads one shared painting at the same place and one shared slope, or the hip shows a step.
- Columns at a slit may not pass each other: spread smaller than the next column.
- Kurai's light adds colour: tints duller than the drawing (navy #363e55, wine #74393f, green #59684f).
- Toes: neutral white patch (`small.py` removes the warm cast), attribute Skin on the Handle.
- Drawn trousers: clear above y -0.4 on the torso, and the top of the leg filled, or skin shows at the hip in a step.
- Modules are cached in Edit, Fit too: always test with fresh copies. Give a figure a moment before measuring places.
- Names in the wardrobe: 14 letters at most.

## Asset ids
| Set | model | colour | normal | rough | metal | shirt | trousers |
|---|---|---|---|---|---|---|---|
| d1 | 97661007499265, left skirt leg 111930718453788 | 78684500715778 | 79324478677027 | 122841375482531 | 75432937731693 | 79617537742899 | 113970017460262 |
| d2 | 102488486230757 | 132291902877396 | 101770015231234 | 80061683018030 | 116192807146502 | 118342358208638 | 70716044498478 |
| d3 | 110154580269660, wrap top 125276071188017 | 114340173389077 | 124106495985196 | 139841680083567 | 72405038281797 | 72609492856776 | 122084443685557 |

Unused first tries: 136989273295901, 72737381279463, 107229898354098, 98379068774761, 86665204383908, 89440225603883, 90232571051670, 105831316383963, 134790885050950, 74695255768999.

## Triangles, whole look with headband
Leaf 1 9,698 -> 8,736. Leaf 2 10,864 -> 9,714. Leaf 3 11,622 -> 8,160.

## Undo (all in `ServerStorage.KuraiCombatOld`)
- Everything: put the sources of `KuraiClothingCatalog_leaf1_`, `KuraiClothFar_leaf1_` and `KuraiClothingCitizens_leaf3_` (all `2026-12-24`) back. The old parts are still in the Kit.
- Only Leaf 3: `KuraiClothingCatalog_leaf3_`. Leaf 2 and 3: `KuraiClothingCatalog_leaf2_` and `KuraiClothFar_leaf2_`.
- Toes in the wearer's skin colour: `Kurai{Fit, ClothingWear, WardrobeDress, NPCLooks, CreatorFigure, LoadTitle}_leaf1_`. Harmless without the new clothes.
- Green headbands: `Band` of Leaf in `Catalog.Villages` back to rgb(.39, .43, .38).

## Checked
- By eye in main's Studio: all three front, side, back, wide step and arms up on a woman; Orie and Shizue.
- By script: dressed through `Wardrobe.Put`; every old id with every old colour id kept by `Wardrobe.Clean`; parts in the right place and size on a man and on a small woman; every look of every village for its rank; all new parts have a texture pack; every new part sits in a far list or is always drawn.

## Not checked, open
- No play test: walking animation, wardrobe screen, character creation, load screen, townspeople in the village, the far version on screen.
- Men and small bodies only by numbers, not by eye. Other hair than the three in the pictures.
- Mixed with old pieces only one combination seen.
- Not copied to the villages: KuraiClothing, KuraiWardrobeNet, KuraiWardrobe, KuraiNPC, KuraiCreator scripts, LoadMenu, KuraiClothFar.
- Small faults: tiny notch where the wrap top's band goes over the shoulder; the headband keeps its long tails; calf trousers leave only a narrow strip of skin above the wraps.
