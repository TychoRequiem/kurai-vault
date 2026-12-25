---
tags: [agent, scripts, main, qc]
date: 2026-12-23
---
# Guests are served in the village they live in, main place (2026-12-23)

Code tag `KuraiGuests`. 30 scripts changed, backups `ServerStorage.KuraiCombatOld.<Name>_guests_2026-12-23`. Main saved as v968, not published.
SSS = ServerScriptService, SS = ServerStorage, PI = SSS.PlayerInteraction.

**One place:** `SSS.KuraiTravel.Travel`
- `Travel.Serves(village, stats)`: true in your own village and in the one you live in for now (`HomeByVillage`, else `DefaultHome`).
- `Travel.LivesIn(stats, here)`: the village you count for in work, pay and tax: the board or mine used, else this place, if it serves you; else your home. Rogue, Akatsuki and Sound stay themselves.
- With `HomeByVillage.Sand = "Sand"`, Sand people are no longer served in Leaf, without any other change (tested).
- PlaceRole "Menu"/"All": the name of the shop, board or mine decides; without one, your home.

## Every place that compares villages
| Access: now uses the function | Path |
|---|---|
| Shops, and the line on the shop screen | `PI.Economy.EconomyManager`, `PI.KuraiCounters` |
| Mission board, squad check, one sweeping job per village, tax shown | `PI.MissionQueueSystem` |
| Mission pay and tax: the village whose board gave the slip (attribute `KuraiVillage` on the squad) | `EconomyManager` MissionWon/MissionLost, `SS.Missions` KuraiMissionSpots, Litter, Trash, Water |
| Training board (same result as last round) | `PI.MissionQueueSystem` |
| Squad invitations: people living in the same village may join; not during the Chunin Exams | `PI.PartySystem` |
| Mine and what the ore gives | `SS.Tools.Mining.Pickaxe`, `SS.JutsuTools.Pickaxe`, `PI.MineHandler` |
| Selling ore, and its tax. The old check compared by alphabet; a visitor from elsewhere is now really refused at a village's stand | 6 `Sell Ore` stands in Workspace |
| White Scarf stands | `Workspace.Shops.<5 villages>` |
| Apartments | `PI.Apartments.ApartmentHandler` |
| Markers (U) | `SSS.KuraiPlayers.QoL_Server` |
| The 500 ryo a village pays when a student becomes genin | `MiscHandler` |
| Bank reward for the crate event | `PI.ServerEvents.Events` |

| Identity: left alone | Where |
|---|---|
| **Opponent of a two-squad mission (E, D, C): still another own village.** If guests counted as Leaf here, no such mission could ever start in Leaf | `MissionQueueSystem` queueChanged |
| War, enemies, damage | Conquest, TagHumanoid, DamageService, Grip, Throwables, ExplosiveTag, Jutsus, JutsuTools, two-squad missions, Kill_Brick, DataStore.Handler |
| Kage, treasury window, gift to your own village, `PaidToEco` | KageChair, EconomyGui, ToEco, EconomyManager |
| Looks | AppearanceHandler, MiscHandler clothing, Wardrobe, Flak, masks, kunai, HUD, player list, creator |
| Spawn point, friendship time, bingo book, Sound gates | SpawnResolver, Respawn, Friendship, BingoDataHandler, Tools |
| NPCs: `Hooks.Standing` calls a Stone person in Leaf "guest". Only picks the greeting, refuses nothing (read only) | KuraiNPC |
| Dead code | MiscHandlerBROKEN, TagHumanoidBACKUP, EconomyGuiOld, root `White Scarf`, missions Rats and Pixel |

No village check exists in: barber, campfire, public kitchen, crafting plates, furnace.

## Test by script (the saved conditions, made-up players)
y = served. Same result for shop, shop screen, scarf, board, rank F slip, apartment and mine.

| Place | Leaf | Sand | Mist | Cloud | Stone | Rogue |
|---|---|---|---|---|---|---|
| Leaf | y | y | y | y | y | no |
| Sand | no | y | no | no | no | no |
| Mist | no | no | y | no | no | no |

- Training board and Sell Ore: same, but Rogues may, as before.
- Menu and All with a Leaf board: same as Leaf. All with a Sand or Stone board: only that village's own people.
- Squad Stone + Leaf in Leaf: allowed. Stone + Rogue: "Your squad is from two villages."

## Playtest in main (PlaceRole Leaf, Stone character, saving off, test floors)
- Shop: kunais bought, 1000 to 928 ryo, 5 kunais; the tax went to Leaf, Stone's bank unchanged.
- Board: "Sweep the streets" taken with E and finished: 928 to 982 ryo, 6 tax to Leaf, Stone unchanged.
- Stove: opens by click (the saved script of last round now ran), lists only Grilled Fish, made with the Make button from two fish.
- No script errors. Newest version of the owner's record is still 23 Dec 01:32:43. PlaceRole Menu and SaveInStudio true are back, lock gone.
- Stand-ins: ryo, two fish and three litter spots were given; the broom was swung by script.

## Kitchen
Shows only dishes whose tool and ingredients exist, worked out at first use, so a dish appears by itself once its tools exist.
Remains: **Grilled Fish**. Hidden, since neither dish nor ingredients exist (only Fish does): Soup, Sushi Platter, Kebab, Spicy Fried Rice, Curry Rice, Pizza, Cheeseburger, and the two with Lao Gan Ma.
The window no longer opens with "Big Recipe Name" and a Make button (changed after the playtest, only run on a copy).

## Studio guards
`SSS.KuraiProgress.Purchases` (only the receipt line) and `SS.JutsuTools.Hijack.Jutsu` (three writes) skip writing in Studio. Read and compiled, not triggered.

## To do in Leaf, Sand and Mist
1. Packages: **KuraiTravel first** (without it the new shops, boards and missions stop with an error), then PlayerInteraction, Missions, KuraiPlayers, KuraiProgress, MiscHandler, Tools, JutsuTools.
2. By hand, not in a package: the script in every `Sell Ore` stand and in `White Scarf | $1500`, copied from main.
3. PlaceRole must be the village's own name.

## Not proven
Real village places; two real players (invitation, mixed squad, two-squad mission); mine, Sell Ore, apartment, markers, genin payment and crate reward in play; a Rogue in play.