---
tags: [agent, scripts, main, qc]
date: 2026-12-23
---
# Loose script faults, main place (2026-12-23)

Code tag `KuraiLoose`. Backups: `ServerStorage.KuraiCombatOld.<Name>_loose_2026-12-23` (main; the scarf stand also in Sand). Nothing published.
SSS = ServerScriptService, SS = ServerStorage, PI = ServerScriptService.PlayerInteraction.

| Fault | Solved how | Path | Package to publish |
|---|---|---|---|
| White Scarf stand dead | The scarf exists one folder up (`SS.Assets.TobiramaScarf`, a white fur collar). New stand script: worn as "White Scarf", an error reopens the stand, no pay without a scarf, one per player, village check is now "not equal". Not saved: worn again after a death, gone after leaving | `Workspace.Shops.<5 villages>["White Scarf \| $1500"].Script`; Sand v104: `Shops.Sand` | none, copy by hand |
| Limit of 20 | Full pouch was refused well already. A bundle that fits only partly was charged in full: now refused ("Your pouch has no room for five more.") | `PI.Economy.EconomyManager` | PlayerInteraction |
| Training board | The new board had no village check left. Now: own village's board, or the village you live in for now (`KuraiTravel`: `HomeByVillage`, else Leaf). In a village's place `PlaceRole` counts, not the board's name. Rogues and unknown villages: allowed as before | `PI.MissionQueueSystem` | PlayerInteraction |
| Fishing: BarMain | It exists, the script started before it had arrived: waits now | `SS.Tools...Fishing Rod.Script.FishingGui.Frame.Frame.Handler` | Tools |
| Posts / live writes from Studio | `IsStudio()` guard; Aero's start check only reads now | `SSS.Services.WebhookService2`, `SSS.DevStuff.ErrorLogger` (is switched off), `SSS.KuraiWorld.GameScripts.GlobalFunctionHandler`, `SSS.CMD.pd`, `PI.BingoBook.BingoDataHandler`, `SS.Aero.Modules.Data` | Services, KuraiWorld, PlayerInteraction, Aero; DevStuff and CMD by hand |
| BeastAI, TailedBeastAI | Nothing to do: their webhook code is inside a comment | `SS.Assets` | none |
| Material warning in three jutsus | `hit.Material.Name` | `SS.Jutsus`: Flying Raijin V2, Blade Storm, Kunai Scroll | Jutsus |
| Kunai Scroll never worked | Its weld and its own kunai are gone from the game: scroll now floats before the chest and the village kunai flies | same | Jutsus |
| Old name picker gave flat clothes | New character (never lived) gets the Student set in village cloth, through `Creator.FirstClothes` | `PI.ChooseName`, `PI.KuraiCreator.Creator` | PlayerInteraction |
| Clan look overwrote hair colour | A colour the player clicked stays; who never clicked one gets the look's colour. Look decides for clans with one single colour in ClanInfo: Uchiha, Uzumaki, Kaguya, Hoshigaki, Shirogane, Jinton (`Options.FixedHair`) | `PI.KuraiCreator` Options, Creator, NamePicker.Screen | PlayerInteraction |
| Hawk mask feathers | Left: the feathers are part of the mask mesh (1.94 wide, hair 1.7 to 2.0). Making it narrower pushes the face through. Needs a new mesh | | |
| Kitchen ignored clicks | ClickDetector on the primary part (the box) and on every part that sticks out of it: the box alone missed clicks on the counter front | `PI.Apartments.ApartmentHandler` | PlayerInteraction |
| Pickaxe dead after a refusal | Lock released | `SS.Tools.Mining.Pickaxe.Script` | Tools |
| No "Fish" | It is in main (`SS.Tools.Fish`, item round); villages lack the new Tools package. Dish "Grilled Fish" was missing too: made from the fish and the onigiri script (60 hunger) | `SS.Tools.Food["Grilled Fish"]` | Tools |
| Start: spawn without shield | `Player Values` waited forever for a ForceField, hotbar values never came: 3 s now | `SSS.KuraiPlayers["Player Values"]` | KuraiPlayers |
| Start: "Head is not a valid member of Fake" | Checked first (body being removed) | `AppearanceHandler` | AppearanceHandler |

## Still to do in the villages (Leaf and Mist not opened)
After the packages are published: **Leaf, Mist and Sand** update Services, KuraiWorld, PlayerInteraction, Aero, Jutsus, Tools, KuraiPlayers and AppearanceHandler (if the place holds them as packages; not looked up).
By hand in **Leaf and Mist**: the stand script from main into `Workspace.Shops.<village>["White Scarf | $1500"].Script` (Sand has it), and check that `ServerStorage.Assets.TobiramaScarf` with its `weld` is there. By hand in all three, if present: `SSS.DevStuff.ErrorLogger`, `SSS.CMD.pd`.

## Tested in main (two playtests, PlaceRole Leaf, saving off)
- **OK:** old name picker gives school shirt, trousers and collar; kunai to 20, then refused with no money taken, at 18 refused; board with Leaf, Stone, Mist, Sand and Rogue; stand 5000 to 3500 ryo with the collar on; pickaxe asked 3 times after 3 refusals; Flying Raijin kunai sticks; Kunai Scroll 9 of 9 stick; one fish caught; stove opens on box and counter; grilled fish cooked and eaten.
- **Stand-ins:** kitchen and scarf stand were moved to a test floor. The counter click ran on a copy of the new code; the saved script itself was not started after that last change. Dish asked for through the remote, not the menu button, with two fish given.
- **Not proven:** the Material line in Blade Storm (cast without error, but no knife was seen flying), scarf after a death, Stone people in a real village place, own hair colour in a full run of the creator (only in Edit), Studio guards (read, not triggered), Sand stand by click.
- Console at start: only the known sound 6670282148 and some pictures without content (70724450549680, 104698004862635, 80482785144085, 88529820869586, 84162620917965).

## Found, not changed
- **Cooking:** 9 of 10 dishes have no tool, and their ingredients do not exist (rice, soy sauce, steak, tomato...). `MakeFood` takes the ingredients before it clones the dish. Only Grilled Fish works.
- Missing in `Services.CombatFunctions`: Dragonslayer, Dual Kagune, ExecBlade, Mortal Blades, Samurai Katana (their Light and Block scripts require them).
- Missing modules (scan only): SkillCaster (3 scythes), WOWGITHUB (Scoopinator), CastingServiceOLD (Uzumaki Barrage), RotatedRegion3OLD (Cat Flamethrower), ExplosionService and Ragdoll (Toad Oil Bullet, OLDBeast Laser, TagHumanoid), DebrisService2 (Slither), `SSS.Modules` (Jin Specs).
- Missing parts (scan only): `!lowgfxon/off` remotes, `/e reset` ("stop exploiting"), GlobalEvents Merchant (Constants), DamageService 2276 Afterimage, OmoiBlade.Light 209, BlessingControl 5, LocalF 1458, globvariables 68.
- Still write live from Studio: `KuraiProgress.Purchases` 107 (on a purchase), `JutsuTools.Hijack.Jutsu` 21, 142, 143.
- Mission board still refuses Stone people at the Leaf board, unlike the training board now.
- An Adonis loader runs in main. `Workspace["White Scarf | $1500"]` in the root has no Head and cannot be clicked.
