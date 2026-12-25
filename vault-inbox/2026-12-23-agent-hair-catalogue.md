---
tags: [hair, npc, creator]
date: 2026-12-23
---
# All hair from the Roblox catalogue (Main, 2026-12-23)
Replaces [[2026-12-23-agent-hair]]. Picture: `world-art/hair/hair-catalogue-2026-12-23.jpg`. Code tag `KuraiCatHair`.

**How it works:** one module for everything: `ServerScriptService.PlayerInteraction.KuraiCreator.Hairs`. It loads a style once per server by catalogue number (`Players:CreateHumanoidModelFromDescriptionAsync`, then `InsertService:LoadAsset` as second way), three tries, at most 9 seconds, and keeps it to clone. If a style cannot be had, one of the same length is worn; a failure is not remembered. The colour lies over the style's own texture (`SpecialMesh.VertexColor`), so the lightest version of each style was chosen.
**List:** `KuraiCreator.Options.Hair` (44). Characters save the catalogue number, townspeople use the place in the list: only add at the end. `Options.HairWas` gives the 20 earlier saved numbers their new style; no record is rewritten.

| Place | Catalogue id | Style | Place | Catalogue id | Style |
|---|---|---|---|---|---|
| 1 | 86959646078374 | short, swept | 23 | 136623612959352 | side parted |
| 2 | 6310034213 | side locks | 24 | 90544979620728 | blown back, spiky |
| 3 | 6310161559 | short spikes | 25 | 18129484136 | long and wild |
| 4 | 6413027208 | swept up | 26 | 7030676445 | loose updo |
| 5 | 94251922236394 | loose bun | 27 | 7773806690 | tied high, long tail |
| 6 | 10078796986 | knot | 28 | 15090020644 | wolf cut |
| 7 | 6068544358 | long loose | 29 | 7145042398 | mullet |
| 8 | 12530900017 | long with fringe | 30 | 8918388030 | long, tied low |
| 9 | 14582430120 | low ponytail | 31 | 90719155330364 | shaved |
| 10 | 12931231473 | high ponytail | 32 | 11925544196 | locs |
| 11 | 11062164489 | two braids | 33 | 12643345143 | afro |
| 12 | 8089294103 | bob | 34 | 13743113117 | combed back, grey |
| 13 | 14618910442 | long side parting | 35 | 15703126365 | layered bob |
| 14 | 14705118656 | messy spikes | 36 | 4995766995 | round, short |
| 15 | 90575145023911 | locs tied back | 37 | 15871223103 | long waves |
| 16 | 8918822588 | undercut | 38 | 10350795360 | full high ponytail |
| 17 | 11523845012 | curls | 39 | 14065642844 | one low braid |
| 18 | 7062104408 | slicked back | 40 | 15236259462 | two high buns |
| 19 | 9057573611 | small topknot | 41 | 13445653948 | two low buns |
| 20 | 7611004838 | receding | 42 | 12947735613 | half up |
| 21 | 6823391442 | tousled | 43 | 16998945216 | pigtails |
| 22 | 14892550704 | fluffy | 44 | 14044702354 | braided pigtails |

Triangles were not measured; by its own rules Roblox does not accept such an accessory above 4,000.

**Changed scripts** (backups `ServerStorage.KuraiCombatOld.<Name>_cathair_2026-12-23`, 19): KuraiCreator Options, Creator, NamePicker.Figure, NamePicker.Screen (six in a row, three rows in sight, opens at the chosen style); KuraiPlayers LoadMenu.Look; KuraiNPC Looks, Service, LeafPlan, SandPlan, MistPlan; AppearanceHandler (StarterCharacterScripts, StoredBodyTemplate); Six Paths; 6 x HAIRCUT.
**Removed from the place:** folder `KuraiCreator.Hair` (our 14 meshes and the 6 stored old ones). Blender sources on disk stay. To undo: the backups plus that folder from version history.
**Packages, publish and update in Leaf/Sand/Mist:** PlayerInteraction (113682680489328) first, then AppearanceHandler (80940281787999), KuraiPlayers (95735919335997), Assets (85821201342315), Jutsus (129762350801165).
**By hand to the villages:** ServerScriptService.KuraiNPC (after PlayerInteraction, else the townspeople stay off) and the script in every HAIRCUT stand.

**Works for other makers' items in the live game?** Likely, not proven. The Roblox docs say avatar accessories are loadable from any game (InsertService.LoadAsset, "OpenUse"); HumanoidDescription is the documented way to wear them by id. Nothing was bought. An item that its maker or Roblox removes is replaced by another style of the same length.

**Tested in Edit with stand-ins:** 44/44 load, about 2.5 s for all; 20/20 earlier saved numbers get their new style; the creator offers 45 choices (44 and none), hair and colour change on the figure, nothing is written halfway, a finished character gets no creator; all 79 people in the three plan files are built with hair.
**Not done:** playtest (creator on screen, spawn, die and return, title screen, clothing screen, own avatar hair); the 23 base Leaf people, whose file is in the Leaf place; pictures of townspeople, headbands and head cloths with the new hair; the colours grey and blue by eye. Seen by eye: all 44 on a head, 1-8 on a body in black, brown, blond, red and white.