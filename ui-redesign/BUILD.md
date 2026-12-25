# UI redesign: build sheet
**Idea:** your headband is your HUD (steel plate, village cloth), wet black ink is what is happening now, a scroll is anything you read, a red seal is anything you confirm.
Exact position, size, colour, font and text of every element: `layout.json` (1920x1080 px, painter order = ZIndex). Generate the Studio UI from it. Look: `screens/`, motion: `hud-casting.mp4`.

## Colours
Ink `#15100E` · Ink2 `#2B211C` · Muted `#6A5543` · Paper text `#F1E2C2` · Paper tile tint `#FCE8C0` · Orange (accent) `#F26A1B` · Vermilion (confirm, selected) `#C9281C` · Gold (keys, Ryo) `#F5B62B`
Health `#E5301C`, lost-health lag `#FFE3A8` · Chakra `#2C8DEB` · Posture gradient `#FF6A1B > #FFE9A8 > #FF6A1B`
Fire `#F0501E` · Wind `#58C79A` · Lightning `#FFD21F` · Earth `#B5793C` · Water `#2F8FE0` · Unknown `#8A7B69`, always "???"
Leaf `#C8322A` · Sand `#D9A93A` · Mist `#5C8FB8` · Cloud `#8C93A8` · Stone `#A87648` · Whirlpool `#D65A3C` · Snow `#A9CBE0` · Rogue `#4A4550`

## Fonts (mock-ups were drawn with the same font files from the installed Roblox client)
| Use | Roblox font | TextSize at 1080 |
|---|---|---|
| Titles, buttons, status | `Enum.Font.Bangers` | 88 title, 60-100 button, 28-32 status |
| Numbers, key caps, selected rows | `Oswald.json`, Bold | 40 health, 27 chakra, 72 cooldown |
| Labels, names, lists | `Enum.Font.Oswald` | 25-38, never below 20 |
| Inner voice, speech, hints | `Enum.Font.Kalam` | 28-50 |

Sizes assume TextSize = line height; check one label in Studio first. Text over the world always gets a UIStroke in Ink, 2-3 px. No Bangers for digits (its 7 reads as 1). Kanji are images, never text.

## Assets (`assets/`, 30 PNGs, 1.4 MB, all original). All greyscale: tint with ImageColor3
| File | Size | Use |
|---|---|---|
| steel_plate | 768x192 | 9-slice `Rect(72,60,696,132)`, SliceScale .60 HUD, .46 record. Tint `#DCE3EA` |
| paper_sheet | 512 | 9-slice `Rect(64,64,448,448)`, scale .2-.5. Slips, cards, active slot |
| seal_solid / seal_frame | 192 | 9-slice `Rect(36,36,156,156)`, scale .25-1.1. Stamp / tick box, selection frame |
| scroll_rod | 96x512 | 9-slice `Rect(0,74,96,438)`, scale .72, 68 px wide. Tint `#D2422C` |
| paper_tile / silk_tile | 512 / 128 | ScaleType Tile, TileSize 512 / 88 px. Scroll leaf / mounting in village colour |
| brush_slab | 1024x256 | Titles (orange copy under ink copy, -2.5 deg) and buttons. Stretch |
| brush_swath | 1024x160 | Rows, hotbar, status, speech. Stretch. Keep text out of the last 14% |
| brush_line / brush_ring / brush_slash | 1024x32 / 512 / 1024x256 | Dividers and sliders / hold ring / cast success |
| ink_blot / ink_splat / ink_mist | 256 / 512 / 1024x256 | Icon and sign backing / failure, learned, death / title and death |
| bar_fill / bar_edge | 512x64 / 64x128 | Bar body / torn front edge (width = half the bar height) |
| cloth_tail | 512x128 | Headband cloth in village colour. Mirror for the left side |
| halftone / speed_lines / sun_disc | 512x256 / 1024x576 / 512 | Scroll corner / menu backdrop and hit flash / title, creation, death |
| icons_main | 1024, 4x4 of 256 | fire wind lightning earth / water ? tai ken / nin gen med fuin / emblem ryo lock check |
| icons_items | 768, 4x4 of 192 | katana kunai scroll rice / pill bandage chakra-paper tag / gourd bomb herb shuriken / vial map wood gloves |
| icons_ui | 640x960, 4x6 of 160 | gear close arrow flag / knock sealed combat starve / mouse music diamond plus / person bow male female / health chakra strength dex / ninjutsu handsign - - |
| icons_villages | 1024x512, 4x2 of 256 | sand mist leaf cloud / stone whirlpool snow rogue |
| icons_signs | 1024x512, 4x2 of 256 | sign 1-4 / 5 6 mouse palm |
| kanji | 1024, 4x4 of 256 | fire wind lightning earth / water tai ken nin / gen med fuin ryo / dark death pass duty |
| wordmark_kurai / title_figure / title_roofs | 1024x400 / 512x640 / 1024x560 | Load menu only (roofs and sun also in creation) |

Rules: atlases use ImageRectOffset + ImageRectSize. Mirror with a negative ImageRectSize.X. Upload once, put the ids in one ModuleScript, preload the HUD set only. Load title art in the load menu and destroy it after spawn.

## Layout and small screens
- One UIScale per ScreenGui = `clamp(min(vw/1920, vh/1080), .62, 1.25)`, updated on ViewportSize change only. All offsets below are at 1080.
- **HUD** anchor (.5,1), 1230x320: status 768, posture 821, plate 836-954, hotbar 962-1076. **Cooldowns** anchor (0,1). **Leaderboard** anchor (1,0). **Squad** anchor (0,0) at y 162. **Casting row** anchor (.5,1), centre y 696.
- Menus: anchor (.5,.5), scale to fit 94% of the screen. ScrollingFrame for lists that overflow.
- Below 1100 px wide: hide `/ max` numbers and the cloth tails' second layer, leaderboard shows 3 rows, move cooldowns above the HUD. Below 800 px: hotbar shows 5 slots.
- Touch: G/V/C blots and sign tiles become the buttons (at least 64 px).

## Behaviour
- Hidden at rest: posture at 0, IN COMBAT outside combat, status with no state, cooldowns at 0, casting row outside Z mode.
- Bars: a Frame with ClipsDescendants, `bar_fill` inside at full bar width, `bar_edge` outside at the end. Tween the clip width and the edge together.
- **Roblox does not clip rotated objects.** Keep every clip and its children unrotated; tilt only unclipped art.
- IN COMBAT: ink swath, red copy in a clip whose width = time left. One linear tween per hit.
- Class cooldown: orange blot in a bottom-anchored clip, one linear tween on height. Number updates once a second.
- Headband plate shows your village mark; Rogue shows the broken plate.
- Leaderboard and overhead names: unknown people are "???"; only the village and rank show. Fully unknown rogues show "???" for all three.
- Lightning is yellow everywhere. Main stats are vermilion with an orange bar; at cap they get the MAX seal.

## Tweens (TweenService only, no per-frame code)
| Event | Motion |
|---|---|
| Damage | fill .12 s Quad Out; lag bar waits .4 s then .35 s; plate shakes 9-12 px for .3 s; speed_lines red, .25 to 1 transparency in .4 s |
| Combat starts | tag UIScale 1.7 to 1, .2 s Back Out |
| Posture | width .1 s; full = flash paper, then fade .3 s |
| Z mode | brush_line grows from the left, .25 s Quad Out |
| Sign | tile UIScale 1.75 to 1 and turns 22 deg into place, .17 s Back Out |
| Cast works | brush_slash wipes left to right .16 s (tween Size.X and ImageRectSize.X), row rises 46 px and fades .28 s |
| Cast fails | last tile and splat red, row shakes 10 px x3 in .25 s, fades .35 s |
| Menu opens | rods start together at the centre and part, leaf width follows, .32 s Quart Out; title slab wipes in .16 s. Closes in .18 s |
| Seal, tick, MAX, PASSED | UIScale 1.6 to 1, .16 s Back Out |
| Learned | swath wipes .25 s, splat pops, holds 3 s, fades .6 s |
| Death | blots scale 0 to 1 from the corners .9 s, sun fades in .5 s |

## What each screen replaces
| Screen | Existing Studio UI |
|---|---|
| 01 HUD | `StarterGui.Main.TOGHud` + `Extras`, Ryo menu, IN COMBAT tag, `Inventory.InventoryHandler.Tool` (slot + Color/SageColor meter) |
| 02 Casting, cooldowns | `StarterGui.KuraiClassUI.View`: Sequence, Cooldowns, JutsuCooldowns (Controller unchanged) |
| 03 Load menu | `ServerScriptService.LoadMenu.Load` |
| 04 Creation | `PlayerInteraction.ChooseName.NamePicker` (name, max 10, + gender; village and clan stay rolled) |
| 05 Record (M) | `StarterGui.KuraiPlayerMenu.View` |
| 06 Training (K) | `KuraiClassUI.View`: Training |
| 07 Pack | Inventory backpack window |
| 08 Squad | `StarterGui.Squads` (invite scroll replaces the Roblox notification, needs a small script change) |
| 09 Leaderboard | current leaderboard rows |
| 10 Settings | `StarterGui.TopBar.Settings` (most keys shown are new; only 8, 9, 0 rebind today) |
| 11 Shop, dialogue | village shop UI, `DialogMain` |
| 12 Missions, exam | `Workspace.MissionBoard` UI; exam score screen is new (sample scoring) |
| 13 Learned, introduce, death | `KuraiClassUI` Thought, `KuraiIntroClient` prompts, `Misc.Respawn` countdown |
| 14 Admin | `DevStuff.ModGuiHandler.AdminPanel` |

Rebuild: `src/` needs Python (Pillow, numpy, OpenCV), Node and Edge; set env `S` to a temp folder, then `python build_all.py`. Backdrops are mock scenery, not game assets.
