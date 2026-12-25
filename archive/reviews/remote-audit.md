# Remote audit (2026-12-20)

Scan of every script with `OnServerEvent` / `OnServerInvoke` in ServerScriptService, ServerStorage, Workspace and ReplicatedStorage: **498 scripts**. Triaged by name and by reading the money/XP/stat/damage/data handlers. Not playtested. Webhook URLs omitted.

## Fixed today (Phase 0)
| Remote | Script path | Risk | Status |
|---|---|---|---|
| Jutsu mouse info (`getMouse` reply) | ServerScriptService.Functions.GetMouseInfo (about 50 callers) | High: forged aim position and range | Fixed: type checks, 150 stud origin, 400 stud clamp |
| PartySystem: SendRequest, PingTeam, KickRequest, CreateParty, LeaveParty, RequestResponse | ServerScriptService.PlayerInteraction.PartySystem | Med: spam, invite lock, forged ping position | Fixed: cooldowns, validation, 30 s expiry |
| Assassination mission watcher | PlayerInteraction.BingoBook.BingoDataHandler | High: combat log paid target XP | Fixed |
| SelfDamage | ServerScriptService.SelfDamage | High: client packet passed straight to DamageService (errors on nil, arbitrary fields and damage) | Fixed: damage only, capped at 20% max HP, 1 s rate limit |
| Akatsuki StartHunt `Initiate` | PlayerInteraction.Akatsuki.Hunt.Frame.Hunt.StartHunt | High: any player could start a hunt on anyone (victim name unchecked, errored on bad names) | Fixed: Akatsuki title required, valid other player, 30 s gap |
| Chakra Control training `RemoteEvent` | ServerStorage.Trainings.Chakra Control | High: handler read the player argument as `won`, so any fire counted as a win and `wins / 0.1` scaled the Experience gain | Partly fixed: sender and boolean checks, 40 event cap. Formula left (see questions) |
| Lizard Turret `Turret` | ServerScriptService.Lizard Turret | Med: used the client's character argument, no cooldown | Fixed: server character, 5 s cooldown |
| MakeFood | PlayerInteraction.Apartments.ApartmentHandler | Low: non-string name errors, spam | Fixed: type check, 0.5 s |

## Already done earlier (not re-touched)
Combat remotes (CombatGuard), EconomyGui (23 Kage handlers), ModGuiHandler (14 admin remotes), Purchases, HotbarSaving, Wallet Swipe, ChooseName, Respawn cooldown, WIPE2 reset, Adonis.

## Open, ranked
| # | Remote | Script path | Risk | Status |
|---|---|---|---|---|
| 1 | Kakashi Copy / Copy / Shibuki Equip / Exploding Human Technique `m2` (adds skills to `PlayerData.Skills`) | ServerScriptService.Kakashi Copy, ServerStorage.JutsuTools.Copy.Jutsu etc. | Med: server-side checks exist for morph and tool; no rate limit, fire from anywhere | Open |
| 2 | GetStat | ServerScriptService.DataStore.Handler L2366 | Med: client picks village arguments for `_G.CheckVil`; read-only, can error | Open |
| 3 | DialougeEvent (`RESPAWN`, `REROLL`) | ServerScriptService.Dialouge Server Thing | Med: prompts a purchase; the `REROLL` branch runs `DataResetWithReroll` when `PromptProductPurchase` returns (it returns nothing, so nothing happens). Purchase handling is in Purchases (parked) | Open (owner decision) |
| 4 | Chakra Control reward formula | ServerStorage.Trainings.Chakra Control L179 | Med: `wins / math.min(wins+fails, 0.1)` is always `wins * 10`; gain is `amt * percentWon` | Open (owner question) |
| 5 | Rock training `RemoteEvent` | ServerStorage.Trainings.Rock | Low: server drives the steps, debounced; client can only advance steps | Open |
| 6 | Scubadive / Aqua Jet `ClimbStart` | ServerStorage.Jutsus.Specs.* | Low: sets own AutoRotate; no rate limit | Open |
| 7 | Tool-bound `m2` / `Skill.Handler` / `Equip` remotes (about 380 scripts in ServerStorage.JutsuTools, Jutsus, Tools) | ServerStorage.JutsuTools.* | Low-Med: remote lives inside the tool, so only the owner's equipped tool fires it; no per-remote rate limit; cooldown is in the jutsu | Open (CastingService covers most) |
| 8 | Weapon `Wep.Light` / `Wep.Block` (about 150 stubs) | ServerStorage.JutsuTools.*.Wep | Low: all route through CombatGuard | Done earlier |
| 9 | Hearts.Jutsu `m2` | ServerStorage.JutsuTools.Hearts.Jutsu | Low: toggles own Agro attribute | Open |
| 10 | Flying Thunder God `Transport`, `RajinEffect`, `RemoveTag`, `drain` | ServerStorage.JutsuTools.Flying Thunder God | Med: the teleport remote takes client data; not read in depth | Open (needs reading) |
| 11 | Throw / Heavy / Combat V1 | ServerStorage.BIN.* | n/a: BIN is not live | Ignore |
| 12 | TruthSeekingSwords | ServerScriptService.TruthSeekingSwords | Low: only runs for a player named `placeholder` | Open (dead code) |
| 13 | Collector `Death` | ServerScriptService.Collector | Low: any client can fire it to log a player as an exploiter (webhook spam) | Open |
| 14 | QoL_Server ResetRequest, LeaveRequest, GetLandmarks | ServerScriptService.QoL_Server | None: already rate-limited, combat check on leave | OK |
| 15 | SkillTree purchase remotes | PlayerInteraction.SkillTree | Low: points checked on the server | OK |
| 16 | NewLife, ClanReroll, FinishJob, Loot | no remotes with those names | Names are dialog actions (Hagoromo, dead NPC) or Purchases products; Loot is a CombatGuard action | OK |

## Questions for the owner
- **Chakra Control formula:** keep `wins * 10` (legit players currently earn up to 10 times the written amount) or use the ratio `wins / (wins + fails)`? Kept as is because it changes the reward.
- **SelfDamage:** I now pass only the damage number, capped at 20% max HP per hit, 1 s apart. The only user is the old Chinoike genjutsu (OldKageSpecs). Is that spec still used?
- **Jutsu cap:** 400 studs from the caster. Raise `MAX_RANGE` in `GetMouseInfo` if longer jutsus need it.
- **DialougeEvent REROLL:** remove the dead branch or wire it to the product receipt?
