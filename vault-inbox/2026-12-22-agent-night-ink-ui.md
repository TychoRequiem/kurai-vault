# Night ink UI in Studio (updated 2026-12-23)

Sheets: `ui-v3/main-menu-2026-12-22.jpg`, `ui-v3/night-ink-round2-2026-12-23.jpg` (round 1: `night-ink-in-studio-2026-12-22.jpg`). Real captures, sample data. Judged in Edit, **not play-tested**. PC only.

## Screens
All: built, looked at, fixed, looked at again, unless noted.

| Screen | Where | State |
|---|---|---|
| Main menu: the plate scene, your own character on the stone in the clothes chosen on the Clothing screen; complete without one | `ServerScriptService.KuraiPlayers.LoadMenu` (`Look`, `Load.Title`, `Load.Gritty`, `Load.Frame.Scene`) | ok |
| Bars, hotbar, ryo menu, Pack | `StarterGui.Main` | ok, also on bright sky at 1366x768 |
| Record | `KuraiPlayerMenu` | ok |
| Jutsu, hand signs, cooldowns | `KuraiClassUI` | ok |
| Squad page and rows | `Squads` | ok |
| Settings | `TopBar` | ok |
| Clothing: mix pieces, colours, looks, three outfits, own village and rank | `KuraiWardrobe`, server `KuraiClothing.Wardrobe` | ok with the live catalogue; real wearing and saving only in play |
| Talking window, centre question | `ReplicatedStorage.KuraiInk.Dialogue`, `Prompts` | ok |
| Place name, notices, name list, hit count | `AreaGui`, `MessageFrames`, `Leaderboard`, `ComboCounter` | ok |
| Mission text, countdown (left-aligned, "Time left 42") | `StarterPlayerScripts.LocalF` templates | ok |
| Merchant | `KuraiWorld.GlobalEvents.Events.Merchant.MerchantGui` | look ok, its code is broken (below) |
| Fallen | `KuraiClient.QoL_DeathScreen` | ok |
| Hunted mark, "Mortal danger", landmarks | `BountyHud`, `KuraiClient.QoL_*` | ok with test values |
| Shop counter, mission board | `ReplicatedStorage.KuraiInk.Counter` | ok; **nothing in the game opens them yet** |
| Economy (2), Alert, Bingo Book, Kitchen, Contract, 4 training screens, Meditate and Focus, Hunt, AkatTarget | script `InkLook` in each, look from `KuraiInk.Skin` | seen: all except EconomyGui1, ChakraControl, Focus, AkatTarget, which share the same code |
| Spare name screen | `ChooseName.NamePicker` + `InkLook` | ok |
| Posture bar | `StarterCharacterScripts.KuraiPostureBar` | ok as a flat copy; above a player only in play |
| Old `StarterGui.Shop` frames | `Shop` | fonts and ink only; nothing opens it |

Sizes seen: 1920x1080 all; 1366x768 HUD, talk, Clothing, shop, board, trainings, notice; 3440x1440 menu, HUD, Record, Squad, Jutsu, Clothing; 1000x640 Settings, Jutsu, Clothing. Not seen: 2560x1440 (same shape as 1080p, scales by 1.33), a night scene (only a dark backdrop).
Villages seen: Leaf, Sand, Mist, Cloud, none. Stone and Whirlpool too.

## Live data
Village, name, clan, rank, title, stats, ryo, items, jutsu, squad, killer and settings come from the game's existing values and remotes. Left out because nothing is behind them: Records, Settings and Credits on the main menu. Accent and mark follow the saved village; rogue or no village = grey, no mark.

## KuraiInk, for other agents
`local Ink = require(ReplicatedStorage.KuraiInk)`, client only.
- `Ink.notice(text, seconds, {Small=})`; `Ink.goTo("Pack"|"Record"|"Clothing"|"Jutsu"|"Squad")`
- `Ink.screen(gui, {...})` full menu; `Ink.fit(gui)` scales an existing gui; `Ink.freeMouse(key, on)`
- `Ink.text, button, key, row, meter, stroke, rule, mark`; `Ink.village()`, `Ink.onVillage(fn)`

**Talking (NPC agent):**
```lua
local Dialogue = require(ReplicatedStorage.KuraiInk.Dialogue)
Dialogue.open({ speaker = "Old Hachiro", text = "Gate closes at dark.",
	answers = { "Give your name", { text = "Buy a tag", off = true } },
	onAnswer = function(index, answer) end, onClose = function() end })
local index = Dialogue.ask({ text = "...", answers = { "Yes", "No" } }) -- waits; nil if closed
```
Call `open` again for the next line. `centre=true` middle of the screen, `hold=seconds`, `careful=true` for questions in a fight (no number keys, mouse stays locked). `Dialogue.close()`, `.isOpen()`, `.changed`.

## Item pictures
Made live from the real model. Order: `KuraiItemLooks` with the Tool's name in `Items`, else the Tool's own parts, else the name in words.
- Names only: jutsu tools without parts. Paper Bombs (a jutsu) shows the paper tag `KuraiItemLooks.SealTag`. The game has no Bandage item, only worn arm wraps; it was a made-up sample.
- Real but weak models: Sealed Beast (white square), EyeTemplate (white ball), Scoopinator. Raijin Kunai Throw points down.
- Optional attributes on the biggest part: `IconTip`, `IconFocus`.

## Clothing screen
- Data: `KuraiWardrobeNet.List / Wear / SaveOutfit`. Checked in Edit against the server's own `Check` for Leaf student, Sand genin, Stone chunin and a rogue: 71 combinations, 0 refused.
- Sleeves and trouser legs: the preview takes them from `KuraiWardrobeNet.Kit` by the names in `Kit`, tinted with `Over`; `Hides` leaves out what lies under a coat. Both fields are in `Wardrobe.List` now. New pieces need nothing on the screen's side.
- The main menu reads the same record (`LoadMenu.Look`), so it shows the clothes the player chose.
- Open it from a tailor: `Ink.goTo("Clothing")`.

## Shop counter and mission board
```lua
local Counter = require(ReplicatedStorage.KuraiInk.Counter)
Counter.shop({ Title=, Line=, Ryo=, Note=, Goods={ {Id=,Name=,Item=tool,Price=,Left=} }, OnBuy=function(id, count) return ok, left, ryo end, OnClose= })
Counter.board({ Title=, Line=, Slips={ {Id=,Rank=,Name=,Words=,Reward=,Extra=,With=,Allowed=,Place=,Village=} }, OnTake=function(id) return ok end, OnClose= })
```
`Place` = `Gate`, `Street`, `Town` or `Outside`: a picture of that place in the player's own village (`Village` for another one). Pictures exist for Leaf, Sand and Mist (`Ink.Places`, made by `ui-v3/ink_drawings.py`); other villages show the large rank letter.
The server must check price, stock, rank and distance itself.
Old windows: `require(KuraiInk.Skin)(gui, { Panel=, Title=, Act={}, Blot={}, Hide={}, Leave={}, Mouse=true, Large=true, Sign="keys"|"rest" })` (Large and Sign: the trainings, with a hand sign per key); their own scripts stay as they were.

## Open and close check (script, Edit, 23 Dec)
Real `KuraiInk` and views with a stand-in player: 6 menus closed with Esc, all 30 changes from one menu to another, shop and board (also over an open menu), talking window, notice, 14 old windows. 0 faults: one screen at a time, hud back, no blur, shade, keys or free mouse left. Not covered: the Controllers with live data, the main menu.
Old windows (Economy, Kitchen and so on) close with their own button, not with Esc.
Small text is never under 22 design pixels now (`LEAST` in `KuraiInk`). Record, Jutsu, Squad and Settings got 1 to 3 pixels larger there and were not looked at again.

## Packages needing a new version
Main, KuraiPlayerMenu, KuraiClassUI, AreaGui, ComboCounter, Prompts, Squads, Leaderboard, TopBar, BountyHud, Shop, KuraiServerInfo, QoL, KuraiClient, `StarterPlayerScripts.StarterPlayerScripts`, KuraiPlayers, KuraiWorld, StarterCharacterScripts, and the ones holding the windows with `InkLook` (PlayerInteraction, ServerStorage Trainings, Jutsus, Contract).
Not packages, copy by hand: KuraiInk, KuraiWardrobe, KuraiItemLooks, MessageFrames.
The ink images belong to the owner's user account, not the group. If they stay blank in play, check that first.

## Left alone
- `Merchant` script: uses `eyes`, `LogModule`, `chosedeyes` and `DataHandling.DataManager`, which do not exist. Not repaired, as agreed.
- Never opened by the game: EconomyGuiOld, `ServerStorage.Trainings.Trainings`, SkillTree (off). Old look.
- `InkLook` under `Input...HandsignTraining` is a new child; the Input script itself is untouched.

## Check in the playtest
| Do | Should see | If not |
|---|---|---|
| Join with a character | your own character in lantern light, name, village, last place | `LoadMenu.Look`, `Load.Title` |
| Join without one, then create one | KURAI plate only, then your character | `LoadMenu.Look` |
| Clothing: mix, change colour, Wear, keep in First to Third outfit, rejoin | the same clothes on you, on the main menu and in the list; refused in a fight | `KuraiWardrobe.Controller`, `KuraiClothing.Wardrobe` |
| Each old window in the table above | opens, buttons work, chosen row gets a stroke | `KuraiInk.Skin`, its `InkLook` |
| Block until the guard breaks | thin gold bar beside you, red when broken | `KuraiPostureBar` |
| Press Enter the village | menu gone, no blur left | `Load.Gritty` |
| Get hit, use chakra, drop ryo | bars and numbers follow | `Main` |
| `~`, M, K, then the words at the top | Pack, Record, Jutsu, Squad with your values; one open at a time | `KuraiInk` (`goTo`), the gui's `Controller` |
| Esc in each menu | it closes; Roblox's own menu opens too, that cannot be stopped | `KuraiInk`, `GuiService.MenuOpened` |
| Shift lock or first person, open and close a menu | mouse free, then locked again | `KuraiInk.freeMouse` |
| Hover and press words, rows, items | brighter with a line, dims while pressed | `Ink.button`, `Main.Inventory.Gritty` |
| Drag an item to a slot, search in Pack | same as before | `InventoryHandler`, `Gritty` |
| Practise and use a move; get into combat in the menu | move learned; menu closes, hotbar stays | `KuraiClassUI.Controller` |
| Squad: ask, join, send away, leave | question in the middle, rows at the left | `Squads`, `Prompts` |
| Settings: each switch, music, slot keys, Reset | saved after rejoin; Reset counts down | `TopBar`, `QoL_Reset`, `QoL_Music` |
| Walk between places; take a mission | place name; mission text at the right | `AreaGui`, `LocalF` |
| Talk with answers while on a mission | mission text steps aside, returns after; 1 to 9 do not switch hotbar | `KuraiInk.Dialogue` |
| Be hunted; die | hunted line; who struck you, wait time | `BountyHud`, `QoL_DeathScreen` |
| Change village | accent and mark change without rejoin | `Ink.follow` |

## Undo
`ServerStorage.KuraiCombatOld.<Name>_nightink_2026-12-22`. Backup guis are off; attribute `WasEnabled` holds the old state. LoadMenu, KuraiInk and KuraiWardrobe go together.
Side effect: at 23:07 I minimised the shared Studio window for a few seconds by mistake; the restore changed which window was in front.
