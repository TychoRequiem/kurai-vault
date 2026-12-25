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
