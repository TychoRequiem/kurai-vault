---
tags: [cleanup, performance, loading]
date: 2026-12-26
status: round 1 done in Leaf, not live
---
# Clearing old systems (owner's first priority, 26 December)

Owner: "on very first priority right now the game has way too much bloat and old systems need to be cleared so performance can be better and the game doesnt take so long to load", then: "just outright delete anything classified as old. if i need i can just get it back from version history".
So: no asking per item. First save a restore version and note its number, delete in rounds, start the game after each round.

## Round 1, Leaf: done
**Restore version: Leaf v277** (complete, with KuraiPass). 40,823 objects out: contents of `KuraiCombatOld` (the empty folder stays, patches put backups there), all dated backup folders, `KuraiLeafKit`, `KuraiEastKit`, `KuraiKerbKit`, TempTools, small unused folders, `KuraiSwitchedOff`, CLibrary, NPC Dialogs, CameraEffects, `Workspace.SkillTreea`, old props (comber1, ExperimentTube/Table, Wooden Ladder).
Every "Undo: KuraiCombatOld..." in Leaf notes now needs v277.
Tested with saving off: menu, creation, village, people, HUD; no script errors. Fighting, jutsu, missions, shops and leaving were NOT tested after it.

| Leaf | before | after |
|---|---|---|
| Workspace | 42,931 | 41,230 |
| ReplicatedStorage (every player downloads it) | 15,923 | 15,856 |
| ServerStorage | 109,444 | 70,426 |
| ServerScriptService | 7,179 | 7,142 |
| Village loading (`WorldSeconds`) | 18.7 s | 12.2 s (one run each, second one had more in the cache: no proof) |

Menu ready after about 14 s (before; not measured after).

**Newest good version: Leaf v279.** v278 is the same with SaveInStudio false and TravelServer off: never use it. Lesson: after stopping a test, wait for Edit, put both switches back, READ the answer, and only then save (own message).

## Next, in this order
1. **What players download, ReplicatedStorage (biggest first):**
   - `KageCloaks` 3,696: only used by AppearanceHandler (1468 ReanimationFace, 1501 EdoRobe) and old cloak tools in JutsuTools.
   - `JinBeastCage` 2,874: `StarterCharacterScripts.Jin` clones it into the world for EVERY player at every spawn; only JinMeditate uses it. Delete both together.
   - `SkillTreea` 1,718: `StarterGui.SkillTree.Handler`, `PlayerInteraction.SkillTree`, Respec Scroll. Replaced by teachers and the jutsu book; check what K opens now (KuraiPlayerMenu mentions it).
   - `Dialogues` 235: no live script mentions it, but it survived round 1 (look why). `ModesAssets`, `Chakras`, `VillageMarkers`, `BlessingControl` (StarterPack.Blessing, Grip): old.
2. **Systems the owner has dropped** ("i dont want any of the old systems"): `MissionBoard` 1,048 and `TrainingBoard` 307 in Workspace, `MissionQueueSystem`, `RockTraining`, `ServerStorage.Missions`, `Trainings`, `KuraiNPC.Hooks` DeskOpen and `QoL_Server` 228-230 read the boards: change those with them. Conquest (`Conquest_Manager`, `ConquestModule`, `ConquestRewards`, `StarterPack.Conquest`), `KamuiDimension`, `SharkStomach`, `Hiruko`: check, then out.
3. **Old jutsu:** `ServerStorage.Jutsus` 39,610 and `JutsuTools` 13,177. The new kits still take effects, animations and tools out of Assets/Jutsus (`Kit.asset`, InkFX; the lesson uses `JutsuTools.Katana`): first list every path the new code uses, keep those, then the rest. Never touch the Ink modules (SmexyWaffles).
4. `StarterCharacterScripts` 295 (runs for every spawn): `MiscHandlerBROKEN`, Jin, Lee and others; `MainModule.TagHumanoidBACKUP`; `EconomyGuiOld`; `SkillTreeOld`; `HandlerOld`.
5. **Loading screen** (`ReplicatedFirst.KuraiLoading.Loading`): `everything()` preloads all that streams in (target radius 2,000 studs) plus nine whole folders, with sounds and animations, then waits for 1.5 s with an empty queue (`WAITING = 0`), limit 90 s. Proposal: only what is within about 300 studs, no sounds, `WAITING` about 8, leave when nothing moves for 3 s, limit 25 s. The owner asked for "stay until fully loaded" on 24 December and for shorter loading now: the newest wins.
6. The same rounds in main, Sand, Mist (each its own restore version). Many folders are packages: clean in main and upload, or a village update brings the old things back.

## How to
- **Tests may go on, only with saving off** (read `SaveInStudio` back in the running server). The empty character in both tests was real: the owner's own had just been wiped in the live game (see HANDOFF). A test normally loads the real character; if it is empty, stop and report. Order in Leaf: `tiktok`, then `performance` (25 minutes), then this. The way through the creation, only for a throwaway account: `Load.Frame.TextButton`, then `NamePicker.Root.Panel.Continue` twice, `Story.Continue` twice (8 s apart), `Panel.Continue` until "Begin", again Play. Click by instance path, not by coordinates. Set `Village` to Leaf on the server before "Begin".
- Errors: `LogService:GetLogHistory()` on the server, only MessageError, without "DataStore".
- Script search: live scripts only, skip comment lines; names shorter than 3 letters or common words (Model, Part, Scroll) say nothing.

## From the main chat (26 December, not checked here yet)
- More old world at far coordinates in Workspace: MissionBoard of every village and the wilderness, ClanSpawn, KamuiDimension, loose Headbands, KageChairs, EXPTHINGY, HANDSIGNEXP, parts of Map (349). It counts for loading.
- Picture and sound ids that fail at every start: 6670282148, 6002235044, 147722165, 147722098, 614009996, 12124872034. Find who asks for them.
- **Still in use, do not take out blindly:** `EconomyInfo.Villages` and the shops (Travel, Economy), `Rank` and `Experience` (still read in places), `ServerStorage.TestDummyMan` (thieves, Juro), spawns, `ClanSpawn` (MiscHandler, SpawnResolver), `QoL.Campfires` (training places).
- After Play it sometimes took over 60 s in tests tonight.
- **Before round 2:** look at `tools/working.ps1 list`; the `tiktok` helper may film combat in Leaf first (about 30 minutes). It also tries the moves after round 1: ask the main chat what failed.
- **Must keep working in every round (also needed for filming):** CombatCore with fists, Katana, Black Rod, Executioner's Blade; Fireball, Thunderbolt, Earth Wall; clothing, people, lanterns.
- **Loading screen (step 5) is written, not installed and not run:** `tools/patch_loading.luau` (waits for 350 studs around you, no sounds or animations, limit 25 s, the rest loads behind the game). Run `check` first, then measure `WorldSeconds` before and after, twice each. Look at the first seconds in the village: does anything pop in near you?
- Undo lines in `build-progression.md` and `build-missions.md` that name KuraiCombatOld: for Leaf that is v277 now.

## Read before round 2
`notes/performance-plan.md` (being written by the researcher with the sign `performance`). Reported by the owner through the main chat: "the game sometimes fully reloads the map, im also getting framedrops that i wasnt in the base game". Look at it together with the streaming settings (now: min 64, target 2000, Integrity Disabled) and at what is cloned at every spawn (`StarterCharacterScripts.Jin` puts 2,874 objects into the world each time).
