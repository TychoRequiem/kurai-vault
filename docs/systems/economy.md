---
tags: [system]
status: current
updated: 2026-12-20
---
# Economy

> Status: Works, money exploits mostly fixed 2026-12-20; several P1 bugs open (shop double charge, Sell Ore, dead Merchant event). Last updated 2026-12-20. Source: [[reviews/economy-review]].
>
> **Newer than this page:** [[remote-audit-changes]] · [[HANDOFF]]

## What it does
Players earn Ryo from missions, selling ore and codes, and spend it in village shops and on style trainers (5,000 Ryo per dialog text). Each village has its own Bank, shop tax, mission tax and shop stock. Shop tax and mission tax flow into the village Bank. Wars move half of the loser's bank and stock to the winner. Robux purchases (developer products) are handled by one script.

## How it works
| Piece | Where | Role |
|---|---|---|
| Ryo value | `ServerStorage.PlayerData.<name>.Currency` | The player's money, saved by [[data-and-saving]] |
| Village economy | `ServerScriptService.PlayerInteraction.Economy.EconomyManager` (778 lines) | Per-village Bank, taxes, stock, wars; shops built at lines 312-590 |
| Village values | `ReplicatedStorage.EconomyInfo.Villages.<v>` | ShopTax, MissionTax, MineLevel, Bank, Anbu, Enemies, Allies, Warred, Wipe, Cooldowns, Items (stock 20 each) |
| Shop price | `EconomyManager:402-471` | Price = sell price + shop tax %; tax goes to the Bank |
| Mission pay | `_G.MissionWon` `EconomyManager:595-717` | Pays Ryo, takes tax for the Bank |
| War loot | `_G.AddWarXP` `EconomyManager:756-774` | Half the loser's bank and stock moves |
| Sell Ore | `Workspace."Sell Ore".Script` (+ copies in `MineStuff.Mist.Craft`) | Pays 25/40/55/70/85 minus tax |
| Codes | `ServerScriptService.Code` | Chat `!code SORyo` = 2500 Ryo, once per player |
| Wallet Swipe | `ServerStorage.Tools["Wallet Swipe"].Script` and `StarterPack.Grip.Grip.Script:515-534` | Steals Ryo (with the skill: all of the victim's Ryo; without: 1/4, victim keeps 1/3) |
| Purchases | `ServerScriptService.Purchases` (new) | The one receipt handler, 11 products |
| Merchant event | `ServerScriptService.GlobalEvents.Events.Merchant` | Meant to spawn every 1200-1600 s; broken |
| Ryo menu | `StarterGui.Main.HealthBar.Main.Money.Button.MainHandler:31,53` | Drop and Send To Eco buttons |

Changes to village values are saved and also broadcast to other servers (`ECONOMY_VALUE_UPDATE`); see [[data-and-saving]]. Rogue and Akatsuki shops have 999 stock, are not saved, and Akatsuki items cost 0. The shop checks price, village and rank on the server, so the client cannot set prices.

## Data it uses
- `Currency` (Ryo), `PaidToEco` (tax a player paid to their own village).
- Village values listed above, kept per village.
- `UsedCodes` folder (which codes a player already used).

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Drop / Send To Eco had no server check (negative amounts could mint Ryo). Now whole number, > 0, <= player's Ryo | P0 | Fixed 2026-12-20 (playtest verified) |
| 2 | Three competing receipt scripts (`ThingsForBean:8`, `DeveloperProducts:25`, `Dialouge Server Thing`), no duplicate protection | P0 | Fixed 2026-12-20. One handler `ServerScriptService.Purchases`, 11 fixed products, PurchaseGranted only after the grant, dedupe by PurchaseId (DataStore "ProcessedReceipts"), unknown ids not granted. Old scripts are stubs |
| 3 | Clan reroll purchase was buggy | P1 | Fixed 2026-12-20: uses the game's own `clanModule.chooseClan` |
| 4 | Cosmetic Scroll grant did not work | P1 | Fixed 2026-12-20 (looks in `ServerStorage.Scroll`) |
| 5 | Product 1226991600 "HardCode" tool does not exist anywhere | P1 | Open |
| 6 | Granted Cosmetic Scroll errors on pickup ("Packages is not a valid member of ReplicatedStorage"), existed before | P1 | Open |
| 7 | Hard-coded webhook URLs in source (5 in this area) | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`). Owner must still rotate them in Discord |
| 8 | Wallet Swipe takes a client-sent amount, handlers stack (`ServerStorage.Tools["Wallet Swipe"].Script:60-64`) | P0 | Fixed 2026-12-20 (one handler per tool, only the swiper can confirm, amount capped at the target's Ryo; not playtested) |
| 9 | Gourd shop branch has no `return`, so the player is charged twice and stock drops twice (`EconomyManager:402-425`, `457-471`) | P1 | Open |
| 10 | `Wipe` value shares the save key with `Enemies`, so one overwrites the other (`EconomyManager:283`) | P1 | Open |
| 11 | Merchant event requires scripts that do not exist; the spawn loop has no error guard, so the first run kills ALL global events (`EventSpawnHandler`) | P1 | Open |
| 12 | Sell Ore: "has ore" check always empty, sells one ore per click, ignores held tool, `<` compare on a string (`Sell Ore.Script:44-56,71,82`) | P1 | Open |
| 13 | MissionWon: tax carries from member to member, Bank gets one tax only, errors if a member or the leader left (`EconomyManager:654-659,714-715`) | P1 | Open |
| 14 | Any error in shop building (e.g. missing Backpack, `EconomyManager:368-570`) leaves the shop unclickable for everyone | P1 | Open |
| 15 | Publish to other servers is not error-protected, so a throttle error can skip the save (`EconomyManager:192`) | P1 | Open |
| 16 | `Code` script: new chat connection each respawn, Rank code ignores the rank cap, booster list matches nobody (`Code:217-236`) | P2 | Open |
| 17 | Ryo menu text input: `tonumber` before digit check (`MainHandler:39`); hard-coded username raises the cap (`:44`) | P2 | Open |
| 18 | Free "DataReset" and "RESPAWN"/"REROLL" prompts can be fired by any client (`Dialouge Server Thing:6-9`) | P2 | Open |
| 19 | One save and one broadcast per change, no batching; slow shop load at start (about 290 reads) | P2 | Open |
| 20 | Wallet Swipe with the skill takes 100% with no cap | P2 | Open (design) |

## Overhaul: questions for the owner
- Should Wallet Swipe steal everything, or a capped share, and only from players in combat?
- Should shop stock be shared by everyone (one player can empty it) or limited per player with a restock timer?
- Is the Merchant event worth rebuilding, or should it be deleted?
- What should Ryo be spent on to stop it piling up (no cap or inflation control exists today)?
- Do you want the "HardCode" product removed, or should the tool be built?
- Should the Drop and Send To Eco limits (25-1000 and 25-450, with cooldowns) stay as they are?
- Should the several Sell Ore copies become one?

## Not reviewed yet
Aero `Data` module internals, style trainers' server-side purchase code (not located), MineLevel economy, the Anbu hit flow, runtime behaviour of the war transfer.

## Related
[[data-and-saving]] · [[clans-and-villages]] · [[npcs-and-missions]] · [[admin-and-security]] · [[progression]] · [[squads-and-social]]

See also: review [[reviews/economy-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
