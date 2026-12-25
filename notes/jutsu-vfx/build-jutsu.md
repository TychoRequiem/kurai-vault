---
tags: [jutsu-vfx]
date: 2026-12-20
---
# Build note: jutsu executor (2026-12-20)

**Path:** `ServerScriptService.Kurai.Abilities.Jutsu` (ModuleScript, `execute(ctx)`). Nothing else was edited. It only runs when `CastingService` calls it, so it follows the same switch (`ClassesEnabled` or Studio).

## Architecture (composable, not one script per jutsu)
- `buildCast(ctx)` turns `ctx.jutsu` into a cast: the **nature** (looks + `values` from ClassData), the **form** id (`formPart.id` for 66, otherwise `form.id`, otherwise `"Flick"`) and the **modifier** flags (size, speed, count, homing, charged, lingering, delayed, piercing, explosive, split, plus the 66 parts Overcharge, Point-blank and Echo). The subclass passives are applied here too: Elementalist does +25% and wins clashes of equal power; Battle Ninja does +30% within 10 studs.
- Damage = `ctx.value("damage")` (form base or the 66 part's value × the mods' `mult.damage`) × `ctx.damageMult` (StatsService) × the 66/subclass/charge scales. Chakra is **not** taken here: CastingService already applies `jutsuCostMult`.
- `Forms.<id>(cast)`: Flick, Ball, Stream (8 puffs), Wave (follows the ground, pierces), Spear (fast, pierces), Wall (solid, HP), Dome (HP shell around the caster), Clone, Armour, Barrage, Trap, Dragon (66 Elementalist, homing beast), CloneAssault (66), Array (66: 3 seals that fire after 1 s).
- **One Heartbeat loop** moves every jutsu projectile and checks the defences. It is swept (segment-vs-character and closest approach between two jutsu), so fast jutsu don't tunnel through targets on a slow server. It disconnects when nothing is active. Visuals are anchored server clones in `workspace.Projectiles`; walls, domes, traps and zones go in `workspace.KuraiJutsu`. Everything is cleaned up with Debris or a fade.
- **Hits:** `applyHit` calls `DamageService.damage` with `element = <Nature>`, `blockable = true`, `nametag = "Kurai <Nature> <Form>"` and a per-cast `castId` (CombatCore caps posture per cast). `parryable` isn't set, so jutsu stay parryable like the old jutsu (CombatCore's default). Old jutsu packets were often `blockable = false`; these are all blockable, as the brief asked.
- **Nature on-hit:** Fire uses `typee = "Burn"` + `burntime = values.burnDuration`, and its splash radius × areaMult. Wind gets range × 1.4, and through a block it adds extra posture via `CombatCore.addPosture`. Lightning gets speed × 1.4 and stun 0.5, and 25% of the damage goes through a block (an unblockable follow-up packet). Earth gets speed × 0.8 and stun 1.0 (`stagger`). Water uses `typee = "Splash"` (Wet), knockback × 1.4, and an `Effects.Speed` slow of -5 for 2 s.
- **Clashing:** two jutsu from different casters that meet → the advantaged nature survives (cycle from ClassData `Advantage`). Same nature, or natures with no advantage over each other: the stronger one wins and keeps only the power left over; a tie cancels both.
- **Jutsu defences** (walls/domes, owner's own jutsu pass): an incoming jutsu does its power ×2 to the defence if its nature has the advantage, ×0.5 if the defence's nature does. If an advantaged jutsu breaks the defence, it keeps flying. Wall HP = form hp × Earth `wallHpMult` × size. Walls are CanCollide/CanQuery, so old raycast jutsu also stop on them.

## Assets used (existing only; `ServerStorage.Jutsus.SkillTree.<Nature>.<jutsu>.<child>`)
Note: `ServerScriptService.CleanUp` flattens that tree at runtime (the modules move to `ServerStorage.Jutsus.<name>`), so `asset()` tries both places. All paths resolved in the playtest.
| Nature | Ball / impact | Spear | Wall / Dome | Wave | Dragon |
|---|---|---|---|---|---|
| Fire | Fireball.Fireball (body 60% transparent) + Fire Burst.Emitter | ball proto stretched | tinted ball proto | tinted slab | Fire Dragon Bullet.FireDragon |
| Wind | Vacuum Sphere.Ball | Vacuum Bullets.Bullet | tinted (ForceField) | Whirlwind.Tornado | Whirlwind.Tornado |
| Lightning | Lightning Stream.Ball (emitters only) | Lightning Rod.Spike | tinted | tinted slab | Kirin.Dragon |
| Earth | Rock Gun.Rock, Mud Wall sounds | rock stretched | Earth Rampart.Rampart | tinted slab | Earth Dragon Bullet.MudDragonHead |
| Water | Water Dart.Waterball | ball stretched | Water Wall.Water / Water Prison.Prison | Water Wave.Wave | Water Dragon.Dragon |
- Impact = the prototype's one-shot (disabled) emitters, emitted, plus its ExplodeS/Hit/Crumble/... sound. Emitters, beams and lights are scaled to the jutsu's size.
- Animations (`ReplicatedStorage.DefaultAnims`, cut by a timed Stop): VacuumPalm1/2, ThunderThrow, ThrowGround (natures), BreathAnimHand (Stream), TornadoThrow (Wave/Dragon), ExplosiveSlamDown (Wall/Trap/Array), LightningStomp (Dome/Armour), CloneThrowClone, Summoning (Barrage).
- Clone = the caster's character cloned and recoloured to the nature (no Humanoid/scripts), with the nature's emitters on the torso.

## Rules enforcement
CastingService already enforces revealed natures, everyone = Ball/Stream/Wall, Ninjutsu-only forms, max mods (`jutsuMaxMods` 1 / Ninjutsu 2), and 66 ownership. It also already handles the nature-only flick (10 chakra, 1.5 s). The executor re-checks `form.everyone` against `classId` defensively.

## Playtest (1 run, Ninjutsu via DevGrant + all natures, dummy = ServerStorage.TestDummyMan in Alive, Ninjutsu stat 0)
- Fire flick (1): 6 + burn, chakra 10 · Fireball (1·1): 14 + burn, chakra 20 · Great fireball (1·1·1): 19.6 + burn, chakra 26 · Lightning spear fast (3·4·2): 14.4 + stun · Earth/Water/Wind balls 14 each with stun · Fire stream (1·2): 12 + burn. All released via the real `Sign`/`Release` remotes.
- Earth wall (4·5): 14×9×2 solid wall 10 studs ahead. Water dome (5·61): 18-stud shell (screenshot OK).
- Clash (server-side harness, both casters in one module copy): Fire vs Wind → Wind cancelled, Fire hit the dummy, player untouched. Fire vs Fire and Lightning vs Fire (equal power) → both cancelled. A Water ball into a Fire wall: HP 100→72 (×2 bonus). A Wind ball into the same wall: 72→65 (×0.5).
- Bugs found and fixed during the test: fast jutsu tunnelled past targets (the server ran at ~9 Hz) → swept hits; assets missing at runtime (CleanUp) → dual lookup; tiny carrier parts showed as flat yellow shapes → hidden.
- Reset afterwards: Class/Subclass/Utility/OwnedParts/Builds, the Dev attributes, the dummy removed. Playtest stopped.

## Needs from others
- **CastingService:** (1) the 66 modifier parts' `values.chakraMult` (Overcharge ×2, Echo ×1.6) is not applied to the cost; it only adds `part.chakra` = 0. (2) Charged = "hold M1": Release carries no hold time, so the executor auto-charges for 1.2 s (cancelled if stunned). Pass a hold duration if a real hold is wanted.
- **CombatCore/melee:** Armour sets character attributes `KuraiJutsuArmour` (nature) + `KuraiJutsuArmourDmg` for its duration; M1s need to read them to add the nature.
- **DamageService:** when the attacker is an NPC model, `damage()` errors at line ~2053 (attempt to call a nil value). Player→anything works. This matters for NPC jutsu users later.
- Professor's "non-own natures at 75%" isn't applied (needs the player's true natures vs revealed).

## Tuning (all in `Jutsu.Config` / `NATURES`)
Speeds: ball 85, spear 170, stream 95, wave 55, dragon 60 (× nature speedMult × mods). Ranges: 120/140/45/60/160 (× Wind 1.4). Base knockback 22, base stun 0.3. Defence bonus ×2 / penalty ×0.5. Barrage: 9 drops, at most 3 hits per target. ClassData numbers are used as they are; none were unusable. Lingering's `zoneDps`/`zoneDuration` and Explosive's `radius` sit in `mult` but are read as absolute values.
