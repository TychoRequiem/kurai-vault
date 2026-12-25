---
tags: [game]
status: current
updated: 2026-12-20
---
# Overview

## The game
Kurai: The Return is a Naruto-style Roblox RPG. Players join a village and clan, train, learn jutsu, fight, run missions and squads, and have limited lives.

| | |
|---|---|
| Place id | 18519811112 |
| Universe id | 6275285043 |
| Owner | Group 10611047 |
| Editing | Team Create (edits save to the shared session at once) |
| Live version | Closed test build, published by the owner 2026-12-20. Later Studio work may not be live, see [[HANDOFF]]. |

## A session, start to finish
1. **Join.** `Players.CharacterAutoLoads` is off. The black load menu (`ServerScriptService.LoadMenu.Load`) is copied into the player's screen.
2. **Data loads.** `ServerScriptService.DataStore.Handler` loads the profile through `PlayerData` (see [[systems/data-and-saving]]) into `ServerStorage.PlayerData.<name>`. New players get a random village and clan.
3. **Play.** The server works out the spawn (`ServerScriptService.SpawnResolver`: the village's `ClanSpawn` part, Rogue gets a random `Rogue2-9`), streams the area, spawns the character straight there, and the menu fades out only once the player is standing on ground.
4. **In game.** `StarterCharacterScripts.MiscHandler` (3,000+ lines) runs per character: ranks, effects, respawn teleports. `StarterCharacterScripts.Input` handles sprint and dash.
5. **Leave.** Data saves on leave, on server shutdown and every 5 minutes.

## Where things live
| Area | Location |
|---|---|
| Player data values | `ServerStorage.PlayerData.<player>` |
| Data saving | `ServerScriptService.DataStore` |
| Purchases | `ServerScriptService.Purchases` |
| Webhook URLs | `ServerStorage.Webhooks` |
| Admin panel | `ServerScriptService.DevStuff.ModGuiHandler.AdminPanel` (F2) |
| UI style | `ReplicatedStorage.TOGStyle` |
| Map expansion | `Workspace.MapExpansion` |
| Spawn points | `Workspace.ClanSpawn` |
| Third-party admin | Adonis (`Workspace.Adonis_Loader`) |

## Known world problems
- Spawn points with nothing under them: `Waterfall` ×4 and `Otsutsuki` (players fall forever), `Hatake` (619 studs drop), `Akatsuki` (9 studs up). Waiting on the owner: are these meant to be sky islands?
- The new map regions have no `Workspace.Areas` zones, so the area name shows "Wilderness".

## Related
[[world/map]] · [[world/ui]] · [[overhaul/roadmap]]
