---
tags: [classes]
date: 2026-12-20
---
# Plan: Kenjutsu class kit (2026-12-20, for owner review)

Same shape as Taijutsu: 1 Action + Modifiers = one move on G/V/C (Z → key). Every move needs **a weapon in hand** (a Tool the combat system knows); with none, it fizzles: half the chakra back, 1 s cooldown. Damage scales off Dexterity (light/dual/chained) or Strength (heavy blades, staffs), set by the weapon; Heavy Blade forces Strength, Blade Dancer Dexterity. **No air combo** (Taijutsu only). Every hit goes through normal combat: block, parry, posture.

## Actions
- **Draw Cut:** a quick-draw dash toward the mouse; cuts the first enemy it meets and stops there.
- **Thrust:** a long, narrow pierce in front. Against a block it deals 1.5x posture.
- **Spin Slash:** a circle slash hitting everyone around you.
- **Riposte:** a 0.6 s blade stance. If you're hit in it (a parry), you counter-cut at once.
- **Disarm:** a cut; on a clean hit the target's weapon is knocked away for 3 s (they fight with fists; re-equipping fails).
- **Blade Throw:** your weapon flies at the mouse and comes back by itself after it hits or reaches max range (you're unarmed while it flies).
- **Blade Dance** (Blade Dancer): flash-cut through up to 3 enemies near you, one after another.
- **Cleave** (Heavy Blade): an overhead that cracks the ground in front of you. It **can't be blocked or parried**, only dodged.
- **Wire Trap** (Tool Master): strings a wire from you to the mouse point for 10 s; the first enemy to cross it is bound (rooted) for 2 s and the wire snaps. Max 2 wires.

## Modifiers
- **Heavy / Quick:** more damage and posture but slower startup / faster startup, less damage.
- **Wide:** bigger reach, arc or radius (x1.5).
- **Bleed:** landed hits bleed (damage per second for a few seconds).
- **Infused:** adds your nature: Fire burns, Lightning stuns, Wind adds posture damage, Earth staggers, Water slows.
- **Feint:** the startup plays, but if the target is guarding or parrying at that moment the move cancels itself (no hit), gives back half the chakra and goes on a short cooldown. Baits parries.
- **Double:** the move repeats once right after, weaker.
- **Guard Break:** 1.6x posture damage against a block.
- **Flowing** (Blade Dancer): for 0.5 s after this move, your next class ability has no startup.
- **Momentum** (Heavy Blade): +10% damage per Kenjutsu hit in a row (max +40%); resets after 3 s without a hit or when you get hit.
- **Volley** (Tool Master): the move becomes a fan of 5 thrown kunai (half damage each) toward the mouse.

## Numbers (ClassData, owner can change)
| Part | Chakra | CD | Values |
|---|---|---|---|
| Draw Cut | 18 | 5 | damage 12, dashDistance 14, posture 8 |
| Thrust | 20 | 6 | damage 14, range 12, blockPostureMult 1.5 |
| Spin Slash | 22 | 7 | damage 11, radius 10 |
| Riposte | 28 | 11 | damage 16, posture 15, window 0.6 |
| Disarm | 30 | 13 | damage 8, disarmDuration 3 |
| Blade Throw | 25 | 9 | damage 13, range 45 |
| Blade Dance / Cleave / Wire Trap | 35 / 38 / 30 | 12 / 14 / 12 | dmg 10 maxTargets 3 range 25 / dmg 20 posture 20 radius 10 / bind 2 dur 10 range 25 |
| Heavy / Quick | 10 / 5 | +2 / 0 | x1.35 dmg x1.4 posture +0.15 s / x0.8 dmg x0.6 startup |
| Wide / Bleed / Infused | 8 / 10 / 12 | +1/+1/+2 | size x1.5 / 3 dps 4 s / 5 dmg, 3 s effect |
| Feint / Double / Guard Break | 6 / 12 / 10 | +1/+3/+2 | window 0.4, refund 0.5 / x0.6, 1 repeat / block posture x1.6 |
| Flowing / Momentum / Volley | 10 / 10 / 12 | +1/+1/+3 | 0.5 s / +0.1 per hit max 0.4 / 5 kunai x0.5, 40° |
Incompatible (ClassData): Heavy-Quick, Feint-Double, Feint-Cleave.

## Passives
- **Blade Discipline (class):** weapon hits +15% damage; your weapon parries deal +20% posture. *(needs lead S1 + S2)*
- **Blade Dancer:** after you parry, your next 2 hits are 30% faster. *(needs a parry event; later)*
- **Heavy Blade:** blocking takes 25% less posture (hook `postureMult`, receiver side, while blocking). Finisher guard-break: later.
- **Tool Master:** throws (T) +1 projectile and 30% faster refresh: legacy throw system, later.

## Fairness
Weapon required; Disarm can't stack (refresh only); Wire Trap max 2, one bind each; Cleave has a visible 0.45 s wind-up; Momentum max +40%; Volley kunai never pierce.

## Recommended coder: **Sonnet** (Riposte counter timing, Feint, weapon hide/return, Disarm re-equip watch, many parts).

---
## Implementation notes (coder)
- `Kit.run(A, ctx, {tag="ken", weapon=nil, scaling=scaling})`; weapon = `character:FindFirstChildOfClass("Tool")` with `CombatCore.WeaponStats.has(tool.Name)`, else `Kit.refund(S, 0.5, 1)`. `scaling` = subclass scaling, else `STR_WEAPONS[tool.Name]` (local table: Executioner's Blade, Cleaver, Kabutowari, Black Rod, Nanashaku Jitte → "Strength"), else "Dexterity". Packet typee/element: copy what `CombatCore.Moves.light` sends for that weapon (grep `typee` in Moves).
- Shared flow per action: `Kit.anim` → `Kit.lock` → `Kit.fx("BladeSwing")` → `Kit.startup(S, base)` → Feint check (`Kit.isGuarding`/`Kit.inParryWindow` on the front target: cancel + `Kit.refund(S, Kit.mv(S,"refundFrac",0.5), 1)`) → targets → `deliver(S, targets, o)` (local: Volley override, Double repeat after 0.25 s at `damageMult`, onLanded: Bleed `Kit.dot`, Infused `Kit.natureHit`, Momentum counter, Disarm) → if Flowing set attribute `KuraiFlowingUntil = now + window`.
- Guard Break/Thrust: if `Kit.isGuarding(v, S)` then posture x(`blockPostureMult` product). Wide: range/radius x `S.sizeMult`.
- Draw Cut: `Kit.slide(S, aimDir, dashDistance, 0.25, stopAt front(S,5))`, anim `SwiftSlash`, base startup 0.15. Thrust: `Kit.inFront(S, range, 3)` first, anim `Thrust`, sound `Stabs`. Spin Slash: `Kit.enemies(S, root, radius)`, anim `NuibariSpin` (fallback `AxeSpin`). Riposte: copy Taijutsu `A.Tai_Counter` (CombatCore parry window) with anim `KatanaBlock` → `KatanaCounter`, sound `SwordBlock`. Disarm: `Humanoid:UnequipTools()` + timed Effects `KuraiDisarmed`; while present, `character.ChildAdded` Tool → unequip again. Blade Throw: `Kit.projectile` with visual = clone of the tool `Handle` (speed 90), set tool parts LocalTransparencyModifier/Transparency 1 until return (restore on death too), anim `ThunderThrow`.
- Blade Dance: up to `maxTargets` from `Kit.enemies(S, root, range)`; for each `Kit.teleport` to 3 studs behind, `Kit.hit`, 0.12 s apart, anim `Katana0..2`, fx `Smoke`. Cleave: wind-up 0.45 s anim `Longsword4` (fallback `Katana4`), `Kit.inFront(S, radius, radius*0.6)`, `blockable=false, parryable=false`, fx `Crack` + `Kit.burst(Smoke, Spark)`. Wire Trap: two anchored attachments + plain Beam (grey), Heartbeat segment-distance check < 1.5 studs on enemies → `Kit.root(v, bindDuration)`; `Kit.track(S, part, "wire", duration)`, max 2 via `Kit.oldest`.
- Volley: 5 `Kit.projectile` along `Kit.fan(aimDir, count, spreadDegrees)`, visual `ServerStorage.Assets.Kunai` (via `Kit.asset`), damage x `damageMult`.
- Hooks: `H.postureMult` (Heavy Blade receiver -25% while blocking; Blade Discipline parry +20% once S2 passes source), `H.damageMult` (+15% when source holds a weapon and packet.combat). Gate `Kit.gate("Kenjutsu")`.

## Playtest checklist
1. Katana equipped: Draw Cut+Quick hits a dummy; unarmed Draw Cut fizzles with half chakra back.
2. Thrust+Guard Break vs a blocking dummy: posture ≈ base x1.5 x1.6.
3. Spin Slash+Wide+Bleed on 2 dummies: both hit, bleed ticks 4 s.
4. Draw Cut+Feint vs a blocking dummy cancels; Draw Cut+Double hits twice.
5. Cleave ignores block; Wire Trap binds a walking NPC once; Volley throws 5 kunai.
