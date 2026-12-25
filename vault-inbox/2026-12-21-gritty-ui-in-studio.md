# Gritty UI in Studio (2026-12-21)

- HUD: `StarterGui.Main.TOGHud` restyled in place, plus new `Gritty` script (combat heat, low-health blood). `ChakraBack.Handler`: unsealed colour only.
- Load menu: `ServerScriptService.LoadMenu.Load` restyled, spawn scripts untouched. No Settings button yet.
- Backups in `ServerStorage.KuraiCombatOld`: `TOGHud_preGritty_2026-12-21`, `Load_preGritty_2026-12-21`.
- Images: plate 71600895334068, heat 80917723961832, blood 107394282952292, bar_fill 79749892525453, title 78487816636678, plate_small 72380338168818.
- Tested in one playtest each: Play spawns, name/money/health/chakra live; heat and blood forced on the client only, not from real combat.
- Open: vest and animations wait for an approved upload folder in Studio.

## Second pass (same day, unpublished)
- Hotbar: `StarterGui.Main.Inventory` (cloth straps, new LocalScript `Gritty`; InventoryHandler code unchanged). Plate moved to the bottom; plate and straps share one scale.
- Restyled: bag, `Squads`, `Leaderboard` row, `TopBar` buttons, `QoL_Reset`. Load menu now moves (rain, embers, drift, lantern flicker, glint).
- Hotbar cooldown numbers hidden; the item name dims instead.
- Backups in `ServerStorage.KuraiCombatOld`: `Inventory_preGritty_2026-12-21`, and `Load / Leaderboard / Squads / TopBar / QoL_Reset` + `_preGritty2_2026-12-21`.
- Images: strap 135045286211474, title_glint 115053077742232, glow 127779796413730 (paper_strip 112864202000714 and stat_bar 138800874972308 uploaded, unused).
- Tested: Play, equip with 1, open bag. Not tested: dragging items, a real squad, cooldown dimming, small screens.
- Still old: settings popup, shop, dialogue, missions, training, player menu, admin button.

## Third pass (2026-12-22)
- Hotbar: orange uses-left bar hidden, seen in a playtest.
- Load menu is 3D: `Load.Frame.Headband` (ViewportFrame, plate 9.5k + cloth 3k triangles) over `Load.Frame.Street`; script `Gritty`. Old picture `Title` kept, hidden. Backup `KuraiCombatOld.Load_pre3D_2026-12-22`. Sources `ui-gritty\menu3d\`, meshes also in `ServerStorage.KuraiMenu3D`.
- Tested: mouse tilt, Play spawns. Not tested: phone, low-end device.
- Same day, second version (owner: same scene as the picture, no figure): `Headband` now holds Plate, Ground, Cloth and Kunai (about 23k triangles), textures projected from `work\raw\title.png` (scripts `menu3d\s1-s4.py`). `Street` removed, `Glows` added. Play tested.

## Fourth pass (2026-12-22): menu fully modelled
Background is real geometry (GroundA/B, HouseL/R, mirrored copies under a translucent Water part, Deep backdrop) in `LoadMenu.Load.Frame.Headband`. Camera stands still (owner). Hotbar shows 3D weapon models (`Main.Inventory.Gritty`). Backups in KuraiCombatOld: `Load_preStreet_2026-12-22`, `Inventory_preItems3D_2026-12-22`, `TOGHud_preItems3D_2026-12-22`. Tested: menu, Play, katana slot. Not tested: phone. Sources: `ui-gritty\menu3d\r1.py`, `r2.py`.

**Fifth pass (2026-12-22):** settings, accessory shop, clothing shop, prompts and message bar restyled; dialogue only got the new font. Look only, scripts unchanged. Backups `<Gui>_preGritty3_2026-12-22` (Shop, NpcDialogue, Prompts, MessageFrames, TopBar). M menu not restyled yet. Not tested: phone, real purchase.
