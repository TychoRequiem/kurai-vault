---
tags: [classes]
date: 2026-12-20
---
# Character creation, player stats and jutsu casting: current-state map (2026-12-20)

Read-only map, nothing changed. Studio place 18519811112, Edit datamodel. Existing docs (`docs/systems/progression.md`, `death-and-lives.md`, `data-and-saving.md`) were read first and are not repeated; where they differ from the live code it is flagged.
Abbreviations: SSS = ServerScriptService, SS = ServerStorage, SCS = StarterPlayer.StarterCharacterScripts, H = `SSS.DataStore.Handler` (2416 lines), MH = `SCS.MiscHandler` (2964 lines), AH = `SCS.AppearanceHandler` (1966 lines).
**Docs are stale on MiscHandler lines:** the clothing rewrite moved code. Stat formulas are now MH 759-766, not 856-863 as `progression.md` says.

---
## A. Character creation

### A1. Flow, step by step (new player, or after a wipe)
| # | Step | Player picks or random | Where |
|---|---|---|---|
| 1 | Join. `CharacterAutoLoads=false`, no character yet | n/a | `SSS.PlayerInteraction.ChooseName` L1, L23-75 |
| 2 | `H.playerAdded` builds a brand-new default record (every value below is rolled here), or the saved record is loaded over it. `GetNewData` is a BindableFunction that runs the same builder with `forWipe=true` | **Random** (all of it) | H L318-2313, `script.GetNewData` L2315 |
| 3 | If `Name` or `Gender` is `"Not Chosen"`/`""`, the `NamePicker` ScreenGui is cloned to PlayerGui | n/a | ChooseName L31-57 |
| 4 | Player types a **name** (max 10 chars, TextService-filtered, must equal the filtered text) and clicks a **gender** (Male/Female) | **Player picks** name + gender only | `ChooseName.NamePicker.LocalScript` L1-43; server L39-56; filter `ReplicatedStorage.ReturnFiltered` L17 |
| 5 | Server sets `Name`/`Gender`, calls `player:LoadCharacter()` | n/a | ChooseName L51-54 |
| 6 | On spawn `AH` builds the body (skin, hair, eyes, marking, height) from the record, `MH` picks clothing and applies stat effects | Random (from step 2) | AH L764+, L1584+; MH L372-535 |
| 7 | Spawn point: clan spawn in village, 30 s ForceField removed after moving 10 studs | n/a | MH ~L1244-1323, `SSS.SpawnResolver` |
| 8 | On death `humanoid.Died` -> 3 s -> character destroyed -> same gate runs again (`beforeLoadingCharacter`) | n/a | ChooseName L66-72 |

Not chosen by the player at all: village, clan, elements, skin, hair, eyes, face marking, clothing, height, age, headband. There is no preview, no re-roll in-game other than paid/admin tools (A4).

### A2. What is rolled, chances and where
| Attribute | Roll | Where |
|---|---|---|
| Village + Clan | Village uniform 1/6 (Sand, Mist, Leaf, Cloud, Stone, Whirlpool), then clan uniform inside that village. 22 clans total. **Uzumaki is the only Whirlpool clan, so Uzumaki = 16.7%**; Leaf/Sand/Cloud/Stone clans 4.2% each; Mist clans (5) 3.3% each. A name whitelist table `villageWhitelist` (L28) can force a village | `H.ClanInfo` L32-45, called H L337 |
| Clans | Sand: Houki, Jinton, Shirogane, Kazesuna. Mist: Funato, Hozuki, Terumi, Karatachi, Hoshigaki. Leaf: Sarutobi, Hyuga, Senju, Uchiha. Cloud: Yotsuki, Hagane, Chinoike, Rai. Stone: Akafura, Miyajima, Mu, Kaguya. Whirlpool: Uzumaki | `H.ClanInfo.<Village>` ModuleScripts |
| Per-clan fixed data | Each clan entry may fix `Element`, `Element2`, `HairColor`, `SkinColor`, `EyeColor`, `EyeType` (Byakugan/Sharingan/Ketsuryugan etc.). Whirlpool/Uzumaki fixes only eye/hair/skin | ClanInfo modules |
| Element1 / Element2 | Clan's element if fixed, else uniform from `Fire, Water, Wind, Lightning, Earth` (`H.Elements`). Element2 re-rolled (up to 200 tries) if equal to Element1. `Element1Known`/`Element2Known` start false (UI shows "???") | H L585-671 |
| Hair colour | Clan colour or random of 23 (`H.HairColors`) | H L517 |
| Eye colour | Clan or random of 8 (`H.EyeColors`); eye type clan-defined else "Normal" | H L1412, L698-699 |
| Skin colour | Clan value (default white 255,255,255 on clan change) | H L692-695 |
| Hair style | `Hair` default `""`, filled by AH on load (AH L923) | H, AH |
| Face marking | `FacialMarking` random 1-250, `FacialMarkingColor` fully random RGB | H L1610, L1691 |
| Height | uniform 9.1-10.9 | H L737 |
| Age | `math.random(8,14)` | H L877 |
| Lifespan | default 6969 sentinel; on first AH load set to random 90-105, or 130-160 for Senju/Uzumaki | H L890-896; AH L103-109 |
| Clothing | `ClothingPools[Village]` matched Shirt+Pants pair, random pick. Pools per village in MH; Rogue has no pool (blank). Pools sourced from the clothing overhaul note | MH L372-535 (`DecipherClothing` L448) |
| `ClanType` | random 1-1000 (`isMain`). Only use found: TOG Mist outfit picks Stripes (<=499) or Hide (>=500); MH L2730 checks `<0` | H L1081; MH L602, L628 |
| HeadbandColor | random 1-2; HeadbandVillage = village | H L757-760 |
| FamilyID | random 1-3 | H L2012 |
| ChakraFlow | one random of Pure/Evil/Normal/Blessed (rolled once **per server start**, not per player: `local ChakraFlow = ChakraFlow[math.random(#ChakraFlow)]` at H L302) | H L296-302, L870 |
| Style | `"None"` default (list of 11 combat styles exists at H L304-316, none auto-assigned) | H L304 |
| Talent1 | default `"None"`. A talent is rolled only by the code-redeem path (`SSS.Code` L104-135, 25-name list, random) | SSS.Code |
| Blessing | `""`, `BlessingRolled=false`; the roll code is commented out in Grip (Grip.Script L497-500) | dead |
| Starting stats | Money 250, Lives 4 + Lives2 4, Hunger 400, Rank 1, Title "Academy Student", SkillPoints 1, SpentSkillPoints 1, Experience 0 | H L774-777, L797-810, L898+ |

### A3. Default record (only when the owner needs the full list see B1)
The same 111 `addValue` entries are created for every new player, plus tables `Skills`, `Inventory`, `Hotbar` (12 slots), `FamilyData` etc. Template for reference: `SS.PlayerData.RogueNPC`.

### A4. Purchases / passes that touch creation (all in `SSS.Purchases`, 110 lines)
Developer products only (no game passes found in this scan). `ProcessReceipt` L86-109, dedupe store "ProcessedReceipts".
| ProductId | Effect |
|---|---|
| 1155746969 | Opens `SS.GUIs.GeneChange` (appearance change) |
| 1219431882 | `SS.Bindables.Wipe:Fire` (self wipe) |
| 1752233704 | `WIPE.Wipe(p,true)` full wipe/new character |
| 1272740725 / 1272741863 | Random Element1 / Element2 (`randomElement` L28-36, uniform over `H.Elements`, sets Known=true) |
| 1268449508 | Skill reset (refund all skills except Katana/Cosmetic; `SkillPoints = Rank`, `SpentSkillPoints = 0`) |
| 1740356250 | Edo Tensei: Lives2 = 4, EdoTensei = true, reload |
| 1273983048 / 1226991600 | Cosmetic Scroll / HardCode tool |
| removed 2026-12-20 | clan reroll (1268453801) and wipe-with-reroll (1738752937) with Hagoromo. `clanReroll()` L38-51 is still defined but now has no product entry |
Clan change via `Clan.onUpdate` (H L680-710) re-applies clan hair/element/skin/eye. Note `Dialouge Server Thing` L9-12 only handles "RESPAWN" (Edo Tensei prompt) now.

### A5. Wipes: what is reset and what carries over
| Function | What it does | Carries over |
|---|---|---|
| `SSS.Services.WIPE.Wipe(player, Logs)` (197 lines; callers: Handler combat-log/Hunted/InStage2 H L2168-2305, AH old-age L82/L90, Purchases 1752233704, Grip permadeath) | Death theme + Mangekyo trigger for family within 120 studs (L27-120); webhook; `Currency=0` (L146-149); invokes `GetNewData` (**a fresh random clan/village/elements/looks**), sets Name/Gender "Not Chosen", destroys everything inside every folder except Hotbar (Skills, Inventory, family etc.), copies the fresh values over, `BanTimer = os.time()`, kicks "You wiped." | `UsedCodes`, Hotbar folder. Every other value is overwritten with the new defaults (inferred: Playtime/LastDay are plain values, so the daily allowance probably resets too; not tested) |
| `WIPE2.Wipe` (`SSS.Services.WIPE2` L6-91) | Same death effect but only sets `Lives2 = 0` and respawns (L83-84). Lives2 is never read as a death gate (see C) | everything |
| `WIPE2.DataReset` (L93-154) | New data but **keeps Clan and Village**, kick | Clan, Village. **No live caller found** (Dialouge Server Thing now `return`s for "DataReset"; `StarterGui.NpcDialogue...NewLife.Controller` is a Legacy Script under StarterGui, which never runs) |
| `WIPE2.DataResetWithReroll` | removed | n/a |
| `H` wipe-on-join | `Hunted` flag -> wipe (L2168); InCombat+logged-in-lore -> wipe; war combat log 1/5 chance (L2287); InStage2 (L2302) | |
After any wipe the player gets the name/gender picker again (A1 step 3-4) and a new random character. Spawn uses `workspace.ClanSpawn.<Village>` (`<Clan>` part if present, else random), Rogue/Sound have numbered spawns (H L2274-2282).

---
## B. Player statistics

### B1. Stored per player: `SS.PlayerData.<name>` (built by H, saved by `SSS.DataStore.PlayerData`)
Types: S=String N=Number I=Int B=Bool C3=Color3. Defaults are for a new character. Grouped; names are the actual ValueObject names.
| Group | Values (default) |
|---|---|
| Identity | Name (picked) S, Gender (picked) S, Age N (8-14 rand), Lifespan I (6969 -> 90-105 / 130-160), Height N (9.1-10.9), DateRecord I (= AccountAge at creation), MadeAt S (tick), Era N (1), Talent1 S ("None"), Style S ("None"), ChakraFlow S, Blessing S, BlessingRolled B, BlessingProgg N, PuppetWeapon S |
| Village/clan | Clan S, Village S, HeadbandVillage S, HeadbandColor I, Headband S, Anbu B, Title S ("Academy Student"), ClanType I (1-1000), FamilyID I (1-3), Associates S ("[]"), Notoriety I (0), ConquestWins I |
| Appearance | HairColor C3, Hair S, SkinColor C3, FacialMarking I, FacialMarkingColor C3, SquadMarkerColor C3 (random), LeftEyeColor/RightEyeColor C3, LeftEyeType/RightEyeType S, LeftEyeOwner/RightEyeOwner I, LeftEyeBlindness/RightEyeBlindness N, Shirt S, Pants S, Morph S, MorphEnabled B, EquippedBody S |
| Progression | Rank I (1), Experience N (0), HandsignExperience N (0), MissionExperience I (1), SkillPoints I (1), SpentSkillPoints N (1), LastRankUp N, Jin I (-1), JinEXP N, JinSealType S, MangekyoEXP N, GatesEXP N, SoHChakra/GourdChakra/CM2Chakra/SenjutsuChakra N, PDPoints N, Skills (folder, one Folder per learned jutsu), FlakGrips I |
| Resources | Currency I (250, clamped 0..75000 in onUpdate H L779), Hunger N (400), Health N (9999999), Chakra N (9999999), Playtime N (7200 per day), PaidToEco N, Inventory (folder) |
| Life/death | Lives N (4), Lives2 N (4), LastTimeRespawned I, InCombat B, Hunted B, InBeserk B, InStage2 B, InChuninExams B, InPD B, InKamui B, InSharkStomach B, WasInSound B, LoggedInLore B, EdoTensei B, BanTimer N |
| Misc/flags | SpecLoaded, WipedToNew, OptionalWipe, SenjuSP, EXPRestore1, ParticipatedInPrelims, ParticipatedInJouninExams, UsedCodes S, LastDay, LastBerserk, LastJinComplement/LastJinInsult, TrainingThing S, CopiedJutsu S, PlayerCF/KamuiCF/SharkCF CFrame, Backups I, Element1/Element2 S + Element1Known/Element2Known B, EightSlot/NineSlot/ZeroSlot S, Hotbar folder (12) |
Note: `Gender` is created twice in H (a duplicate block is commented out, L713-719).
Note: the new character record has Rank 1 / Skills empty, but the `RogueNPC` template shows Rank 0.

### B2. Progression (XP, rank, skill points)
- There is **no Taijutsu/Ninjutsu/Genjutsu/Speed/Stamina stat** stored. Everything derives from two numbers: **Experience** (rank XP, cap 2372, MH L191) and **HandsignExperience**, plus **Rank**.
- Rank-up (`statsUpdated` MH L185+ and rank-up block MH ~L700): needs enough Experience and cooldown; `SpentSkillPoints+1`, `Rank+1`, `SkillPoints+1`. XP needed: `min(Spent+1,24)*30 + (40+Spent*1.2)*Spent` (MH L192, Rogue x1.3). Cooldown `3h*multi` (multi 0 below rank 8, .5 at 8+, 1 at 10+, 4 at 14+) (same constants duplicated in `Grip.Script` L501-515). Title gates at rank 14+/20+/24 (see `progression.md`).
- 24 ranks max. Skill points are spent in the Skill Tree (D2): one `Cost` value per node.
- Training that gives XP (`SS.Trainings`, 5 modules; `SSS.Training`, `RockTraining`, `TargetTraining`, Handsign training GUI): Kunai, Parkour, Rock, Chakra Control (balanced this session), Handsign (HandsignExperience). Per run ~8-26 XP, cooldown rule "not the same training twice in a row" (see hunts note).
- Other XP sources: missions (`MissionExperience`), deviant grip reward (Grip L485-491, 65-155), chunin/jonin exams.
- Age: +1 per **4 days of account age** since `DateRecord`, applied on join in a loop (AH L71-102). From Age >= Lifespan/2: **-80 XP per year tick** (clamp 0..6969, AH L77-79). Age >= Lifespan/1.1: 10% chance per tick of a full wipe; > Lifespan+9: guaranteed wipe (AH L80-98). So a 90-105 lifespan clan hits the wipe zone at ~age 82-95.
- Era fix: on load if `Era < 1.9`, AH L110-115 resets Experience from SpentSkillPoints and sets Rank; it fires for **every brand-new character** (Era default 1), which gives them ~70 XP at creation (not 0).

### B3. Formulas that turn stats into gameplay
| Stat | Formula | Where |
|---|---|---|
| Max HP | `145 + Experience*0.1985` (about 145 at 0 XP, about 616 at the 2372 cap) then flat bonuses | MH L763 |
| Chakra pool | `(150 + Rank*26.5) * 1.5` (rank 1 = 265, rank 24 = about 1175) | MH L765-766 |
| Flat bonuses | title/rank-gated `+HP/+Chakra` ladder (+45/+145 up to +650/+1100 for kage tiers) MH L769-799; talent/clan/skill adds MH L851-882 (Senju x1.2 HP, Uzumaki x1.5 chakra); skill adds L1371-1605 | MH |
| Tai (M1) damage | `TaiBoost.Value = (Experience/937.5)*0.75` (0 to about 1.9), **added** to damage when a packet has `boosttai=true` and element Tai | MH L759; `DamageService` L384-387 |
| Hand sign speed | `HandSignBoost.Value = HandsignExperience/31250` (effect on the character); each sign waits `0.35 - sum(HandSignBoost)` seconds | MH L760; `CastingService` L50-58 |
| Multipliers | Effects `DamageBoost`, `TaiMultiplier`, `SharpMultiplier`, `FireBoost`, `LightningBoost` ... multiply damage | DamageService L372-400 |
| Walk speed | computed client-side in `SCS.Input` L1621 from `Speed`/sprint effects; sprint bonus `9 + Rank/10` (L1603) | Input |
| HP regen | Hunger>0.4: Max/65 (Senju/Uzumaki /60) per tick; chakra Max/90; starving Max/400, Max/420. Hunger -0.4 per heal tick | MH ~L1885-1930 (docs) |
| Posture | not stat-based. `Config.postureMax` is global; **regen rate scales with HP fraction** (`regenHpMin..regenHpMax`) | `SSS.Services.CombatCore` L542-549, `CombatCore.Config` |
| Talent effects (one talent per char) | e.g. Vitality +HP, Prodigy handsign +0.05, Flash Point/Trackstar speed 1.05, Acrobatic 1.2, Rough Skin defense 1.2, element proficiencies 1.05 (Flame 1.3) | MH L1338-1565 |

### B4. Money, lives, hunger, bounty (player-facing)
- **Currency** start 250, clamp 75000 (H L779-783). Spent in shops/economy (`economy.md`).
- **Lives / Lives2**: both exist (4). Every writer is a no-op or reset: Grip.Script L466/473/493, `Handler` L2217, `5hourlives` L9, `PitHandlers` L19 all assign `Lives2 = Lives2` (stubbed). Real writers: MH L2842 (=4), Purchases L78 (=4), WIPE2 L83 (=0). Nothing reads Lives2 to decide death except the Chunin exams check MH L1214/1220. **Lives are effectively not enforced.**
- **Permadeath**: hourly event (`FarsAutopd`, disabled per H note) + Grip kill `WIPE.Wipe` when `PermaDeath` on. Old age wipe (B2). Combat-log wipes (A5).
- **Hunger** start 400 (units differ from the 0.4 threshold in regen; bar divides by `math.huge`). Drops only while healing; no passive drain.
- **Notoriety** reset to 0 on combat log; **Bounty**: `BingoBook.BingoDataHandler` + `Hunted`; reward is a message only.
- **Playtime**: 2 h per day (4 h for kage/Akatsuki/advisor); kicks at 0 outside Studio (`SSS.LoadMenu` L1-30; decrement AH L1837).

### B5. HUD and menus
- `StarterGui.Main.TOGHud` (Frame): Handler (53 lines), Extras (35), HealthBack/ChakraBack/HungerBack Handlers, NAME, AGE, CURRENCY, VillageIcon, Status. Values come via `ReplicatedStorage.Remotes.StatChanged` (H onUpdate fires it for Name, Element1/2, Clan, Village, Age, Currency...) and `Remotes.GetStat` (H L2366-2403: returns any stat by name; Element1/2 return "???" until Known).
- `StarterGui.Main.HealthBar.Handler` (old HUD, still holds the name logic), `StarterGui.Main.Inventory.InventoryHandler` (hotbar), `StarterGui.SkillTree` (+`HandlerOld`), `Workspace.EXPTHINGY`/`HANDSIGNEXP` leaderboard models.
- No stats/attributes screen shows XP-derived values beyond bars, name and age.

---
## C. Problems found (facts)
1. **No separate combat stats**: HP, chakra, tai damage and handsign speed all come from Experience/Rank. Cap of 2372 XP (MH L191) vs Experience clamp 6969 in AH L78 and `RandomRank` testing values 2500/5000 (script is disabled: `SSS.RandomRank` Enabled=false, but it would overwrite every joining player's Rank/XP/Title if turned on).
2. **Stats are computed inside `SCS` scripts** (`MiscHandler`, `AppearanceHandler`) that run on the server (checked in earlier review) but read as `LocalPlayer`; docs flag the same. Re-clones accessories every XP change (docs #14).
3. **Lives system is dead**: Lives and Lives2 are both stubbed (see B4). The "5 hour life" script does nothing. Death-and-lives doc says grip kill costs a life; it does not.
4. **Quick Hands talent breaks hand signs**: sets `HandSignBoost = 1.05` (MH L1471) but sign delay is `0.35 - boost`, so the delay goes negative (instant signs). Other boosts are 0.03-0.07. Also talent list `"Iron Fists"` (`SSS.Code` L125) vs checked `"Iron Fist"` (MH L1386): that talent never applies.
5. **Talents are only rolled by redeeming a code** (SSS.Code L104-135); new characters start with `"None"`.
6. **ChakraFlow** is one random value per server session, not per player (H L302), so all players spawning in a server share it.
7. **New characters get free XP** through the Era fix (B2), and `Rank` default is 1 here but 0 in the template.
8. **Wipe resets Playtime** (daily allowance) and gives a fresh random clan/village each time; there is no way to keep the old clan. `WIPE2.DataReset` (the keep-clan version) has no caller.
9. **Dead/duplicate**: `SCS.MiscHandlerBROKEN` (disabled), `SkillTreeOld`, `HandlerOld`, `Gender` duplicate block, `clanReroll` with no product, `StarterGui...NewLife.Controller` (never runs), `Style` list unused, `BlessingRolled` code commented out, `Strength of a Hundred (old)`.
10. **Client-trusted / unvalidated**: `NamePicker` remote is server-validated (good). `GetStat` returns any stat of the caller only (fine). `Hotbar` writes are now validated (fixed earlier). `UpdateHotbar` toolName 60 chars. No unbounded stat writers found in this pass, but `Age`'s cap comment (8-69) is not enforced (no clamp in onUpdate L883).
11. **Confusing rules**: Title name mismatches (Chuunin/Chunin/Jonin/Jounin) from `progression.md` still apply; rank cooldown constants duplicated in Grip.Script; `Hunger` 400 vs 0.4 threshold.

---
## D. Jutsu casting (current)

### D1. Learning, storage, granting
- **Learn**: client UI `StarterGui.SkillTree` (ScreenGui) -> ClickDetector on nodes of `ReplicatedStorage.SkillTreea.Jutsus.<Tree>.<Node>`, handled by `SSS.PlayerInteraction.SkillTree` (327 lines): checks `Requires` (parent chain via `JutsuFrom`), clan (`IsClanJutsus`), points `IsJutsu.Cost` (L292), then creates `Folder <jutsuName>` in `PlayerData.<name>.Skills` and fires `Remotes.SkillLearnedClient` (L294-324). Webhook logs it.
- **Trees** (`SS.Jutsus.SkillTree.*` mirrors names): Fire 13, Earth 15, Water 15, Wind 12, Lightning 12, Medical 13, Misc 22, Taijutsu 11, Kenjutsu 9, plus ~35 clan/special folders (Uzumaki 6, Yuki 5, Senju 2, Hyuga 3...). Node data on the tree: `Cost`, `Requires`, `Clan`, `Description`.
- **Tools**: `SS.JutsuTools.<name>` = **887** Tool objects (13,155 descendants). `SS.NewJutsuTools` 4, `SS.Tools` 32, `SS.Scroll` 14.
- **Grant**: `MH` ~L2099-2180 (`updateSkills`): for every `Skills` child with a same-named `JutsuTools` tool it clones it to Backpack (skips `DontGive`, destroys tools no longer learned), re-run on `Skills.DescendantAdded/Removing`. Other grants: AH L1614 (dojutsu eyes), MH L902-971 (hard-coded clan tools), `SSS.Code`, `Kakashi Copy` (copy), `ModGuiHandler`, Purchases.
- **Hotbar**: tool names saved in `Hotbar` folder (12 slots) + EightSlot/NineSlot/ZeroSlot strings; UI `StarterGui.Main.Inventory.InventoryHandler` L441-567 -> `Remotes.UpdateHotbar` -> `SSS.PlayerInteraction.HotbarSaving` L15+. The default Roblox toolbar/number keys equip the tool; **equipping then clicking = `tool.Activated`**.

### D2. Cast flow (server-authoritative; no cast remote)
There are **two patterns**:
1. **New (`CastingService.Cast`)**: tool `Script` (e.g. `JutsuTools["Lightning Bolt"].Script`): `tool.Activated` -> builds `packet` from `tool.Stats` (`chakracost`, `cooldown`, `element`, `signs`, `jutsutype`, optional `maxrange/minrange/nohold/noequip/canuseinair/needswater/requiredvalues/chakradrain/holdnochakra/useglobalcooldown/altmove`) -> `SSS.Services.CastingService.Cast(player, packet, tool)` (374 lines). Referenced from **~367 scripts**.
2. **Old inline**: tool `Jutsu` Script does everything itself: `GetTarg` remote from client, range check, `effects.Chakra` compare, `shared.CanAttack`, `CD` bool, subtract chakra, `require(SS.Jutsus[tool.Name]).Jutsu(player, target)`, `LocalCooldown` remote (e.g. `JutsuTools["Chain Pierce"].Jutsu` L15-89).

`Cast` order (CastingService L117-370): resolve player/bot -> load `SS.Jutsus[tool.Name]` module (`Jutsu`, `Jutsu2` for M2) -> block if `Casting` effect, `shared.CanAttack` fails (unless `canUseWhenStunned`/clone), air check, `requiredvalues` -> `tool.CD` (`CD2` for M2) already true -> chakra < cost -> global cooldown (cooldown > 30s or flag) -> set CD -> **chakra cost modifiers**: x0.85 if matches Element1/"All", x1.0 Element2, **x1.5 otherwise** (non Tai/Ken/Gen/None); Water x0.9 in rain (L177-228) -> then by `jutsutype`: `Projectile` (hand signs, then range check, chakra paid, tool unequipped, cooldown, cast), `Instant`, `Charges` (`tool.Amount`), `Aim` (needs target under cursor), `Hold` (signs, cast(true), chakra drain every 0.1 s until `Holding` false, cast(false)).
Cooldown is a timed `wait` then `CD=false`; UI via `Remotes.LocalCooldown`. Damage is done inside each jutsu module via `DamageService` packets (see B3).

### D3. Existing handsign system
- `CastingService.Handsigns` (L8-114): `signs` is **only a count**. Loop `wait(0.35 - sum(HandSignBoost))` per sign; plays `CastingService.Signs` animation frozen at a random TimePosition per sign (no sign identity), plays `SignS` sound with random pitch; after signs the caster **holds** (player loses 0.5 chakra every 4 s while `Holding` true unless `nohold`); aborts if CanAttack fails or tool unequipped; `JutsuS` sound at completion.
- **No key input per sign, no sign sequence, no "handsign limit" value** exists (searched `handsign.*limit`, `signlimit`, `maxsigns`: none). Handsign-named things: `HandSignBoost` effect (rank/XP, talents), `HandsignExperience` stat (trained by the Handsign training minigame, `SSS.Training`), `Workspace.HANDSIGNEXP`, hand sign animation only in `CastingService.Signs` (`DefaultAnims` holds other animations, none for signs).
- **Per-tool `Signs` stat**: 517 tools have it; **256 have >0** (distribution: 1:28, 2:19, 3:27, 4:40, 5:77, 6:23, 7:8, 8:12, 9:4, 10:6, 11:4, 12:5, 13:1, 15:1, 30:1); 261 are 0 (instant). Typical is 5 signs, about 1.75 s base.
- Raw signs-count aside: 2 files call `.Handsigns(` directly; others go through `Cast`.

### D4. Per-jutsu data: where it lives
Scattered **per tool**, not central. `JutsuTools.<name>.Stats` folder (651 of 887 tools have it): `Signs`, `Chakra`, `Cooldown`, `Element`, `JutsuType`, `NoCopy`, optional `M2RequiresSkill`; plus `MinRange`/`MaxRange` NumberValues and `AutoAim` folder directly under the tool (older tools); `CD`, `Holding`, `CD2`, `Holding2`, `Amount` BoolValues/IntValues as runtime state. Unlock cost/prerequisites/clan live separately on the SkillTree node (`Cost`, `Requires`, `Clan`). **Rank is not a per-jutsu requirement** (only skill points + prerequisites). No required-stat field exists. Jutsu behaviour is in `SS.Jutsus.<name>` ModuleScripts (157 top-level entries, 53,971 descendants; `SSS.CleanUp` flattens spec folders into `SS.Jutsus` at runtime).
Example (Chain Pierce): Signs 5, Chakra 30, Cooldown 25, range 15-50. Lightning Bolt: Signs 5, Chakra 25, Cooldown 8, Lightning, Projectile.

### D5. Counts and unusual mechanics
- **887** jutsu tools. Script present on 780 (107 have none, mostly passive/state or gear).
- `JutsuType` where set: Instant 165, Projectile 146, Hold 20, Charges 1, Tai 1, States 1; 340 tools carry a `Holding` BoolValue; **60 have an M2** (`CD2`), 66 `Holding2`; 11 use `Amount` (charges).
- Element tags: Fire 49, Water 46, Tai 55, None 44, Wind 21, Lightning 21, Earth 20, Ken 5, Sand 3, Flame 3, others singletons.
- Name-based mechanic families (counts by name): **Cloak 35**, Clone 18 (shadow clones; `Stats.Shadow Clone` path in Cast L184), Sage 11 (Sage/senjutsu with `SenjutsuChakra`), Summon 11, Curse 10, Susanoo 6, Gate 3 (Eight Gates, `GatesEXP`), Mode 3, Transform 2, Tailed Beast 2 (+ Orochimaru Form, Tenseigan, Kamui, Flying Thunder God, Body Steal, Puppetry, Gourd/Sand, Chidori, copy ability). These do not fit "cast once" and are toggles/transformations/held states, so they need their own handling in any rework.
- Special casters: `Kakashi Copy` (copies tools), `Body Steal`, `Strength of a Hundred`, Dojutsu tools given by eye type (AH L1614), Taijutsu styles (`SSS.Services.CombatFunctions.<Style>.Light`) which are M1 combat, not jutsu tools.

---
## Rework opportunities (facts, not design decisions)
1. Character creation has exactly two player inputs (name, gender); village, clan, elements and looks are all rolled in `H.playerAdded` and cannot be seen or re-chosen before spawn. A UI would need only `GetNewData` (already exposes a full fresh roll) plus a pending-character gate in `ChooseName`.
2. The wipe path regenerates everything via `GetNewData`, so a "keep clan/village/looks" or "choose after wipe" option needs one change in WIPE L150-189 (a keep-list already exists in the unused `WIPE2.DataReset`).
3. All stats derive from Experience/Rank/HandsignExperience (B3). Adding real stats means new values in H's `addValue` list plus consuming them in MH L759-766 and DamageService L372-400.
4. `Lives`/`Lives2`, `Blessing*`, `Style`, `Talent1` roll, `ChakraFlow` are present but inert or inconsistent (C3-C6).
5. Hand signs today are a count and a timed delay (`CastingService.Handsigns`), driven by `HandSignBoost` (one number per character). The `Signs` stat exists on 256 tools; a sign sequence/key input would replace L8-114 only, and `Cast` already centralises 367 scripts but the old inline pattern also exists (Chain Pierce); the split between the two was not counted.
6. Per-jutsu data is spread over `Stats` folders on 651 tools plus loose Number/Bool values; there is no central table for chakra cost, cooldown, rank, element.
7. Tools-in-backpack granting lives in MH L2099-2180 and equips by Roblox tool slots; a cast button + key presses would bypass `tool.Activated` for 780 tool scripts.
8. Quick Hands (1.05 boost), "Iron Fists" name mismatch, the Era free-XP and the `Age` clamp are small independent fixes.
