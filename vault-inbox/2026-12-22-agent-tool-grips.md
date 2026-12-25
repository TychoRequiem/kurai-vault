# Weapon grips + dash (2026-12-22)

Sheet: `world-art/props/tool-grips-2026-12-22.jpg`. Menu place saved as version 830 (before: 823, katana + dash only: 827). Judged by posing in Edit, not play-tested.

## Changed
- **Fist:** `Grip.Grip` and `LeftGrip.Joint` C0 y -1 to -0.7 (attribute `OldC0`): StarterPlayer.StarterCharacter, ServerStorage.Assets (StoredBodyTemplate, VIP, Zetsu AI, AI Test, Puppets.White Technique.Duelist, Man Beast), Missions.Escort.Rich, TestDummyMan. Not done: Workspace.Map.Dummy, NPCS.SurgeryTrainer, KuraiLicensed.Cloud Villager.
- **Clips** (ReplicatedStorage.DefaultAnims, old id in attribute `OldIdGrip`), old > new:
  - Run 74787707658348 > 90390480392752; SwordRun 84394743740910 > 116596388702479
  - DashW 127420035704041 > 95687291391219; DashWL new 137818198100909; DashA 110983558787036 > 140356915517328; DashD 104824427228523 > 138712884705752; DashS 94244857426084 > 108564742865861
  - KDrawCut 86547071946107 > 87874590044636; HeavyBlade0 130904769837985 > 130399868909738; HeavyBlade4 122553072928557 > 115058084701790
  - BigSwordIdle 18522389654 > 127286673482928; BigSwordRun 18522369021 > 98637336728366; YoneIdle 18522386890 > 140458960028947
  - KibaBladesRun 18522392095 > 72276991327614; KunaiRun 18522305133 > 133978698022128; ChakraBladesRun 18522305169 > 99430256072026
  - KatanaAir1 18522305123 > 100285707772210; KatanaAir3 18522398607 > 79687130428813; Nuibari0 18522310227 > 116927735104599; Nuibari2 18522364076 > 86383500892310; Kabutowari4 18522386289 > 81682426293373
  - Services DamageService.Blocks.Sharp2 133730540818294 > 126540497695814 (also in the Animate.R6 preload list)
- **GripWeld** (`OldC0`/`OldC1`): Kunai, Flaming Kunai, Raijin Kunai, Enchanted Tanto, Electric Kunai, World Blade, Dragonslayer (JutsuTools) and Tools.StaticTools.Weapons.Kunai. One wrong offset line removed in the Equip scripts of Dragonslayer and World Blade.
- **StarterCharacterScripts.Input:** dash clip starts on the nearest foot, ends in the running sprint; one clip for ground and air; light landings after an air dash skip the dip while sprinting; `KSm.hold` gives weapons without an idle script a hold pose; heavy, hooked and dual weapons use the matching run carry. Speed, distance, cooldown, stamina and i-frames untouched.

## Packages needing a new version
DefaultAnims, Services, Assets, Missions, JutsuTools, Tools, StarterCharacter, Input, Animate. Publish them together: new clips assume the -0.7 fist.

## Undo
Put the attribute values back; scripts are in `ServerStorage.KuraiCombatOld.*_grip_2026-12-22` (Input, AnimateR6, DragonslayerEquip, WorldBladeEquip). Pipeline originals: `animations-r6/backup-pregripfix`.

## Open
- Needs a play check: dash to sprint fade, air dash landing, hold pose when swapping tools.
- Small leftovers (studs): Katana cut 2 left arm 0.08, cut 5 head 0.05 and tip 0.08 under the floor; KatanaAir1 left arm 0.27, KatanaAir3 0.15 (older weapons only); Nuibari0 stabs its tip under the floor (0.7 before, up to 1.2 now; the final version was not measured again); Kabutowari0/1 right leg 0.15.
- Not checked: every special move of each weapon, sheathed positions of the other weapons, chakrams, Longsword clips beyond the overlap scan, food/pickaxe (engine grip).

# Round 2: frame by frame, basic weapons only (katana, kunai, empty-handed)

Clips: list at the bottom. The state of 23 Dec is in the last sections.

## Sword run
- `SwordRun` and `KunaiRun` now only turn the wrist; both arms are the ones of the empty-handed run. Hands left/right, half a stride apart: 0.00 stud difference (before: 1.4 to 2 studs lower). At the same moment up to 0.13, the normal arm swing.
- New one-shots `SwordRunIn` / `SwordRunOut` (0.2 s): blade swings round the outside between guard and run.
- Owner: blade 90 degrees to the right. Live ids: SwordRun 117325091551449, SwordRunIn 103077986924947, SwordRunOut 138310886594864 (trailing version: 115831330554938, 100998804644090, 101278926827608). Over the stride at most 8.4 degrees off the character's right. No contact in run and dash W, A, D, nor from run to guard, jump, block, cut 1 and heavy.
- New one-shot `RunBlock` 83117344614059 (now 112290620107007): sprint to block with kunai or empty hands (Input, `effects.ChildAdded`). Largest arm step: katana 103 > 28 degrees, kunai and empty hands 144 > 36.
- Walking with the katana drawn keeps the guard (blade upright in front), it does not trail.
- Angles, whole cycle in 6 phases (jointed test figure): front, back, left, right, three-quarter, above, low behind, in-game, hand close-up right/above/behind = passed. Guard to run and run to guard: front, right, three-quarter, in-game = passed. Not yet from every angle: walk, dashes, cuts, block, kunai.

## Kunai and shuriken
| Model | Where | Weld to the Grip part | Tip |
|---|---|---|---|
| `VillageKunais.<village>` (what players hold and throw) | `VillageKunais.Welds.GripWeld` | C0 identity, C1 (0, -0.02, -0.62) turned (0, 180, 90) | part +Z |
| `OldKunai` in JutsuTools.Kunai and StaticTools | its own `GripWeld` | C0 identity, C1 (0, 0, -0.55) | part -Z |
| `Assets.Throw.Shuriken` | not held | leaves from the right hand | flat |

Swap: keep part size, tip direction and these welds, then every kunai clip fits. After the swap look at one hold and one throw again.
- Throw: new clips `ThrowQuick` 111464148357366 and `ThrowQuickAir` 121633368015984 (0.03 s blend, hand at the release point 0.033 s after the projectile appears). `Throwables.Kunais` and `Shurikens`: start point = right hand, counted from the root; from the chest when something is within reach or the aim point is nearer than the hand (tested against a wall at 1.1 to 5 studs). Aim point, speed, damage, cooldown and hit check untouched. Backups `ThrowKunais_` / `ThrowShurikens_frames_2026-12-22`.
- `ThrowGround` 126464677563263 > 86532671080338 (head contact 0.11 > 0; still used by the other throwables), `KunaiAir1` 18522396193 > 94258408050485 (sat 0.08 off in the hand).
- Feet: `StarterCharacterScripts.Tilt` lifts the body by what the feet would sink (own character, on the ground only). Measured on blends: 0.25 > 0.02. Backup `Tilt_frames_2026-12-22`. Throw clips are preloaded in Animate.R6 (backup `AnimateR6_throw_2026-12-22`).

| Animation | front | back | left | right | 3/4 | above | in-game | hand close |
|---|---|---|---|---|---|---|---|---|
| Kunai hold, walk, run | ok | ok | ok | ok | ok | ok | ok | ok |
| Kunai slash 1-5, air slash 1-5 | ok | ok | ok | ok | ok | ok | ok | ok (1, 5, air 2) |
| Throw ground, air | ok | ok | ok | ok | ok | ok | ok | nothing held |
| Sprint to block (kunai) | ok | ok | ok | ok | ok | ok | ok | block ok |
| Back dash with the katana | ok | ok | ok | ok | ok | ok | ok | - |
| Katana guard, walk, block, cuts 1-5 | ok | - | ok | ok | - | ok | clip | ok in the clips |
| Katana air cuts 2-5 | ok | - | ok | ok | - | ok | - | contact measured |
| Katana sprint to first cut | ok | - | clip | ok | ok | ok | clip | - |
| Katana dash W, A, D | ok | - | ok | ok | - | ok | clip | - |
| Empty hands: walk, sprint, dash W, A, D, S | ok | - | ok | ok | - | ok | clip | nothing held |

## New clip ids (old > new; old also in attribute `OldIdFrames`)
KatanaBlockee 18522305167 > 96996514962130; DashD 138712884705752 > 126142270596747; DashW 95687291391219 > 75516941265697; DashS 108564742865861 > 122547555951568; DashA 140356915517328 > 82424157802469; Run 90390480392752 > 98961846307007; Block 99577950095173 > 88400487415832; ThrowGround 133145458970712 > 126464677563263; Kunai0 18522310167 > 126664644024577; Kunai1 18522309952 > 101152547404686; Kunai2 18522309963 > 76495448602183; Kunai3 18522310261 > 88844699987307; Kunai4 18522310214 > 83308508310465; KunaiCounter 118743296339490 > 86263419143847; KunaiRun 133978698022128 > 127437566479353; Katana0 129893927286154 > 114554841638320; Katana1 76378406488762 > 76134977718919; Katana2 105068209402741 > 81471332560188; Katana3 137865299949323 > 95760192508888; Katana4 115016325251151 > 124359675114685; SwordRun 116596388702479 > 115831330554938; KatanaCounter 75577043451281 > 137120743957340; KatanaBlock 129884473051992 > 135254409561820; Recoil 97805956710454 > 120092836178866; KatanaIdle 96682682962201 > 104283059867484; KatanaHeavy 81003942738168 > 104664629002622; KDrawCut 87874590044636 > 127870349850719; KSpinSlash 93075103308327 > 106541461565150; KAirStrike 112917352656662 > 122354314311813; DashWL 137818198100909 > 122120955529640; new: DashSArmed 83408935786951, SwordRunIn 100998804644090, SwordRunOut 101278926827608; DamageService Sharp1 77702260920448 > 113617564301310, Sharp2 126540497695814 > 104658115021396; Animate.R6 walk 110264018267877 > 127345164058879, back 91129937599374 > 74861537591584, left 78114744259314 > 137860154601232, right 86474377771318 > 83359569812596, combat idle 99961483394138 > 123319278338296.

## Scripts (backups `ServerStorage.KuraiCombatOld.*_frames_2026-12-22`)
Input (wrist carry over the dash, In/Out swing, armed back dash), CombatCore (`releaseTail` lets a cut finish to the guard; `fromRun`), CombatCore.Moves (first cut and heavy out of a sprint), Light of Kunai, Tanto, Chakra Scalpel, Flaming Kunai, Enchanted Tanto, Electric Kunai, XiTanto, Raijin Kunai, Animate.R6.

## Packages needing a new version
DefaultAnims, Services, StarterCharacterScripts Input and Animate, together (plus the round 1 list if that is not published yet).

## Check in the playtest
| Do | Should see | If not |
|---|---|---|
| Katana out, hold W + sprint | both arms back at the same height, blade points to the right, level | Input `newToolSprint`, `KSm.playCarry` |
| Stop, start and jump while sprinting | blade swings round the outside in 0.2 s, never through the ground | Input `KSm.swing`, `KSm.stopCarry` |
| Q on the ground and in the air, W/A/S/D | arms stay in the run pose, no pose after the dash | Input `KSm.startDash`, `KSm.endDash` |
| Sprint, then left click; sprint, then heavy | blade lifts over the shoulder, hit timing as before | CombatCore `fromRun`, Moves |
| Five cuts, stand still; again and walk off | returns to the guard without a snap | CombatCore `releaseTail` |
| Sprint, then block | guard within 0.15 s | Input, `effects.ChildAdded` |
| Same with the kunai, and unarmed | same run and dash, kunai trails | the same functions |
| Kunai: sprint, then left click; keep W + sprint held | kunai does not flip in the hand, in or out of the cut | clip `KunaiRun`, Input `KSm.playCarry` (`KunaiRunIn`) |
| Throw and get hit in the same moment; throw your last item | hit first: no throw, item kept; last item: thrown once | `Services.ThrowRelease` |
| Throw every throwable, on the ground, in the air, right against a wall | leaves from the right hand, point first, hits the same place as before | `throwStart` in the script of that throwable; tip: `ahead` in Kunais |

## 23 Dec: blends, air cuts, all throwables (tag `KuraiGrip 2026-12-23`)
Largest turn of an arm or blade in one frame at 60 fps, measured over the whole stride:
| Blend | Before | Now | How |
|---|---|---|---|
| Katana sprint to first cut | 86 | 38 (49 if server and client are a frame apart) | one-shot `SwordRunCut` 104528538528243, played by CombatCore `fromRun` |
| Katana sprint to heavy | 86 | 42 (58) | one-shot `SwordRunHeavy` 103815360924450, same place |
| Kunai sprint to first cut | 90 | 30 | `KunaiRun` 127437566479353 > 83573783228371: kunai turned half a turn about its own length, looks the same, no script needed |
| Kunai cut to sprint | 135 | 30 | same; one-shot `KunaiRunIn` 70475084561113 keeps the tip out of the ground (0.33 > 0) |
| Empty-handed sprint to block (leg) | 73 | 33 | run legs fade in 0.15 s while `RunBlock` plays (Input) |
| Kunai sprint to block | 36 | 31 | `RunBlock` 83117344614059 > 112290620107007 |

- Katana air cuts 2-5: contact gone (0.33, 0.08, 0.22, grip 0.09 off > 0). Ids KatanaAir1 100285707772210 > 98807567642896, 2 18522388548 > 109363146500784, 3 79687130428813 > 120943084853646, 4 18522389862 > 88706114199843.
- The other nine throwables (Explosive, Poisoned, Training, Raijin kunai, Senbons, Steel and Free Shuriken, Smoke and Flash Bombs): same throw clips and right-hand start as Kunais. Damage, speed, direction and cooldown untouched.
- The village kunai flew ring first. `Throwables.Kunais` now turns it round; path identical (0.00001 studs over 60).
- New kunai and shuriken models: hold, run, cuts, block and throw looked at, handle in the fist.
- Throw timing (final): wind-up kept, clips `ThrowQuick` 111464148357366 and `ThrowQuickAir` 121633368015984 at half speed with a 0.067 s blend; the item leaves the hand when the arm is stretched, 4 frames (0.067 s) later. Largest turn in one frame during the wind-up 32 / 34 degrees, 38 in the air follow-through (from standing and falling; from a sprint not measured). One shared place: new module `Services.ThrowRelease`, called by all 11 throwables. At the release it checks again: alive, not stunned, item still held and enough of it. Stopped throw: nothing is spent. Aim: newest mouse point that has arrived by then. Item count, chakra (Steel Shuriken) and shadow effects are now spent at the release; damage, speed and cooldown untouched. Backups `<throwable>_release_2026-12-23`. Undo: put those back and delete the module. The cut clips (125759349337844, 101175478844115, attribute `CutId`) are not in use.
- Backups in `ServerStorage.KuraiCombatOld`: CombatCore_runcut, Input_kunairun, AnimateR6_runcut, Kunais_tip, <throwable>_hand, all `_2026-12-23`.

## Open
- Not play-tested. The table above is the list to check.
- Older swords with their own Light script (Uchiha Sword etc.) still take the plain blend from sprint to first cut.
- Unfinished drafts of the special weapons: `ServerStorage.KuraiCombatOld.GripDrafts_2026-12-22` (not in use, can be deleted).
- Checker: `animations-r6/check/frames.luau`; run `frames.ps1` first, it puts the module in Studio's content folder.

## Packages to publish together
DefaultAnims, Services, StarterCharacterScripts Input, Animate and Tilt, ServerStorage.Throwables (plus the round 1 list if not published yet).

## Clips in `world-art/props/clips`
katana: run, run-cut, walk, guard, block, combo, ground-dash, air-dash. kunai: hold, run, run-cut, slash, throw. shuriken: throw. unarmed: walk, sprint, ground-dash, air-dash. Main saved as version 933.