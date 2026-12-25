# UI build sheet: steel, cloth, paper

Steel is what is happening now. Paper is what you read. Cloth ties them together. If it isn't true right now, it isn't on screen.
`screens/` = the look. `layout.json` = every element as data (same list as the bottom of this file, painter order = ZIndex); generate the Studio UI from it. Behaviour, keys and scripts stay as they are; only the Views change.
**Approved, do not alter:** the headband plate, the player menu (03), the load menu (02).

## Colours and fonts
| Use | Value |
|---|---|
| Health / health under 30% / lost-health lag | `#8A1713` / `#5C0D0B` / `#6B5842` at 30% transparency |
| Chakra / posture / posture over 80% | `#3A6580` / `#B08A3E` / `#C9943C` |
| Stat bar / stat at its cap | `#77736A` / `#A5823F` |
| Tarnished gold line, gold text | `#8F7440`, `#D9B469` |
| Ink, red ink | `#1D1612`, `#6B0F0C` |
| Text on cloth / over the world | `#C9C2B3` / `#DDD4C0` |

- **Accanthis ADF Std** (`rbxasset://fonts/families/AccanthisADFStd.json`): names, titles, buttons, labels, anything written.
- **Source Sans Pro** (`rbxasset://fonts/families/SourceSansPro.json`), SemiBold for numbers and keys, Regular for small print.
- CSS sizes here = Roblox TextSize; check one label first. Never under 18 at 1080p except the chakra number (16).
- Text over the world or steel: UIStroke black, thickness 1.5, transparency .35. Ink on paper: no stroke.

## Textures (`assets/`, all 1024 px or less, original)
| File | Use |
|---|---|
| plate, plate_heat, plate_blood | Same 1024x241 frame, stacked at the same position and size. Heat = in combat. Blood = health under 30% |
| strap | Hotbar cloth. Left as is, right with a negative ImageRectSize.X |
| posture_rail, bar_fill | Rail above the plate. bar_fill is grey: tint with ImageColor3, clip with a ClipsDescendants frame |
| cast_strip, signs_ink | Handsign paper; signs 3x2 cells of 256 |
| marks_cut | 2 cells of 128: starving, sealed |
| paper_strip, slip_blank, slip_fire | Mission strips, chakra papers. Other elements need their own slip when added |
| sheet, sheet_plain, sheet_wide, hanging, board | Large panels. Never stretched: keep the aspect ratio |
| stat_bar | Channel for every other bar. Inner channel = 5.0% / 34.6% to 95.0% / 66.1% of the image |
| plate_small | **The only 9-slice.** SliceCenter `Rect(110,80,658,184)`, SliceScale = border / 80 (.29 for 66-78 px buttons, .325 for Play, .35 for training rows) |
| seal, nail, coin, item_* | Wax seal, board nails, Ryo, items as real objects (512 each) |
| vignette, soft | Black with soft alpha, 256 px. Use them wherever the list says `radial-gradient` (Roblox only has linear ones). vignette, stretched to full screen: menus transparency .55, death .15 on top of the plain black frame. soft, 1240x600 centred on (960,130): behind the learned text, transparency .28 |
| title_1-4, fallen_1-4 | Full-screen pictures in 960x540 quarters (top left, top right, bottom left, bottom right). Load only when shown, destroy after |

One ModuleScript holds the ids. Preload plate, heat, blood, strap, rail, fill, cast_strip, signs_ink, marks_cut. The blurred backdrops in the menu mock-ups are the live game: BlurEffect 18 plus a black frame at transparency .45.

## Layout
- One UIScale per ScreenGui = `clamp(min(vw/1920, vh/1080), .62, 1.25)`, updated on ViewportSize change.
- HUD anchor (.5,1). Squad anchor (0,0). Leaderboard anchor (1,0). Menus anchor (.5,.5).
- Under 1100 px wide: drop the `/ max` numbers. Under 800 px: strap shows slots 1-5. Touch: G, V, C and the signs stay as the current touch buttons.
- Roblox does not clip rotated objects: keep bars and their clips unrotated.

## When things show (TweenService only, no per-frame code)
| Thing | Shows | Motion |
|---|---|---|
| Plate, strap, filled slot numbers | Always. Empty slots are not drawn | Held slot turns gold |
| Held item name | On switching | In .10 s, hold 1.1 s, out .40 s |
| Heat | While `InCombat` | Transparency 1 to 0 in .25 s, back in 1.2 s |
| Blood, dark red bar | Health under 30% | .40 s in, .60 s out |
| Starving or sealed mark | While true. Sealed wins if both | .30 s fade |
| Cooldown seconds on the plate | On pressing a move or jutsu that isn't ready | In .08 s, hold .90 s, out .35 s. A new press restarts it |
| Posture rail | While posture is damaged | In .12 s, out .50 s after it is full again |
| Handsign paper | Z mode only | Rises 10 px and fades in, .15 s |
| Each sign | On input | UIScale 1.25 to 1, .12 s Quad Out |
| Cast works / fails | | Paper fades .25 s / shakes 6 px twice, then fades .30 s |
| Damage | | Fill .12 s Quad Out; lag waits .40 s, then .35 s |
| Menu opens / closes | | Cloth fades .18 s, paper slides 24 px in from its side .22 s Quad Out / all fade .15 s |
| Button | Hover, press | ImageColor3 to 1.15 brightness (gold text), .08 s / down 2 px |
| Learned | | Slip fades in .3 s, text .2 s later, holds 3 s, out .8 s |
| Death | | Black to .20 transparency in .9 s, plate then text .5 s each |
| Character lost | | Black 1 s, picture fades in 1.5 s, name, line and button .6 s apart |

## What each screen replaces
| Screen | Existing Studio UI |
|---|---|
| 01 HUD | `StarterGui.Main.TOGHud` + `Extras`, Ryo menu, IN COMBAT tag, `Inventory.InventoryHandler.Tool` |
| Casting, cooldowns | `StarterGui.KuraiClassUI.View`: Sequence stays as the paper; Cooldowns and JutsuCooldowns are hidden, their values feed the plate text |
| 02 Load menu | `ServerScriptService.LoadMenu.Load` |
| 03 Player menu (M) | `StarterGui.KuraiPlayerMenu.View` |
| 04 Creation | `PlayerInteraction.ChooseName.NamePicker` |
| 06 Training (K) | `KuraiClassUI.View`: Training |
| 07 Inventory | Inventory backpack window. Items without a picture show their name only |
| 08 Squad, 08b invite | `StarterGui.Squads`; the invite replaces the Roblox notification |
| 09 Leaderboard | Current leaderboard rows. Strangers are "???" |
| 10 Settings | `StarterGui.TopBar.Settings`. Only 8, 9, 0 rebind today; show the other keys as fixed until that is built |
| 11 Shop, 11b dialogue | Village shop UI, `DialogMain` |
| 12 Missions, 12b exam | `Workspace.MissionBoard` UI; the exam score screen is new |
| 13 Learned, 13b introduce, 13c death | `KuraiClassUI` Thought, `KuraiIntroClient` prompts, `Misc.Respawn` countdown |
| 13d Character lost | New. The hook still has to be found when building: start at `Services.WIPE2` and the `Lives2` count (`docs/systems/death-and-lives.md`) |
| 14 Admin | `DevStuff.ModGuiHandler.AdminPanel` |

Being introduced to: the same line as 13b with "A stranger bows to you." and `H` "Bow".

Rebuild: `work/` (`models.py`, `maps*.py`, `pieces.py`, `scenes.py` in Blender through the render queue, then `assets.py`, `screens.py`, `layout.py`). `work/approved/` keeps the owner-approved pictures.

## Every element
Kind `x y w h` at 1920x1080, then texture or text, font, size, colour, alignment (l, c, r). Sample values from the mock-ups. Bar = clip width now; full width given.

### 01-hud
- Image `312 957.6 396 64.8` strap
- Image `1212 957.6 396 64.8` strap, flipX True
- Text `371.4 976.5 27 22.8` "1" SourceSans SemiBold 19.8 #d9b469 c
- Text `430.8 976.5 27 20.7` "2" SourceSans SemiBold 18.0 #a39c8e c
- Text `490.2 976.5 27 20.7` "3" SourceSans SemiBold 18.0 #a39c8e c
- Text `549.6 976.5 27 20.7` "4" SourceSans SemiBold 18.0 #a39c8e c
- Text `609 976.5 27 20.7` "5" SourceSans SemiBold 18.0 #a39c8e c
- Text `1384.8 976.5 27 20.7` "8" SourceSans SemiBold 18.0 #a39c8e c
- Image `654 918 612 144` plate
- Bar `717 967 330.9 27.9` bar_fill, tint #8a1713, full width 486.0
- Frame `1047 967 1.8 27.9` #d9c9a8, alpha 0.75
- Bar `717 1005.8 252.7 16.2` bar_fill, tint #3a6580, full width 486.0
- Frame `968.8 1005.8 1.8 16.2` #b9ccd4, alpha 0.75
- Text `718.8 938.7 270 26.9` "Ren Kurose" Accanthis 23.4 #e2d9c6 l
- Image `1113 936.9 27 27` coin
- Text `1141.8 939.6 61.2 22.8` "1,240" SourceSans SemiBold 19.8 #e2d9c6 r
- Text `1014 966.6 181.8 26.9` "286 / 420" SourceSans SemiBold 23.4 #ece6d8 r
- Text `1014 1004.4 181.8 18.1` "312 / 600" SourceSans SemiBold 15.8 #ece6d8 r

### 01-hud-combat
- The 01 HUD, plus:
- Frame `717 967 383.9 27.9` #6b5842, alpha 0.7
- Image `654 918 612 144` plate_heat
- Text `979.8 940.5 72 22.8` "7 s" Accanthis 19.8 #dcb96e c
- Image `703.5 898.2 513 28.8` posture_rail
- Bar `742.2 908.6 200.3 7.6` bar_fill, tint #b08a3e, full width 435.6
- Frame `941.6 908.6 1.8 7.6` #f0dca8, alpha 0.75
- Image `751.2 817.2 417.6 72` cast_strip
- Image `763.8 822.6 61.2 61.2` signs_ink, cell [256, 256, 256, 256]
- Image `843 822.6 61.2 61.2` signs_ink, cell [256, 0, 256, 256]
- Image `922.2 822.6 61.2 61.2` signs_ink, cell [0, 256, 256, 256]

### 01b-hud-bright
- The 01 HUD, plus:
- Text `371.4 976.5 27 20.7` "1" SourceSans SemiBold 18.0 #a39c8e c
- Text `430.8 976.5 27 22.8` "2" SourceSans SemiBold 19.8 #d9b469 c
- Text `417.3 932.4 180 21.7` "Kunai" Accanthis 18.9 #ddd4c0 l
- Image `654 918 612 144` plate_blood
- Frame `717 967 150.7 27.9` #6b5842, alpha 0.7
- Bar `717 967 106.5 27.9` bar_fill, tint #5c0d0b, full width 486.0
- Frame `822.6 967 1.8 27.9` #d9c9a8, alpha 0.75
- Bar `717 1005.8 418 16.2` bar_fill, tint #3a6580, full width 486.0
- Frame `1134.1 1005.8 1.8 16.2` #b9ccd4, alpha 0.75
- Image `654 918 612 144` plate_heat
- Image `934.8 936.9 27 27` marks_cut, cell [128, 0, 128, 128]
- Text `1014 966.6 181.8 26.9` "92 / 420" SourceSans SemiBold 23.4 #ece6d8 r
- Text `1014 1004.4 181.8 18.1` "516 / 600" SourceSans SemiBold 15.8 #ece6d8 r
- Image `703.5 898.2 513 28.8` posture_rail
- Bar `742.2 908.6 383.3 7.6` bar_fill, tint #c9943c, full width 435.6
- Frame `1124.6 908.6 1.8 7.6` #f0dca8, alpha 0.75

### 02-load-menu
- Frame `0 560 1920 520` linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.72) 62%,rgba(0,0,0,.9))
- Text `0 814 1920 39.1` "The Return" Accanthis 34.0 #a89a7c c
- Frame `860 858 200 1` linear-gradient(90deg,transparent,#8f7440,transparent)
- Slice `820 862 280 86` plate_small
- Text `820 882 280 43.7` "Play" Accanthis 38.0 #ddd3bd c
- Text `820 966 280 32.2` "Settings" Accanthis 28.0 #8f887a c

### 03-player-menu
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `878 86 716 941` hanging
- Image `318 70 634 941` sheet
- Text `392 146 480 71.3` "Ren Kurose" Accanthis 62.0 #1d1612 l
- Text `395 222 480 31` "Genin of the Leaf" Accanthis 27.0 #1d1612 l, alpha 0.78
- Text `392 292 200 26.4` "Village" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 287 300 35.6` "Leaf" Accanthis 31.0 #1d1612 r
- Frame `392 332 478 1.5` #2a1f18, alpha 0.38
- Text `392 346 200 26.4` "Clan" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 341 300 35.6` "Akafura" Accanthis 31.0 #1d1612 r
- Frame `392 386 478 1.5` #2a1f18, alpha 0.38
- Text `392 400 200 26.4` "Age" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 395 300 35.6` "12" Accanthis 31.0 #1d1612 r
- Frame `392 440 478 1.5` #2a1f18, alpha 0.38
- Text `392 454 200 26.4` "Rank" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 449 300 35.6` "Genin" Accanthis 31.0 #1d1612 r
- Frame `392 494 478 1.5` #2a1f18, alpha 0.38
- Text `392 508 200 26.4` "Ryo" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 503 300 35.6` "1,240" Accanthis 31.0 #1d1612 r
- Frame `392 548 478 1.5` #2a1f18, alpha 0.38
- Text `392 606 200 26.4` "Class" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 601 300 35.6` "Ninjutsu" Accanthis 31.0 #1d1612 r
- Text `570 640 300 24.1` "No specialisation yet" SourceSans 21.0 #1d1612 r, alpha 0.74
- Frame `392 676 478 1.5` #2a1f18, alpha 0.38
- Text `392 692 200 26.4` "Passive" SourceSans 23.0 #1d1612 l, alpha 0.74
- Text `570 687 300 35.6` "Chakra Control" Accanthis 31.0 #1d1612 r
- Text `392 738 480 25.3` "Jutsu cost 15% less chakra and take two / modifiers. The first sign of every jutsu / has no delay." SourceSans 22.0 #1d1612 l
- Text `1010 150 300 31` "Health" Accanthis 27.0 #c9c2b3 l
- Text `1300 150 222 28.7` "18 / 24" SourceSans SemiBold 25.0 #e2dccd r
- Image `1000 172 532 59` stat_bar
- Bar `1026.5 192.4 359.2 18.6` bar_fill, tint #8a1713, full width 479.0
- Frame `1384.8 192.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 235 300 31` "Chakra" Accanthis 27.0 #c9c2b3 l
- Text `1300 235 222 28.7` "31 / 40" SourceSans SemiBold 25.0 #e2dccd r
- Image `1000 257 532 59` stat_bar
- Bar `1026.5 277.4 371.2 18.6` bar_fill, tint #3a6580, full width 479.0
- Frame `1396.7 277.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 320 300 31` "Strength" Accanthis 27.0 #c9c2b3 l
- Text `1300 320 222 28.7` "9 / 24" SourceSans SemiBold 25.0 #e2dccd r
- Image `1000 342 532 59` stat_bar
- Bar `1026.5 362.4 179.6 18.6` bar_fill, tint #77736a, full width 479.0
- Frame `1205.1 362.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 405 300 31` "Dexterity" Accanthis 27.0 #c9c2b3 l
- Text `1300 405 222 28.7` "14 / 24" SourceSans SemiBold 25.0 #e2dccd r
- Image `1000 427 532 59` stat_bar
- Bar `1026.5 447.4 279.4 18.6` bar_fill, tint #77736a, full width 479.0
- Frame `1304.9 447.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 490 300 31` "Ninjutsu" Accanthis 27.0 #c9c2b3 l
- Text `1300 490 222 28.7` "40 / 40" SourceSans SemiBold 25.0 #d2ad62 r
- Image `1000 512 532 59` stat_bar
- Bar `1026.5 532.4 479 18.6` bar_fill, tint #a5823f, full width 479.0
- Frame `1504.5 532.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 575 300 31` "Handsign Speed" Accanthis 27.0 #c9c2b3 l
- Text `1300 575 222 28.7` "26 / 40" SourceSans SemiBold 25.0 #e2dccd r
- Image `1000 597 532 59` stat_bar
- Bar `1026.5 617.4 311.4 18.6` bar_fill, tint #77736a, full width 479.0
- Frame `1336.8 617.4 2 18.6` #d9cfb8, alpha 0.75
- Text `1010 668 300 31` "Elements" Accanthis 27.0 #c9c2b3 l
- Image `1010 712 150 197` slip_fire, rot -1.6
- Text `1010 776 140 37.9` "Fire" Accanthis 33.0 #1d1612 c
- Image `1186 714 150 197` slip_blank, rot 1.2, bright 0.62
- Text `1186 778 150 37.9` "???" Accanthis 33.0 #1d1612 c, alpha 0.8

### 04-character-creation
- Image `230 92 604 896` sheet_plain
- Text `302 176 458 64.4` "Who are you?" Accanthis 56.0 #1d1612 l
- Text `302 276 458 25.3` "Write your name" SourceSans 22.0 #1d1612 l, alpha 0.76
- Text `302 318 458 54` "Ren Kurose" Accanthis 47.0 #1d1612 l
- Frame `302 380 458 1.5` #2a1f18, alpha 0.7
- Text `302 390 458 24.1` "10 / 10" SourceSans 21.0 #1d1612 r, alpha 0.76
- Text `302 452 130 41.4` "Male" Accanthis 36.0 #1d1612 l
- Frame `302 498 72 3` #1d1612
- Text `472 452 160 41.4` "Female" Accanthis 36.0 #1d1612 l, alpha 0.5
- Frame `302 556 458 1.5` #2a1f18, alpha 0.38
- Text `302 584 458 40.2` "Born in the Leaf" Accanthis 35.0 #1d1612 l
- Text `302 630 458 32.2` "of the Akafura" Accanthis 28.0 #1d1612 l, alpha 0.78
- Slice `374 786 300 82` plate_small
- Text `374 805.3 300 41.4` "Set out" Accanthis 36.0 #ddd3bd c

### 06-training
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `300 86 620 914` hanging
- Text `372 132 300 46` "Training" Accanthis 40.0 #c9c2b3 l
- Slice `360 212 490 112` plate_small
- Text `400 241 60 51.7` "G" SourceSans SemiBold 45.0 #cfc9bd c
- Text `486 233 300 37.9` "Launch" Accanthis 33.0 #ddd4c0 l
- Text `487 274 300 25.3` "No modifier" SourceSans 22.0 #ddd4c0 l, alpha 0.85
- Slice `360 344 490 112` plate_small
- Text `400 373 60 51.7` "V" SourceSans SemiBold 45.0 #d9b469 c
- Text `486 365 300 37.9` "Strike" Accanthis 33.0 #ddd4c0 l
- Text `487 406 300 25.3` "Heavy" SourceSans 22.0 #ddd4c0 l, alpha 0.85
- Frame `486 438 330 2` #8f7440
- Slice `360 476 490 112` plate_small
- Text `400 505 60 51.7` "C" SourceSans SemiBold 45.0 #cfc9bd c
- Text `486 511 300 37.9` "Empty" Accanthis 33.0 #ddd4c0 l, alpha 0.55
- Text `372 630 300 41.4` "Heavy Strike" Accanthis 36.0 #c9c2b3 l
- Text `372 686 200 31` "35 chakra" SourceSans SemiBold 27.0 #ece6d8 l
- Text `560 686 200 31` "7 seconds" SourceSans SemiBold 27.0 #ece6d8 l
- Slice `360 764 240 70` plate_small
- Text `360 780.2 240 35.6` "Practise" Accanthis 31.0 #ddd3bd c
- Text `620 782 210 31` "Set aside" Accanthis 27.0 #8f887a c
- Image `884 170 772 540` sheet_wide
- Text `952 226 200 36.8` "Action" Accanthis 32.0 #1d1612 l
- Text `952 280 150 32.2` "Strike" Accanthis 28.0 #1d1612 l
- Frame `952 315 76 3` #6b0f0c
- Text `952 336 150 32.2` "Kick" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `952 392 150 32.2` "Charge" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `952 448 150 32.2` "Launch" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `952 504 150 32.2` "Sweep" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `952 560 150 32.2` "Grab" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1112 280 150 32.2` "Counter" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1112 336 150 32.2` "Air Strike" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1112 392 150 32.2` "Quake" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1112 448 150 32.2` "Blink" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1112 504 150 32.2` "Anchor" Accanthis 28.0 #1d1612 l, alpha 0.72
- Frame `1262 236 1.5 380` #2a1f18, alpha 0.35
- Text `1290 226 200 36.8` "Modifier" Accanthis 32.0 #1d1612 l
- Text `1470 234 116 24.1` "1 of 1" SourceSans 21.0 #1d1612 r, alpha 0.76
- Text `1290 280 150 32.2` "Heavy" Accanthis 28.0 #1d1612 l
- Frame `1290 315 74 3` #6b0f0c
- Text `1290 336 150 32.2` "Quick" Accanthis 28.0 #1d1612 l, alpha 0.28
- Text `1290 392 150 32.2` "Rising" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1290 448 150 32.2` "Diving" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1290 504 150 32.2` "Spin" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1290 560 150 32.2` "Flurry" Accanthis 28.0 #1d1612 l, alpha 0.28
- Text `1442 280 150 32.2` "Chakra Burst" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1442 336 150 32.2` "Wall-splat" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1442 392 150 32.2` "Crush" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1442 448 150 32.2` "Afterimage" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1442 504 150 32.2` "Absorb" Accanthis 28.0 #1d1612 l, alpha 0.72
- Text `1290 618 320 23` "Struck out: does not fit this action." SourceSans 20.0 #1d1612 l, alpha 0.76

### 07-inventory
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `900 86 640 941` hanging
- Image `338 70 634 941` sheet_plain
- Text `412 140 200 52.9` "Pack" Accanthis 46.0 #1d1612 l
- Text `666 160 220 25.3` "Search" SourceSans 22.0 #1d1612 r, alpha 0.76
- Frame `712 190 174 1.5` #2a1f18, alpha 0.38
- Text `412 222 300 32.2` "Katana" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `846 225 40 27.6` "1" SourceSans SemiBold 24.0 #6b0f0c r
- Text `412 266 300 32.2` "Kunai" Accanthis 28.0 #1d1612 l
- Text `736 269 60 27.6` "24" SourceSans SemiBold 24.0 #1d1612 r
- Text `846 269 40 27.6` "2" SourceSans SemiBold 24.0 #6b0f0c r
- Frame `412 300 474 2.5` #6b0f0c
- Text `412 310 300 32.2` "Shuriken" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 313 60 27.6` "40" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 354 300 32.2` "Seal Tag" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 357 60 27.6` "6" SourceSans SemiBold 24.0 #1d1612 r
- Text `846 357 40 27.6` "3" SourceSans SemiBold 24.0 #6b0f0c r
- Text `412 398 300 32.2` "Smoke Bomb" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 401 60 27.6` "3" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 442 300 32.2` "Rice" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 445 60 27.6` "5" SourceSans SemiBold 24.0 #1d1612 r
- Text `846 445 40 27.6` "4" SourceSans SemiBold 24.0 #6b0f0c r
- Text `412 486 300 32.2` "Water" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 489 60 27.6` "2" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 530 300 32.2` "Bandage" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 533 60 27.6` "8" SourceSans SemiBold 24.0 #1d1612 r
- Text `846 533 40 27.6` "5" SourceSans SemiBold 24.0 #6b0f0c r
- Text `412 574 300 32.2` "Pills" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 577 60 27.6` "4" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 618 300 32.2` "Chakra Paper" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `412 662 300 32.2` "Scroll" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `846 665 40 27.6` "8" SourceSans SemiBold 24.0 #6b0f0c r
- Text `412 706 300 32.2` "Herb" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 709 60 27.6` "12" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 750 300 32.2` "Antidote" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 753 60 27.6` "2" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 794 300 32.2` "Map" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `412 838 300 32.2` "Firewood" Accanthis 28.0 #1d1612 l, alpha 0.8
- Text `736 841 60 27.6` "9" SourceSans SemiBold 24.0 #1d1612 r
- Text `412 890 474 23` "Red: the slot it hangs in." SourceSans 20.0 #1d1612 l, alpha 0.76
- Image `1040 180 420 420` item_kunai
- Text `1050 640 400 50.6` "Kunai" Accanthis 44.0 #c9c2b3 c
- Text `1050 700 400 34.5` "24" SourceSans SemiBold 30.0 #ece6d8 c
- Text `1050 752 400 27.6` "Hangs in slot 2" Accanthis 24.0 #c9c2b3 c, alpha 0.7

### 08-squad
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Text `44 44 200 28.7` "Sana" Accanthis 25.0 #ddd4c0 l
- Frame `44 78 170 5` rgba(6,6,7,.75)
- Frame `44 78 139.4 5` #8a1713
- Text `44 100 200 28.7` "Daigo" Accanthis 25.0 #ddd4c0 l
- Frame `44 134 170 5` rgba(6,6,7,.75)
- Frame `44 134 57.8 5` #8a1713
- Image `560 190 800 560` sheet_wide
- Text `636 250 300 52.9` "Squad" Accanthis 46.0 #1d1612 l
- Text `636 330 360 35.6` "Ren Kurose" Accanthis 31.0 #1d1612 l
- Text `1036 337 248 25.3` "leads" SourceSans 22.0 #1d1612 r, alpha 0.76
- Frame `636 374 648 1.5` #2a1f18, alpha 0.38
- Text `636 384 360 35.6` "Sana Miyajima" Accanthis 31.0 #1d1612 l
- Text `1036 391 248 25.3` "" SourceSans 22.0 #1d1612 r, alpha 0.76
- Frame `636 428 648 1.5` #2a1f18, alpha 0.38
- Text `636 438 360 35.6` "Daigo" Accanthis 31.0 #1d1612 l
- Text `1036 445 248 25.3` "" SourceSans 22.0 #1d1612 r, alpha 0.76
- Frame `636 482 648 1.5` #2a1f18, alpha 0.38
- Text `636 528 400 35.6` "Sana Miyajima" Accanthis 31.0 #1d1612 l
- Frame `636 570 380 1.5` #2a1f18, alpha 0.7
- Text `636 578 400 23` "Write a name you know" SourceSans 20.0 #1d1612 l, alpha 0.76
- Slice `1066 516 210 66` plate_small
- Text `1066 531.3 210 33.3` "Invite" Accanthis 29.0 #ddd3bd c
- Text `636 644 300 28.7` "Leave the squad" Accanthis 25.0 #1d1612 l, alpha 0.72

### 08b-squad-invite
- The 01 HUD, plus:
- Text `44 44 200 28.7` "Sana" Accanthis 25.0 #ddd4c0 l
- Frame `44 78 170 5` rgba(6,6,7,.75)
- Frame `44 78 139.4 5` #8a1713
- Text `44 100 200 28.7` "Daigo" Accanthis 25.0 #ddd4c0 l
- Frame `44 134 170 5` rgba(6,6,7,.75)
- Frame `44 134 57.8 5` #8a1713
- Image `590 30 740 127` cast_strip
- Text `590 52 740 37.9` "Sana Miyajima" Accanthis 33.0 #1d1612 c
- Text `590 94 740 28.7` "asks you to join their squad" Accanthis 25.0 #1d1612 c, alpha 0.86
- Text `790 170 160 35.6` "Join" Accanthis 31.0 #ddd4c0 c
- Text `970 172 180 32.2` "Turn away" Accanthis 28.0 #ddd4c0 c, alpha 0.75

### 09-leaderboard
- The 01 HUD, plus:
- Image `1420 20 480 560` hanging
- Text `1462 48 200 34.5` "Shinobi" Accanthis 30.0 #c9c2b3 l
- Text `1660 53 196 25.3` "11 here" Accanthis 22.0 #c9c2b3 r, alpha 0.7
- Text `1462 100 190 27.6` "Ren Kurose" Accanthis 24.0 #c9c2b3 l
- Text `1650 103 100 23` "Leaf" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 103 100 23` "Genin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 139 190 27.6` "Sana Miyajima" Accanthis 24.0 #c9c2b3 l
- Text `1650 142 100 23` "Leaf" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 142 100 23` "Chunin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 178 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 181 100 23` "Leaf" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 181 100 23` "Genin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 217 190 27.6` "Ibuki Rai" Accanthis 24.0 #c9c2b3 l
- Text `1650 220 100 23` "Cloud" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 220 100 23` "Chunin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 256 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 259 100 23` "Sand" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 259 100 23` "Jonin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 295 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 298 100 23` "Sand" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 298 100 23` "Kage" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 334 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 337 100 23` "Mist" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 337 100 23` "Genin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 373 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 376 100 23` "Stone" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 376 100 23` "Academy" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 412 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 415 100 23` "Whirlpool" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 415 100 23` "Genin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 451 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 454 100 23` "Snow" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 454 100 23` "Jonin" SourceSans 20.0 #c9c2b3 r, alpha 0.85
- Text `1462 490 190 27.6` "???" Accanthis 24.0 #c9c2b3 l, alpha 0.62
- Text `1650 493 100 23` "???" SourceSans 20.0 #c9c2b3 l, alpha 0.85
- Text `1756 493 100 23` "???" SourceSans 20.0 #c9c2b3 r, alpha 0.85

### 10-settings
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `878 70 700 960` hanging
- Image `330 70 634 941` sheet_plain
- Text `404 140 300 52.9` "Settings" Accanthis 46.0 #1d1612 l
- Text `404 236 300 34.5` "Low graphics" Accanthis 30.0 #1d1612 l
- Text `778 236 100 34.5` "Off" Accanthis 30.0 #1d1612 r, alpha 0.5
- Frame `404 282 474 1.5` #2a1f18, alpha 0.38
- Text `404 298 300 34.5` "No shadows" Accanthis 30.0 #1d1612 l
- Text `778 298 100 34.5` "On" Accanthis 30.0 #6b0f0c r
- Frame `404 344 474 1.5` #2a1f18, alpha 0.38
- Text `404 360 300 34.5` "No combo meter" Accanthis 30.0 #1d1612 l
- Text `778 360 100 34.5` "On" Accanthis 30.0 #6b0f0c r
- Frame `404 406 474 1.5` #2a1f18, alpha 0.38
- Text `404 422 300 34.5` "Outlines" Accanthis 30.0 #1d1612 l
- Text `778 422 100 34.5` "On" Accanthis 30.0 #6b0f0c r
- Frame `404 468 474 1.5` #2a1f18, alpha 0.38
- Text `404 484 300 34.5` "Tips" Accanthis 30.0 #1d1612 l
- Text `778 484 100 34.5` "Off" Accanthis 30.0 #1d1612 r, alpha 0.5
- Frame `404 530 474 1.5` #2a1f18, alpha 0.38
- Text `404 590 200 34.5` "Music" Accanthis 30.0 #1d1612 l
- Image `392 622 498 55.2` stat_bar
- Bar `416.8 641.1 246.6 17.4` bar_fill, tint #77736a, full width 448.4
- Frame `662.4 641.1 2 17.4` #d9cfb8, alpha 0.75
- Text `404 700 200 34.5` "Sound" Accanthis 30.0 #1d1612 l
- Image `392 732 498 55.2` stat_bar
- Bar `416.8 751.1 358.7 17.4` bar_fill, tint #77736a, full width 448.4
- Frame `774.5 751.1 2 17.4` #d9cfb8, alpha 0.75
- Text `1016 112 200 39.1` "Keys" Accanthis 34.0 #c9c2b3 l
- Text `1016 170 300 29.9` "Light strike" Accanthis 26.0 #c9c2b3 l
- Text `1240 170 260 28.7` "M1" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 206 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 213 300 29.9` "Heavy strike" Accanthis 26.0 #c9c2b3 l
- Text `1240 213 260 28.7` "M2" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 249 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 256 300 29.9` "Push" Accanthis 26.0 #c9c2b3 l
- Text `1240 256 260 28.7` "E" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 292 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 299 300 29.9` "Block" Accanthis 26.0 #c9c2b3 l
- Text `1240 299 260 28.7` "F" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 335 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 342 300 29.9` "Dash" Accanthis 26.0 #c9c2b3 l
- Text `1240 342 260 28.7` "Q" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 378 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 385 300 29.9` "Handsigns" Accanthis 26.0 #c9c2b3 l
- Text `1240 385 260 28.7` "Z" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 421 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 428 300 29.9` "First move" Accanthis 26.0 #c9c2b3 l
- Text `1240 428 260 28.7` "G" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 464 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 471 300 29.9` "Second move" Accanthis 26.0 #c9c2b3 l
- Text `1240 471 260 28.7` "V" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 507 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 514 300 29.9` "Third move" Accanthis 26.0 #c9c2b3 l
- Text `1240 514 260 28.7` "C" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 550 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 557 300 29.9` "Break free" Accanthis 26.0 #c9c2b3 l
- Text `1240 557 260 28.7` "X" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 593 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 600 300 29.9` "Training" Accanthis 26.0 #c9c2b3 l
- Text `1240 600 260 28.7` "K" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 636 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 643 300 29.9` "Record" Accanthis 26.0 #c9c2b3 l
- Text `1240 643 260 28.7` "M" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 679 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 686 300 29.9` "Introduce" Accanthis 26.0 #c9c2b3 l
- Text `1240 686 260 28.7` "H" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 722 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 729 300 29.9` "Squad mark" Accanthis 26.0 #c9c2b3 l
- Text `1240 729 260 28.7` "press a key" SourceSans SemiBold 25.0 #d9b469 r
- Frame `1016 765 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 772 300 29.9` "Slot 8" Accanthis 26.0 #c9c2b3 l
- Text `1240 772 260 28.7` "8" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 808 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 815 300 29.9` "Slot 9" Accanthis 26.0 #c9c2b3 l
- Text `1240 815 260 28.7` "9" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 851 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 858 300 29.9` "Slot 0" Accanthis 26.0 #c9c2b3 l
- Text `1240 858 260 28.7` "0" SourceSans SemiBold 25.0 #ece6d8 r
- Frame `1016 894 484 1.5` #c9c2b3, alpha 0.12
- Text `1016 918 484 31` "Reset keys" Accanthis 27.0 #8f887a c

### 11-shop
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `900 86 660 941` hanging
- Image `338 70 634 941` sheet_plain
- Text `412 140 400 52.9` "Village shop" Accanthis 46.0 #1d1612 l
- Text `412 244 300 36.8` "Chakra Paper" Accanthis 32.0 #1d1612 l
- Text `412 281 300 23` "3 left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 248 120 32.2` "500" SourceSans SemiBold 28.0 #1d1612 r
- Frame `412 313 474 1.5` #6b0f0c, alpha 0.95
- Text `412 322 300 36.8` "Kunai" Accanthis 32.0 #1d1612 l, alpha 0.8
- Text `412 359 300 23` "20 left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 326 120 32.2` "40" SourceSans SemiBold 28.0 #1d1612 r, alpha 0.8
- Frame `412 391 474 1.5` #2a1f18, alpha 0.3
- Text `412 400 300 36.8` "Seal Tag" Accanthis 32.0 #1d1612 l, alpha 0.8
- Text `412 437 300 23` "11 left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 404 120 32.2` "120" SourceSans SemiBold 28.0 #1d1612 r, alpha 0.8
- Frame `412 469 474 1.5` #2a1f18, alpha 0.3
- Text `412 478 300 36.8` "Rice" Accanthis 32.0 #1d1612 l, alpha 0.8
- Text `412 515 300 23` "20 left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 482 120 32.2` "15" SourceSans SemiBold 28.0 #1d1612 r, alpha 0.8
- Frame `412 547 474 1.5` #2a1f18, alpha 0.3
- Text `412 556 300 36.8` "Bandage" Accanthis 32.0 #1d1612 l, alpha 0.8
- Text `412 593 300 23` "18 left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 560 120 32.2` "30" SourceSans SemiBold 28.0 #1d1612 r, alpha 0.8
- Frame `412 625 474 1.5` #2a1f18, alpha 0.3
- Text `412 634 300 36.8` "Pills" Accanthis 32.0 #1d1612 l, alpha 0.36
- Text `412 671 300 23` "none left" SourceSans 20.0 #1d1612 l, alpha 0.6
- Text `766 638 120 32.2` "85" SourceSans SemiBold 28.0 #1d1612 r, alpha 0.36
- Frame `412 703 474 1.5` #2a1f18, alpha 0.3
- Text `412 770 200 25.3` "You carry" SourceSans 22.0 #1d1612 l, alpha 0.76
- Text `586 764 300 35.6` "1,240 Ryo" Accanthis 31.0 #1d1612 r
- Image `1110 170 240 316` slip_blank, rot -2.0
- Text `1030 520 410 48.3` "Chakra Paper" Accanthis 42.0 #c9c2b3 c
- Text `1030 580 410 34.5` "500 Ryo" SourceSans SemiBold 30.0 #ece6d8 c
- Slice `1125 640 220 74` plate_small
- Text `1125 656.5 220 39.1` "Buy" Accanthis 34.0 #ddd3bd c
- Text `1010 768 450 29.9` "“Hold it in your hand and it will tell / you what you are made of. / One each, mind.”" Accanthis 26.0 #c9c2b3 c

### 11b-dialogue
- Frame `0 560 1920 520` linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.78) 60%,rgba(0,0,0,.92))
- Text `560 658 800 36.8` "???" Accanthis 32.0 #ddd4c0 c
- Image `470 700 980 150` cast_strip
- Text `470 752 980 35.6` "“You walk like someone who has not slept. Sit, if you are staying.”" Accanthis 31.0 #1d1612 c
- Text `770 874 30 28.7` "1" SourceSans SemiBold 25.0 #d9b469 l
- Text `812 871 400 33.3` "Sit by the fire" Accanthis 29.0 #ddd4c0 l
- Text `770 924 30 28.7` "2" SourceSans SemiBold 25.0 #d9b469 l
- Text `812 921 400 33.3` "Ask about the forest" Accanthis 29.0 #ddd4c0 l
- Text `770 974 30 28.7` "3" SourceSans SemiBold 25.0 #d9b469 l
- Text `812 971 400 33.3` "Walk on" Accanthis 29.0 #ddd4c0 l

### 12-mission-board
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `290 60 1340 914` board
- Image `350 112 520 104` paper_strip, bright 0.93
- Text `388 143 40 39.1` "F" Accanthis 34.0 #6b0f0c c
- Text `448 144 300 35.6` "Clear the refuse" Accanthis 31.0 #1d1612 l
- Text `700 148 120 29.9` "60" SourceSans SemiBold 26.0 #1d1612 r
- Image `598 114 24 24` nail
- Image `364 228 520 104` paper_strip, bright 0.93
- Text `402 259 40 39.1` "F" Accanthis 34.0 #6b0f0c c
- Text `462 260 300 35.6` "Carry water" Accanthis 31.0 #1d1612 l
- Text `714 264 120 29.9` "60" SourceSans SemiBold 26.0 #1d1612 r
- Image `612 230 24 24` nail
- Image `344 344 520 104` paper_strip, bright 0.93
- Text `382 375 40 39.1` "F" Accanthis 34.0 #6b0f0c c
- Text `442 376 300 35.6` "Sweep the streets" Accanthis 31.0 #1d1612 l
- Text `694 380 120 29.9` "80" SourceSans SemiBold 26.0 #1d1612 r
- Image `592 346 24 24` nail
- Image `358 460 520 104` paper_strip, bright 0.93
- Text `396 491 40 39.1` "E" Accanthis 34.0 #6b0f0c c
- Text `456 492 300 35.6` "Mend the antenna" Accanthis 31.0 #1d1612 l
- Text `708 496 120 29.9` "180" SourceSans SemiBold 26.0 #1d1612 r
- Image `606 462 24 24` nail
- Image `340 576 520 104` paper_strip, bright 0.93
- Text `378 607 40 39.1` "E" Accanthis 34.0 #6b0f0c c
- Text `438 608 300 35.6` "Forest patrol" Accanthis 31.0 #1d1612 l
- Text `690 612 120 29.9` "220" SourceSans SemiBold 26.0 #1d1612 r
- Image `588 578 24 24` nail
- Image `360 692 520 104` paper_strip, bright 0.93
- Text `398 723 40 39.1` "D" Accanthis 34.0 #6b0f0c c
- Text `458 724 300 35.6` "The dojo" Accanthis 31.0 #1d1612 l
- Text `710 728 120 29.9` "400" SourceSans SemiBold 26.0 #1d1612 r
- Image `608 694 24 24` nail
- Image `350 808 520 104` paper_strip
- Text `388 839 40 39.1` "C" Accanthis 34.0 #6b0f0c c
- Text `448 840 300 35.6` "Subdue" Accanthis 31.0 #1d1612 l
- Text `700 844 120 29.9` "900" SourceSans SemiBold 26.0 #1d1612 r
- Frame `448 880 80 3` #6b0f0c
- Image `598 810 24 24` nail
- Image `930 84 590 876` sheet
- Image `1212 104 34 34` nail
- Text `1000 170 440 62.1` "Subdue" Accanthis 54.0 #1d1612 l
- Text `1000 240 440 27.6` "Two squads. One mark." SourceSans 24.0 #1d1612 l, alpha 0.76
- Frame `1000 288 440 1.5` #2a1f18, alpha 0.38
- Text `1000 312 440 28.7` "A rogue is hiding outside the walls. / Bring them back breathing. Another / village has sent its own people." SourceSans 25.0 #1d1612 l
- Text `1000 458 200 26.4` "Rank" SourceSans 23.0 #1d1612 l, alpha 0.76
- Text `1140 452 300 35.6` "C" Accanthis 31.0 #1d1612 r
- Frame `1000 498 440 1.5` #2a1f18, alpha 0.38
- Text `1000 516 200 26.4` "Squad" SourceSans 23.0 #1d1612 l, alpha 0.76
- Text `1140 510 300 35.6` "3 of 3" Accanthis 31.0 #1d1612 r
- Frame `1000 556 440 1.5` #2a1f18, alpha 0.38
- Text `1000 574 200 26.4` "Village" SourceSans 23.0 #1d1612 l, alpha 0.76
- Text `1140 568 300 35.6` "Leaf only" Accanthis 31.0 #1d1612 r
- Frame `1000 614 440 1.5` #2a1f18, alpha 0.38
- Text `1000 632 200 26.4` "Reward" SourceSans 23.0 #1d1612 l, alpha 0.76
- Text `1140 626 300 35.6` "900 Ryo" Accanthis 31.0 #1d1612 r
- Frame `1000 672 440 1.5` #2a1f18, alpha 0.38
- Slice `1090 744 260 78` plate_small
- Text `1090 762.5 260 39.1` "Take it" Accanthis 34.0 #ddd3bd c

### 12b-exam-score
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.10),rgba(0,0,0,.45))
- Image `300 80 1320 925` sheet_wide
- Text `420 164 700 66.7` "Chunin Exam" Accanthis 58.0 #1d1612 l
- Text `423 236 600 27.6` "Hosted by the Stone. Year 41." SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `420 316 300 42.5` "Scroll stage" Accanthis 37.0 #1d1612 l
- Frame `420 366 500 1.5` #2a1f18, alpha 0.7
- Text `420 389 260 27.6` "Scrolls held" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `650 384 170 33.3` "2 of 2" Accanthis 29.0 #1d1612 r
- Text `840 386 80 31` "25" SourceSans SemiBold 27.0 #1d1612 r
- Frame `420 430 500 1.5` #2a1f18, alpha 0.38
- Text `420 447 260 27.6` "Reached the tower" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `650 442 170 33.3` "Day 3" Accanthis 29.0 #1d1612 r
- Text `840 444 80 31` "12" SourceSans SemiBold 27.0 #1d1612 r
- Frame `420 488 500 1.5` #2a1f18, alpha 0.38
- Text `420 505 260 27.6` "Squad standing" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `650 500 170 33.3` "2 of 3" Accanthis 29.0 #1d1612 r
- Text `840 502 80 31` "6" SourceSans SemiBold 27.0 #1d1612 r
- Frame `420 546 500 1.5` #2a1f18, alpha 0.38
- Text `660 568 260 44.8` "43 of 50" Accanthis 39.0 #1d1612 r
- Text `980 316 300 42.5` "Duel stage" Accanthis 37.0 #1d1612 l
- Frame `980 366 500 1.5` #2a1f18, alpha 0.7
- Text `980 389 260 27.6` "Won" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `1210 384 170 33.3` "1 of 2" Accanthis 29.0 #1d1612 r
- Text `1400 386 80 31` "20" SourceSans SemiBold 27.0 #1d1612 r
- Frame `980 430 500 1.5` #2a1f18, alpha 0.38
- Text `980 447 260 27.6` "Wounds dealt" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `1210 442 170 33.3` "640" Accanthis 29.0 #1d1612 r
- Text `1400 444 80 31` "9" SourceSans SemiBold 27.0 #1d1612 r
- Frame `980 488 500 1.5` #2a1f18, alpha 0.38
- Text `980 505 260 27.6` "Technique" SourceSans 24.0 #1d1612 l, alpha 0.76
- Text `1210 500 170 33.3` "" Accanthis 29.0 #1d1612 r
- Text `1400 502 80 31` "6" SourceSans SemiBold 27.0 #1d1612 r
- Frame `980 546 500 1.5` #2a1f18, alpha 0.38
- Text `1220 568 260 44.8` "35 of 50" Accanthis 39.0 #1d1612 r
- Frame `420 652 1060 1.5` #2a1f18, alpha 0.7
- Text `420 692 200 46` "Total" Accanthis 40.0 #1d1612 l
- Text `600 676 160 73.6` "78" Accanthis 64.0 #1d1612 l
- Text `720 708 240 26.4` "60 to pass" SourceSans 23.0 #1d1612 l, alpha 0.76
- Image `410 756 820 90.9` stat_bar
- Bar `450.8 787.4 575.9 28.7` bar_fill, tint #a5823f, full width 738.3
- Frame `1025.7 787.4 2 28.7` #d9cfb8, alpha 0.75
- Frame `894 770 3 62` #1d1612
- Text `843 836 100 23` "60" SourceSans 20.0 #1d1612 c, alpha 0.76
- Image `1268 664 210 210` seal, rot -9.0
- Text `1268 862 210 43.7` "Passed" Accanthis 38.0 #6b0f0c c

### 13-learned
- The 01 HUD, plus:
- Frame `0 0 1920 1080` radial-gradient(ellipse 620px 300px at 50% 130px,rgba(0,0,0,.72),rgba(0,0,0,0) 100%)
- Image `912 14 96 126` slip_fire, rot -2.0
- Text `460 142 1000 52.9` "Fire Ball" Accanthis 46.0 #ddd4c0 c
- Text `460 200 1000 29.9` "The fire keeps its shape now. You felt it settle." Accanthis 26.0 #ddd4c0 c, alpha 0.85

### 13b-introduce
- The 01 HUD, plus:
- Text `1300 196 300 32.2` "???" Accanthis 28.0 #ddd4c0 c
- Text `900 560 40 32.2` "H" SourceSans SemiBold 28.0 #d9b469 l
- Text `938 557 320 33.3` "Introduce yourself" Accanthis 29.0 #ddd4c0 l

### 13c-death
- Frame `0 0 1920 1080` #000, alpha 0.8
- Frame `0 0 1920 1080` radial-gradient(ellipse at 50% 46%,rgba(60,6,4,.20),rgba(0,0,0,.85) 72%)
- Image `620 394 680 160` plate, bright 0.62
- Image `620 394 680 160` plate_blood, bright 0.9
- Text `692 417 300 29.9` "Ren Kurose" Accanthis 26.0 #8d867a l
- Text `460 610 1000 54` "The ink runs dry." Accanthis 47.0 #b9b09e c
- Text `460 684 1000 31` "You will wake in the village" Accanthis 27.0 #857e71 c
- Text `460 730 1000 41.4` "12" SourceSans SemiBold 36.0 #b9b09e c

### 13d-character-lost
- Frame `0 520 1920 560` linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.80) 55%,rgba(0,0,0,.94))
- Text `460 756 1000 69` "Ren Kurose" Accanthis 60.0 #cfc5b0 c
- Text `460 832 1000 31` "Genin of the Leaf" Accanthis 27.0 #8f887a c
- Text `460 876 1000 31` "This life is over." Accanthis 27.0 #9b2a22 c
- Slice `800 936 320 78` plate_small
- Text `800 956.2 320 35.6` "Begin another" Accanthis 31.0 #ddd3bd c

### 14-admin
- Frame `500 190 920 700` rgba(17,17,18,.97)
- Frame `500 190 200 700` #0d0d0e
- Text `528 212 150 32.2` "Admin" SourceSans SemiBold 28.0 #d8d5ce l
- Text `1360 216 40 20.7` "F2" SourceSans SemiBold 18.0 #77736a r
- Text `528 283 160 25.3` "Player" SourceSans SemiBold 22.0 #8f8b83 l
- Frame `500 322 200 52` #1d1d1f
- Frame `500 322 3 52` #8f7440
- Text `528 335 160 25.3` "Stats" SourceSans SemiBold 22.0 #e9e4d8 l
- Text `528 387 160 25.3` "Weapons" SourceSans SemiBold 22.0 #8f8b83 l
- Text `528 439 160 25.3` "Jutsu" SourceSans SemiBold 22.0 #8f8b83 l
- Text `528 491 160 25.3` "Server" SourceSans SemiBold 22.0 #8f8b83 l
- Text `736 214 100 23` "Player" SourceSans SemiBold 20.0 #8f8b83 l
- Frame `830 206 300 42` #222224
- Text `844 214 200 25.3` "ren" SourceSans SemiBold 22.0 #d8d5ce l
- Text `1150 215 240 21.8` "Ren Kurose, Leaf" SourceSans SemiBold 19.0 #8f8b83 l
- Text `736 294 200 25.3` "Health" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 304 260 8` #2a2a2c
- Frame `930 304 195 8` #8d8a83
- Text `1204 294 50 25.3` "18" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 288 44 40` #262628
- Text `1276 293 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 288 44 40` #262628
- Text `1330 293 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Text `736 364 200 25.3` "Chakra" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 374 260 8` #2a2a2c
- Frame `930 374 201.5 8` #8d8a83
- Text `1204 364 50 25.3` "31" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 358 44 40` #262628
- Text `1276 363 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 358 44 40` #262628
- Text `1330 363 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Text `736 434 200 25.3` "Strength" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 444 260 8` #2a2a2c
- Frame `930 444 97.5 8` #8d8a83
- Text `1204 434 50 25.3` "9" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 428 44 40` #262628
- Text `1276 433 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 428 44 40` #262628
- Text `1330 433 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Text `736 504 200 25.3` "Dexterity" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 514 260 8` #2a2a2c
- Frame `930 514 151.7 8` #8d8a83
- Text `1204 504 50 25.3` "14" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 498 44 40` #262628
- Text `1276 503 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 498 44 40` #262628
- Text `1330 503 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Text `736 574 200 25.3` "Ninjutsu" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 584 260 8` #2a2a2c
- Frame `930 584 260 8` #8d8a83
- Text `1204 574 50 25.3` "40" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 568 44 40` #262628
- Text `1276 573 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 568 44 40` #262628
- Text `1330 573 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Text `736 644 200 25.3` "Handsign Speed" SourceSans SemiBold 22.0 #d8d5ce l
- Frame `930 654 260 8` #2a2a2c
- Frame `930 654 169 8` #8d8a83
- Text `1204 644 50 25.3` "26" SourceSans SemiBold 22.0 #e9e4d8 r
- Frame `1276 638 44 40` #262628
- Text `1276 643 44 27.6` "-" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `1330 638 44 40` #262628
- Text `1330 643 44 27.6` "+" SourceSans SemiBold 24.0 #d8d5ce c
- Frame `736 736 190 54` #4a3f28
- Text `736 749 190 25.3` "Apply" SourceSans SemiBold 22.0 #efe6cf c
- Frame `942 736 190 54` #262628
- Text `942 749 190 25.3` "Max all" SourceSans SemiBold 22.0 #d8d5ce c
- Frame `1148 736 190 54` #262628
- Text `1148 749 190 25.3` "Reset" SourceSans SemiBold 22.0 #d8d5ce c
- Text `736 822 500 21.8` "Stats saved for Ren Kurose" SourceSans SemiBold 19.0 #8f8b83 l
