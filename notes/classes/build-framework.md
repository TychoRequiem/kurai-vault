---
tags: [classes]
date: 2026-12-20
---
# Build note: class/casting framework (2026-12-20)

Everything is inert unless `KuraiFlags.ClassesEnabled` is true or the server is Studio. The old jutsu tools keep using `Services.CastingService`.

## Paths
- `ReplicatedStorage.Kurai.Remotes`: RemoteFunctions `GetClassInfo`, `SetBuild`, `Sign`, `Release`, `Ability`, `DevGrant` (Studio only); RemoteEvents `CastMode`, `Learned`.
- `ReplicatedStorage.Kurai.ClientSignals`: BindableEvents `SequenceChanged`, `CastResult`, `Learned`.
- `ServerScriptService.Kurai.ClassService` (Module), `.CastingService` (Module), `.FrameworkBootstrap` (Script, calls both `init()`), `.Abilities` (Folder) with `_Test` (Studio-only test kit).
- `StarterPlayer.StarterPlayerScripts.KuraiCasting` (LocalScript, input only, no UI).
- Edits (marked `KuraiClasses 2026-12-20`): `Services.CombatGuard` refuses Light/Heavy/Block(true) while the player attribute `KuraiCastingMode` is set; `StarterPack.Blessing` ignores V in casting mode.

## Controls as built
- Z (UIS, not gameProcessed) toggles mode. In mode, a CAS bind (priority High+1000, Sink) takes 1-6, G, V, C, M1. That makes the hotbar, the crouch key (C) and `Grip` (V) see gameProcessed = true, so they stay quiet.
- Signs: client pre-gates on `KuraiSignDelay`; the server re-checks using `StatsService.signDelay` with 0.05 s slack. Ninjutsu class: first sign free (`KuraiFirstSignFree`). After a wrong sign the next one waits the delay again.
- Parse: Nature(1) → Form(1 or "6x") → Modifiers (max `Rules.jutsuMaxMods`, no duplicates). Wrong = unknown code, nature not in `RevealedNatures` (skipped if the field is missing), Form `everyone=false` without the Ninjutsu class, too many mods, or code 66 when the caster doesn't own `bySubclass[subclass]`. A wrong sign resets the sequence for free.
- A successful cast (M1 or G/V/C) leaves the mode (`CastingService.Config.exitAfterCast`). Getting `Stunned`/`Stunnedd`/`Ragdolled`, dying or respawning exits too (server → `CastMode(false, reason)`). Effects `ChakraSealed` + `Shared.CanAttack` block casting.
- **C in `StarterCharacterScripts.Input` = crouch toggle** (`keyBinds.Crouch`). It checks gameProcessed, so it's sunk in mode. Z users: WallWalk (wip)/(wip22) and the HandsignTraining LocalScript are all disabled, so no conflict.
- Assets: existing only. Handsigns use the old `Services.CastingService.Signs` animation, frozen at a per-sign TimePosition (one pose per sign 1-6), and its `SignS` sound.

## UI contract (for the Fable agent)
- `SequenceChanged(true, nil, {})` on entering the mode or after a wrong sign. `(true,"jutsu",{"1","61","4"})` while signing (a lone "6" shows as a pending token). `(true,"class",{"G"})` while G/V/C is in flight. `(false)` on leaving the mode (exit, cast, hit).
- `CastResult(ok, reason)`. Reasons: `wrong`, `cooldown`, `chakra`, `not built`, `nothing equipped`, `busy`, `sealed`, `incomplete`, `no signs`.
- Cooldown attributes on the player: `KuraiCD_<key>` = server time it ends, `KuraiCDLen_<key>` = length. Keys: `G`/`V`/`C`; `Jutsu` = shared 0.4 s gap between any two jutsu; `Jutsu_<identity>` = per-jutsu cooldown. Identity = nature|form|sorted mods, sanitised to `[%w_]`, e.g. `KuraiCD_Jutsu_Fire_Ball_Large`. A 66 form or modifier uses its part id (`Jutsu_Fire_Nin_Dragon`); a Nature-only flick is `Jutsu_Fire`.
- `GetClassInfo()` → `{class, subclass, utility, ownedParts, builds={G={action,mods}}, rank (StatsService.rankTier), canEdit}`.
- `SetBuild(slot, actionId, modIds)` → `ok, reason`. A nil or "" action clears the slot. Reasons: `in combat`, `not at a training place`, `bad slot`, `not an action`, `not a modifier`, `jutsu part`, `not learned`, `wrong class`, `too many modifiers`, `incompatible`, `already equipped`, `disabled`.
- Player attribute `KuraiCanTrain` = `canEditBuilds(player)`, refreshed every 0.5 s by ClassService (switch-on only); the UI opens the builder only while it's true.
- `ClientSignals.Learned(partId, source)`: relayed from the server when `grantPart` runs (immersion: a diegetic line only).

## API for kit / content agents
- `ClassService.grantPart(player, partId, source)` → true, or false + "already known"/"unknown part". `setClass(player, classId, subclassId?)` (a class change clears builds), `setSubclass`, `setUtility`, `revokePart`, `ownsPart`, `getEquipped(player, slot)`, `isJutsuPart(part)`.
- `ClassService.canEditBuilds(player)`: the one tuning point. Out of combat (`PlayerData.InCombat`) AND (within `CAMPFIRE_RADIUS` = 12 of a `workspace.QoL.Campfires` child, or inside a `TrainingGround` model's bounding box + `TRAINING_MARGIN`).
- Training areas found: 14 `TrainingGround` models under `Workspace.MapExpansion` (`PointsOfInterest` in each region, plus Mistwatch/BambooHollow/ShaleQuarry). Also `Workspace.TrainingBoard` and `Workspace.Missions.Dojo` (folders, not used).
- Executor: `Abilities.<action.class>` (for a class "all" action: the player's class); jutsu: `Abilities.Jutsu`. Return `{execute = function(ctx) end}`. Execute runs in task.spawn + pcall after chakra is taken and the cooldown has started.
- ctx: `player, character, aim (clamped to 500 studs), abilityKey, chakraCost, cooldown, kind ("class"|"jutsu"), classId, subclassId, stats (StatsService view: ctx.stats.jutsuDamageMult() etc., .module = raw), combat (CombatCore), damage (DamageService)`.
  - Class: `build={action, mods, actionId, modIds}`. `modsHave(tagOrId)`. `value(key, default)` = action value, plus each mod's same key, times each mod's `<key>Mult`.
  - Jutsu: `jutsu={codes, nature, form, formPart (66), mods, modParts, advantage}`, `damageMult` (StatsService). `value(key)` = formPart.values or form.base, times mods' `mult[key]`.
- Cost: class = action.chakra + mods' chakra; cooldown = action.cooldown + mods' cooldownAdd. Jutsu = form base chakra (or the 66 part's) × mods' mult.chakra + 66 mod part chakra, × `jutsuCostMult`. Jutsu cooldown (owner): per jutsu = the larger of Form.cooldown and the 66 part's cooldown, plus each modifier's cooldownAdd (the larger of the Modifier's and its 66 part's). A Nature-only flick costs `Config.flickChakra` 10 and has `Config.flickCooldown` 1.5 s. Between any two jutsu there's a shared `Config.jutsuGap` of 0.4 s. A 66 modifier part's `values.chakraMult` also scales cost. `ctx.abilityKey` = the `Jutsu_<identity>` key; `ctx.jutsu.identity` = "Fire|Ball|Large".
- ClassData edits (cooldown fields only, marked): Forms Ball 4, Stream 6, Wave 7, Spear 5, Wall 8, Dome 12, Clone 14, Armour 16, Barrage 12, Trap 10, SubclassForm 18. Modifier cooldownAdd: Large 2, Fast 0, Multiple 2, Homing 1, Charged 1, Lingering 2, Delayed 1, Piercing 1, Explosive 2, Split 2, SubclassModifier 2. Parts Nin_Echo and Nin_Overcharge cooldownAdd 4.
- Jutsu cooldown test (2nd playtest, temporary Jutsu executor in the Server datamodel only): Fire Ball Large cost 26, cd 6, and a repeat was refused (`cooldown`). Wind Stream, a Fire flick (cd 1.5) and Fire+66 → Nin_Dragon (cost 70, cd 18) all worked. Attributes were set as above, gap length 0.4. Not shown: whether the 0.4 s gap blocks a second jutsu (Studio round trips were longer than 0.4 s).
- Follow-ups for the jutsu executor (compile-checked only, not playtested):
  - Cost uses a 66 modifier part's `values.chakraMult`; if missing, the fallback is `Config.chakraMultFallback` (Overcharge ×2, Echo ×1.6).
  - M1 now releases on **button up**. The client sends the hold time and the server clamps it to 0–2 s as `ctx.holdTime`.
  - Professor: `ctx.powerMult = 0.75` when the nature isn't in the player's rolled `Natures` (else 1). `ClassService.getNatures(player)` is new.
  - `GetClassInfo` now also returns `maxModifiers`.
- **Found during that test:** `ServerScriptService.Kurai.StatsService` failed to compile ("line 250: Expected 'end'"), so the stats fallbacks were used (sign delay 0.35, cost mult 1). Stats agent to fix.

## Dev path (Studio only)
`Remotes.DevGrant:InvokeServer(classId, {subclass=?, anywhere=true?, build={slot,action,mods}})`: sets the class and grants all of that class's parts (source `{kind="dev"}`). It also sets `KuraiDevAllNatures`, and with `anywhere` sets `KuraiDevAnywhere` to skip the place check. The handler returns false outside Studio. `_Test` class/parts resolve only in Studio.

## Playtest (1 run): all PASS
- Z → `Seq true`; 1, 2 → `jutsu 1` → `jutsu 1,2`. In mode, pressing 1 equipped no tool; out of mode, 1 equipped the Katana (control).
- C in mode reached the class handler ("nothing equipped"); no crouch seen.
- G with the test build: `Res true`, chakra −25, `KuraiCD_G` / `KuraiCDLen_G` = 5, mode exited. G again inside the cooldown → `cooldown`.
- Two signs in parallel → second `too fast`. A wrong sign (nature 1 + non-everyone form 3, a first sign of 6, or a 2nd jutsu mod) → `wrong` and the sequence resets.
- Release → `not built` (no `Abilities.Jutsu` yet).
- SetBuild away from a campfire → `not at a training place`. At a campfire: incompatible, too many, not learned, bad slot, already equipped and `Nin_Array` (jutsu part) were all refused; a valid build saved; clearing a slot worked.
- Stunned added while signing → mode off, client `Seq false`, sign track stopped. CombatGuard refused Light while in mode and allowed it after; block release is always allowed.
- I reset the test player's Class/OwnedParts/Builds values before stopping. No errors from the new scripts.

## Open items
- Jutsu executor `Abilities.Jutsu` (kit agent).
- Learning jutsu Forms (immersion) is not gated beyond everyone/Ninjutsu/66 ownership.
- The modifier talent uses the `KuraiModTalent` attribute (placeholder).
- Input Action System is the modern path, but the game uses UIS/CAS and the sink needs CAS, so I kept CAS.
- Weapon tools with their own Z/G/V keys (Kabutowari, Paths, Kagune Mut1/6) aren't sunk unless they check gameProcessed. Not checked.
