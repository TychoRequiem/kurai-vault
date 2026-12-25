---
tags: [classes]
date: 2026-12-20
---
# Plan: shared class-kit helper `_Kit` + coding rules (2026-12-20, planner: Opus)

For the 5 kit plans: [[plan-kit-kenjutsu]] · [[plan-kit-ninjutsu]] · [[plan-kit-genjutsu]] · [[plan-kit-medical]] · [[plan-kit-fuinjutsu]]. Reference build: [[build-taijutsu]].
**Nothing is coded until the owner has reviewed the plans.** Numbers live in `ReplicatedStorage.Kurai.ClassData` (owner edits them there); the plans only name the keys.

## Build order
1. `_Kit` (Sonnet, one coder, first). 2. Ninjutsu (Haiku) as the smoke test of `_Kit`. 3. Medical (Haiku). 4. Kenjutsu (Sonnet). 5. Fuinjutsu (Sonnet). 6. Genjutsu (Sonnet, needs the client script). Lead does the shared changes (bottom) before 4-6 where marked.

## How a class ability runs (already built, don't touch)
- `CastingService.onAbility` (G/V/C): checks ownership/equip/cooldown/`canAct` (blocked by Effects `ChakraSealed`), **takes chakra + starts the cooldown first**, then `task.spawn(pcall(executor.execute, ctx))`. Executor = `Abilities.<action.class>` (`getExecutor`, needs `execute`).
- `ctx` fields: `player, character, aim (Vector3), abilityKey ("G"/"V"/"C"), chakraCost, cooldown, stats, combat (CombatCore), damage (DamageService), classId, subclassId, kind="class", build = {action=PartDef, mods={PartDef}, actionId, modIds}, modsHave(idOrTag), value(key, default)`.
- `ctx.value(key, d)` = action value (or d) **+ each mod's same key, x each mod's `<key>Mult`** (so `damage` already includes Heavy/Quick `damageMult`). Mod-only keys (e.g. `sizeMult`, `powerMult`, `radius` on a modifier) → `Kit.mv` / `Kit.modsMult`.
- Jutsu-slot parts (`Nin_Dragon/CloneAssault/Array/Overcharge/PointBlank/Echo`) run in `Abilities.Jutsu` already: class kits ignore them.

## `_Kit` API (`ServerScriptService.Kurai.Abilities._Kit`, ModuleScript, no `execute`)
Source lines: **T** = `Abilities.Taijutsu`, **P** = `Abilities._Placeholder`. Lift, don't rewrite.
| Function | Does | Lift from |
|---|---|---|
| `Kit.classOf(player) -> string` / `Kit.subOf(player, classId) -> sub?` | PlayerData Class/Subclass; subOf nil unless `StatsService.enabled()` and Class == classId | T 28-44 |
| `Kit.passive(classId, sub?) -> values` | class or subclass `passive.values` ({} if none) | T 45-51 |
| `Kit.newState(ctx, opts) -> S?` | builds S: ctx, player, character, humanoid, root, effects, actionId, castId (`opts.tag..n`), hitCount, hitSet, `ws = WeaponStats.resolve(character, opts.weapon)`, `dmgMult = StatsService.meleeMult(player, opts.scaling)` (or `jutsuDamageMult` if `opts.jutsu`), `postureMult`, `kbMult`, `sizeMult = Kit.modsMult(S,"sizeMult")`, `powerMult = modsMult("powerMult")`, `speedMult = modsMult("speedMult")`. nil if no humanoid/root/Effects | T 697-731 |
| `Kit.run(A, ctx, opts)` | `S = newState`; `fn = A[ctx.build.actionId]` (warn if missing); `CombatCore.track`, `stopCounter`; `fn(S)`; returns S | T 697-734 |
| `Kit.mv(S, key, d)` / `Kit.modsMult(S, key)` | first modifier's own value / product of all mods' `values[key]` (default 1) | T 189-195 |
| `Kit.fx(name, parent, life)` / `Kit.burst(pos, {name=n})` / `Kit.ring(pos, r, color, life, transp)` | clone a DamageService child or CombatCore.Sounds sound / emit at a point / flat neon disc | T 59-89, P 57-71 |
| `Kit.asset(path, cf, life) -> Instance?` | clone by dotted path (e.g. `"ServerStorage.Assets.Throw.ExplosiveTag"`), anchored, no collide/query/touch, Debris | new (small) |
| `Kit.anim(S, name, speed, stopAfter, startAt)` | DefaultAnims track, Action2, segment via startAt/stopAfter; nil if missing (never error) | T 92-107 |
| `Kit.alive(m, self)` / `Kit.enemies(S, pos, r)` / `Kit.allies(S, pos, r, includeSelf)` | `workspace.Alive` scan sorted by distance; enemies skip `CombatCore.areSquadmates`, allies = only squadmates (+ self) | T 109-130, P 86-108 |
| `Kit.front(S, range)` / `Kit.inFront(S, range, width)` / `Kit.nearestToAim(S, range, maxAimDist)` | target pickers | T 131-133, P 110-118, P 279-286 |
| `Kit.lock(S, dur, speed)` / `Kit.push(root, vel, t, vertical)` / `Kit.slide(S, dir, dist, time, stopFn)` / `Kit.stunned(S)` | caster lock, knockback, **network-ownership dash**, stun check | T 135-177 |
| `Kit.teleport(S, dir, dist) -> pos` | raycast-clamped blink (stop 3 studs before walls), ownership like slide | P 193-205 |
| `Kit.startup(S, base)` | `(ctx.value("startup", base) + sum startupAdd) / attackSpeedMult`; skips (and clears) if player attribute `KuraiFlowingUntil` > now | T 348-375 minus Absorb |
| `Kit.hit(S, v, o) -> landed` | one `DamageService.damage` packet, `combat=true, attackKind="Class"`; o = {damage, posture, stun, kb, kbTime, kbY, anim, blockable, parryable, typee, element, extra = {packet fields e.g. burntime, chakradrain}}; damage x `S.dmgMult`; returns false if blocked/parried/subbed; `S.onLanded(v)` callback if set | T 200-239 |
| `Kit.isGuarding(v, S)` / `Kit.inParryWindow(v)` | target blocking in cone / inside parry window | T 180-185, 215 |
| `Kit.stun(v, d)` / `Kit.root(v, d)` / `Kit.slow(v, frac, d)` | Stunned+Speed / Speed -99999 + Jump only (can attack) / `Speed = -floor(WalkSpeed*frac)`; all `CombatCore.addTimed`, values get attribute `Kurai=true` so Purify/Release can find them | P 120-125 |
| `Kit.dot(S, v, dps, dur, kind)` | 1 s ticks via `Kit.hit` (blockable/parryable=false, posture 0, stun 0); kind "Bleed"/"Poison" tags `Effects.Kurai<kind>` (stack count attribute); stops on death | new |
| `Kit.heal(S, target, amount) -> healed` | **guards:** number, not NaN/inf, >0; target is self or squadmate (`areSquadmates`), Health>0, no Effects `Knocked`; x1.1 if target is Medical (Medical Knowledge); `Health = min(MaxHealth, Health+amt)`; HealParticle fx | P 159-191 (fixed) |
| `Kit.chakra(char) -> NumberValue?` / `Kit.addChakra(char, n)` | Effects.Chakra; clamp 0..`StatsService.maxChakra(player)` (NPC: current), same NaN/inf guards | new |
| `Kit.refund(S, frac, cd)` | gives back `ctx.chakraCost*frac`, `CastingService.startCooldown(player, ctx.abilityKey, cd)` (used when an action can't run, e.g. no weapon) | T Air Strike ground branch |
| `Kit.projectile(S, o)` | moving anchored visual (o.visual or neon ball), o = {dir, speed, range, radius, pierce, onHit(v,pos), onEnd(pos)}; hits enemies only | P 334-374 |
| `Kit.fan(dir, count, deg) -> {dirs}` | spread directions | P 258 |
| `Kit.natureOf(player)` / `Kit.natureHit(S, v, dmg, dur)` | first of `ClassService.getNatures`; Infused effect: Fire `burntime=dur`, Lightning stun 0.4, Wind posture x1.5, Earth stun 0.6, Water slow 0.3 + small kb | new |
| `Kit.track(S, inst, kind, life)` / `Kit.count(player, kind)` / `Kit.oldest(player, kind)` / `Kit.cleanup(player)` | world objects in `workspace.KuraiClassObjects` with attributes Owner(UserId)/Kind/ExpiresAt; cleanup on CharacterRemoving + PlayerRemoving (connected once at require) | new |
| `Kit.gate(classId) -> fn(character) -> player?` | for hooks: player of character if switch on and Class == classId | T 740-742 + 37 |

## Hooks (passives)
- Each class module may export `M.hooks = {}` with Taijutsu's names: `postureMult(source, receiver, packet)`, `parryWindowMult(character)`, `blockedDamageMult(victim, packet)`, `stringLength`, `animIndex`, `afterSwing`. Return **nil = unchanged**. Every hook starts with the class gate: `local p = gate(character); if not p then return nil end`.
- **Today `CombatCore.kuraiHook` loads only `Taijutsu.hooks`** (CombatCore L37): other classes' hooks are dead until the lead change S1.

## Coding rules (every coder)
- Studio `Kurai: The Return` (placeId 18519811112). Edit via `execute_luau` + `ScriptEditorService:UpdateSourceAsync`; before writing, `loadstring(newSource)` must compile (assert). No `--` comments inside a call or table constructor. Header line 1: `-- KuraiClasses 2026-12-20: <Class> kit`.
- Back up the placeholder first: clone to `ServerStorage.KuraiCombatOld.<Class>_placeholder_2026-12-20`.
- Only touch `Abilities.<Class>` (and `_Kit` for its coder). Never edit Taijutsu, Jutsu, CastingService, ClassService, ClassData, CombatCore, Input, StarterGui, Lighting. Need something else → "Needs" in your note.
- Existing assets only (DefaultAnims, DamageService children, CombatCore.Sounds, ServerStorage.Assets, JutsuFXFolder). A missing anim/asset = skip silently.
- All damage via `Kit.hit` (DamageService, `combat=true`). All heals via `Kit.heal`. All chakra changes via `Kit.addChakra`.
- **No playtests by coders.** Finish with `notes/classes/build-<class>.md` (≤60 lines: paths, parts done, stubs, Needs). Reports are checked by Opus afterwards.

## Shared-script changes for the lead (not for coders)
- **S1 CombatCore.kuraiHook (L28-45):** load `hooks` from every `Abilities.<Class>` (Taijutsu, Kenjutsu, Ninjutsu, Genjutsu, Medical, Fuinjutsu); numbers multiply, nil skipped. Needed by Ken/Med/Gen passives.
- **S2 new hook site `damageMult(source, victim, packet)`** in CombatCore.onHit / DamageService before HP loss (Blade Discipline +15% weapon hits, Severing M1 x0.75, Resonance +15%). Also pass the parrier as `source` at CombatCore L429 (Ken parry posture +20%).
- **S3 CastingService free recast:** if `executor.recast and executor.recast(player, slot)` returns true, run it with no chakra/cooldown (Seal Tag detonate, Blade Throw recall). Plans work without it (auto-trigger fallback).
- **S4 Jutsu export:** `Jutsu.addDefence = addDefence` + a tiny `Jutsu.classDefence(ctx, natureId, D)` that builds a minimal cast, so Chakra Shield / Barrier stop jutsu (and later Absorb/Reflect). Without it they only block bodies and class projectiles.
- **S5 Genjutsu net:** approve `ReplicatedStorage.Kurai.Remotes.GenjutsuBreak` (RemoteEvent) + new LocalScript `StarterPlayer.StarterPlayerScripts.KuraiGenjutsuClient` (screen effects via Camera-parented Blur/ColorCorrection, **not** Lighting, no GUI). Key X (free in core scripts; only old tools/trainings use it).
- **S6 regen/cost passives:** natural-regen script (Medical +25%, Battle Healer regen while tagged), Fuinjutsu seal cost -15% and Ninjutsu jutsu cost -15% (not found in `statCall jutsuCostMult`): verify/add in CastingService.
- **S7 UI (Fable):** Diagnose readout (`KuraiDiagnose` attr), Ward/Sensor alert (`KuraiWardAlert` attr), Blackout vision circle, Mind's Eye "in genjutsu" marker, Seal Script seeing Hidden seals.
