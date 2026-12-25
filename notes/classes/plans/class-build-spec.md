---
tags: [classes]
date: 2026-12-20
---
# Class system build spec (2026-12-20): shared by all build agents

Design sources (read only what your task needs): `notes/classes/next-overhaul-character-stats-jutsu.md` (decisions), `2026-12-20-class-{taijutsu,ninjutsu,kenjutsu,medical,fuinjutsu,genjutsu}-draft.md` (kits), `asset-library.md` (reusable VFX/anims/sounds), `combat-tuning-1.md` (combat patch).

## Ground rules
- Place: Kurai: The Return, Team Create (edits are live in the shared session; nothing goes live until the owner publishes). Call `list_roblox_studios` and pick placeId 18519811112.
- Lighting may be changed (owner, 2026-12-22): back it up first, never clear it. Don't copy TOG scripts/webhooks/Adonis. Keep personal details private.
- **Token efficiency first:** narrow searches, compact outputs, no source dumps. Edit scripts with `ScriptEditorService:UpdateSourceAsync` via `execute_luau`, replacing exact strings with asserts (`multi_edit` fails on whitespace). Never put a `--` comment inside a call or table.
- **Behind a switch:** everything new is inert unless `ReplicatedStorage.KuraiFlags.ClassesEnabled` (BoolValue, default **false**) is true **or** `RunService:IsStudio()` is true. The live game must behave exactly as now with the switch off.
- **Ownership:** only edit the instances your brief names. If you need a change elsewhere, write it under "Needs from others" in your note.
- **Playtests:** only when your brief says so, one at a time. Start the character by firing `PlayerGui.Load.Script.RemoteEvent` from the Client (then `"Done"`). Don't `require()` game modules from `execute_luau` expecting the live instance (the command context gets its own copy).
- Mark edits to existing scripts with a `KuraiClasses 2026-12-20` comment.
- Finish with a vault note `notes/classes/build-<your-piece>.md`: what was built (paths), the API, what's tested, open items. Keep it under ~80 lines. Reply in ≤10 lines.

## Layout (new instances)
```
ReplicatedStorage.KuraiFlags.ClassesEnabled        BoolValue (false)
ReplicatedStorage.Kurai.ClassData                  ModuleScript: pure data (agent: data)
ReplicatedStorage.Kurai.Remotes                    Folder of RemoteEvents/Functions (agent: framework)
ServerScriptService.Kurai.StatsService             ModuleScript + bootstrap Script (agent: stats)
ServerScriptService.Kurai.ClassService             class/subclass/parts/builds/loadout (agent: framework)
ServerScriptService.Kurai.CastingService           Z mode, signs, G/V/C, M1 release (agent: framework)
ServerScriptService.Kurai.Abilities.<Class>        ModuleScripts: part executors per class (kit agents)
StarterPlayer.StarterPlayerScripts.KuraiCasting    client input only, no UI (agent: framework)
StarterGui.KuraiClassUI                            ALL class UI: centre sequence display, bottom-left cooldowns, builder/loadout menu (agent: UI, Fable only)
ReplicatedStorage.Kurai.ClientSignals              Folder of BindableEvents (agent: framework creates)
```

## UI contract (framework provides, UI consumes; owner: **all UI is done by the Fable agent only**)
- `ClientSignals.SequenceChanged` (BindableEvent, fired by KuraiCasting): `(active: boolean, kind: "jutsu"|"class"|nil, keys: {string})`, e.g. `(true, "jutsu", {"1","61","4"})` while signing, `(false)` on exit/cast/cancel. `ClientSignals.CastResult`: `(ok: boolean, reason: string?)`.
- Cooldowns: the server sets player attributes `KuraiCD_<abilityKey>` = server time the cooldown ends (`workspace:GetServerTimeNow()` base), plus `KuraiCDLen_<abilityKey>` = length. abilityKey = "G"/"V"/"C" or "Jutsu".
- `Remotes.GetClassInfo` (RemoteFunction) → `{class, subclass, utility, ownedParts = {partId...}, builds = {G={action, mods}, V=..., C=...}, rank}`. Part details come from `ClassData`.
- `Remotes.SetBuild` (RemoteFunction) `(slot, actionId, modIds)` → `ok, reason` (server validates ownership, slots, incompatibilities, max modifiers).
- The menu opens with a key the framework doesn't use (suggest **K**), and only out of combat.

## Immersion (owner, 2026-12-20): applies to every piece
Everything in the class system **comes to the player as they progress through the game**, in the world, not from menus.
- **Nothing is handed out up front.** A new character has no class, no parts and no builds. Each part, subclass, utility and jutsu form is learned **through an in-world moment**: a teacher or NPC showing you, reading a scroll, an academy lesson, an exam, an event, or an insight from a real fight or from training.
- **No gamey popups** ("Unlocked!", XP numbers, achievement toasts). When something is learned, show it diegetically and briefly (a line of text like a thought or a teacher's words, a sound, an animation).
- **Building abilities is training.** It happens at the right places/states (training grounds, resting at a campfire, meditating), not anywhere at any time.
- Every part in ClassData carries an `unlock.source` describing **where and how** it's learned in the world (e.g. `{kind="teacher", who="Academy taijutsu instructor"}`, `{kind="scroll"}`, `{kind="insight", trigger="land 50 launches"}`, `{kind="exam", exam="Chunin"}`). The content agents build those sources later; the framework only needs `grantPart(player, partId, source)` and a client signal `ClientSignals.Learned(partId, source)` for the diegetic message.

## Assets (owner, 2026-12-20)
- **Use the existing animations** (e.g. `ReplicatedStorage.DefaultAnims`, the jutsu/weapon animations listed in [[asset-library]]) and **break them into parts if needed**: play a segment of a longer animation via `TimePosition` + stop/`AdjustSpeed`, or chain pieces. The same goes for existing VFX, sounds and meshes.
- **Don't generate new assets** (no AI-generated meshes/animations/textures, no uploads).

## Controls (owner-final)
- **Z** enters casting mode: no animation; the centre of the screen shows only the sequence being entered (caster only). Q = dash, R = substitution, T = throw, E = push, F = block/parry stay as they are.
- In casting mode: **1–6** are handsigns (each plays a handsign animation; others see only animations) → **M1 releases** the jutsu at the mouse. **G/V/C** fire the equipped class ability **instantly on the key press**.
- A wrong sign resets the sequence for free. Full movement while signing; no attacking or blocking; getting hit cancels it. Delay per sign = Handsign Speed (0.35 s at 0 → 0.12 s at 100). Ninjutsu class: the first sign has no delay.
- In casting mode the hotbar must **not** react to 1–6 (`Inventory.InventoryHandler` binds them): sink them with a higher-priority ContextActionService bind while the mode is active.
- Known key users to avoid breaking: Z (`StarterPlayerScripts.WallWalk (wip)`/`(wip22)`, check whether enabled; HandsignTraining), C (`StarterCharacterScripts.Input`, find out what it does and report). X = genjutsu break (Kai), later.
- **Casting mode closes after every successful cast** (owner confirmed): press Z again for the next one (`Config.exitAfterCast = true`).
- **Cooldowns (owner):** each jutsu has its own cooldown from its parts (Form cooldown + Modifier cooldownAdd); between different jutsu there's only a minimal global gap (0.4 s).
- No ability list is ever shown on screen; **only cooldowns show, bottom left**.
- Everything costs **chakra** (`Effects.Chakra`), no stamina.

## Data model: `ClassData` schema
```lua
ClassData.Classes[id] = { id, name, mainStats = {"Health","Strength|Dexterity"}, qualify = {lesson="Taijutsu", stat={any={"Strength","Dexterity"}, min=10}},
  passive = {id, name, desc, values = {...}}, subclasses = {subId,...}, utility = {id, name, desc} }
ClassData.Subclasses[subId] = { id, class, name, scaling = "Strength"|"Dexterity"|nil, passive = {...}, action = partId, modifier = partId }
ClassData.Parts[partId] = { id, class = classId|"all", kind = "Action"|"Modifier", name, desc,
  chakra = n, cooldown = n (Actions) | cooldownAdd = n (Modifiers),
  unlock = { rank = "Genin"|..., stat = {name, min}, subclass = subId, loot = true },
  tags = {"air","launch",...}, incompatible = {partId,...}, values = {...} }   -- numbers the executor reads
ClassData.Jutsu = {
  Natures   = { [sign] = {id, name, effect} },            -- 1 Fire 2 Wind 3 Lightning 4 Earth 5 Water
  Forms     = { [code] = {id, name, base = {damage, chakra, cast}, everyone = bool} },  -- codes "1".."5","61".."66"
  Modifiers = { [code] = {id, name, mult = {...}} },      -- codes "1".."5","61".."66"
  Advantage = { Fire = "Wind", Wind = "Lightning", Lightning = "Earth", Earth = "Water", Water = "Fire" },
}
ClassData.Rules = { maxModifiers = {base=2, talent=4}, equipSlots = {"G","V","C"}, jutsuMaxMods = {default=1, Ninjutsu=2},
  rankCaps = {Academy=20, Genin=40, Chunin=60, Jonin=80, Top=100}, offClassCapFrac = 0.6 }
```
A **build** (stored per player) = `{ slot="G", action=partId, mods={partId,...} }`. A **jutsu** is parsed live from signs: Nature(1) → Form(1 or 2 signs, 2-sign codes start with 6) → Modifiers.

## Player data (agent: stats owns `DataStore.Handler` edits for ALL new fields)
New keys in the Handler keys table + values in `ServerStorage.PlayerData.<name>`: `Health`, `Chakra`, `Strength`, `Dexterity`, `NinjutsuStat`, `HandsignSpeed` (IntValue 0–100), `Class`, `Subclass`, `Utility` (StringValue ""), `OwnedParts` (StringValue JSON array), `Builds` (StringValue JSON), `Natures` (StringValue JSON, hidden from the client until revealed), `RevealedNatures` (StringValue JSON), `Level` (IntValue 1), `LevelXP` (IntValue 0), `JutsuPoints` (IntValue 0). Existing fields stay as they are.

## Stats formulas (owner-approved, 0 → 100)
Health: max HP 150 → 600, max posture 100 → 130 · Chakra: pool 250 → 1150 · Strength: Str-style melee damage +0 → +60%, posture damage +0 → +30% · Dexterity: Dex-style melee damage +0 → +60%, attack speed +0 → +15% · Ninjutsu: jutsu damage +0 → +60%, jutsu chakra cost −0 → −20% · Handsign Speed: sign delay 0.35 → 0.12 s. Clan multipliers (Senju HP ×1.2, Uzumaki chakra ×1.5) stay. Caps: by rank (above); class main stats reach the cap, other stats 60% of it. Class main stats train 25% faster.

## Ability runtime contract (framework provides, kit agents implement)
```lua
-- ServerScriptService.Kurai.Abilities.<Class> returns:
return { execute = function(ctx) end }
-- ctx = { player, character, build = {action=PartDef, mods={PartDef...}}, aim = Vector3 (mouse hit),
--         stats = StatsService view, combat = CombatCore (hit/posture/stun helpers), damage = DamageService,
--         modsHave = function(tag) -> bool, value = function(key, default) -> merged number from parts }
```
CastingService validates server-side (owns the part, is equipped, enough chakra, off cooldown, not stunned/busy), takes chakra, starts the cooldown, then calls `execute`. Damage always goes through `DamageService`/`CombatCore` so blocking, parrying, posture and combat tags keep working.
