---
tags: [classes]
date: 2026-12-20
---
# Plan: Fuinjutsu class kit (2026-12-20, for owner review)

Built like Taijutsu: 1 Action + Modifiers = one move on G/V/C (Z → key). The trickster class: tags, seals and barriers placed in the world that go off later. Every placed thing has an **owner, a lifetime and a cap**, and is cleaned up when you die or leave.

## Actions
- **Seal Tag:** throw an explosive paper tag at the mouse. It sticks to the first thing it hits. On an enemy: goes off after 1.5 s. On a surface: a mine that goes off when an enemy comes within 4 studs (arms after 0.5 s), or fizzles after 30 s. *(Re-press to detonate needs lead S3; until then they trigger by themselves.)*
- **Binding Seal:** a sealing tag flies at the mouse; the first enemy hit is **rooted** for 1.5 s (can't move or jump, can still fight).
- **Storage Seal:** instantly swaps to the other weapon in your inventory with a puff of smoke.
- **Chakra Seal:** a tag that, on hit, stops the target casting jutsu and class abilities for 3 s (long cooldown).
- **Ward:** a seal circle at your feet for 40 s; you're alerted (sound + later a UI marker) when an enemy steps in.
- **Release:** breaks the enemy seal/tag/barrier nearest the mouse; if there is none, frees **you** from roots, chakra seals and genjutsu.
- **Lock Seal** (Seal Master): seals the target's last-used class ability or jutsu for 8 s (it goes on cooldown).
- **Tag Barrage** (Tag Specialist): throws 5 explosive tags in a fan; each bursts on contact.
- **Barrier** (Barrier Master): a solid wall at the mouse point (≤40 studs) for 12 s with 120 HP; with **Area** it's a dome around that point instead.

## Modifiers
- **Delayed:** goes off by itself after 2 s (tags) / becomes a 2 s trap at the mouse point (Binding, Chakra Seal).
- **Area:** blast/effect hits everyone within 10 studs (80% strength).
- **Chain:** jumps to a second enemy within 20 studs (70% strength).
- **Lasting:** placed things last twice as long (roots/silence capped, see fairness).
- **Hidden:** the tag/seal/ward is invisible to others (Fuinjutsu seeing them: UI/client pass later).
- **Quick / Potent:** placed twice as fast, 80% strength / 1.5x strength.
- **Sensor** (Tag Specialist): your tags/wards alert you when anyone passes.
- **Absorb** (Seal Master) / **Reflect** (Barrier Master): store/return a jutsu: **need lead S4**, stubbed until then (no effect, a warning).

## Numbers (ClassData, owner can change)
| Part | Chakra | CD | Values |
|---|---|---|---|
| Seal Tag | 20 | 6 | damage 14, blastRadius 8, duration 30, range 40 |
| Binding Seal | 25 | 10 | root 1.5, range 40 |
| Storage Seal | 15 | 4 | drawTime 0 |
| Chakra Seal | 35 | 14 | silence 3, range 35 |
| Ward / Release | 25 / 20 | 10 / 6 | radius 16, duration 40 / range 30 |
| Lock Seal | 35 | 14 | lockDuration 8, range 35 |
| Tag Barrage | 40 | 14 | 5 tags, damage 9, blastRadius 6, 50° |
| Barrier | 40 | 16 | hp 120, duration 12, radius 12, range 40 |
| Delayed / Area / Chain | 5 / 12 / 10 | +1/+2/+2 | 2 s / radius 10 x0.8 / 20 studs x0.7 |
| Lasting / Hidden / Quick / Potent | 8 / 10 / 5 / 12 | +1/+1/0/+1 | x2 / — / place x0.5 power x0.8 / x1.5 |
| Sensor / Absorb / Reflect | 8 / 12 / 12 | +1/+2/+2 | senseRange 40 / store 1 / x1 |
Module caps (owner can change): **tags 5** (+3 Tag Specialist), wards 2, binding traps 2, barrier 1, mist/other 1; oldest is removed when over cap; any placed thing lives at most 90 s; **root max 2.5 s, silence max 4 s** after all mods.

## Passives
- **Seal Script:** seal chakra -15% (lead S6; interim: kit refunds 15% of `ctx.chakraCost` on cast); sees Hidden seals (client/UI S7); your seals only break to another Fuinjutsu user's Release (kit: seal objects ignore damage).
- **Seal Master:** placed things last +50%; Chakra Seal also drains 40 chakra (gone, not given to you).
- **Tag Specialist:** +3 tags; tags go off 40% faster (fuse x0.6).
- **Barrier Master:** barriers +50% HP.

## Fairness
Caps and lifetimes above; cleanup on death, leave and class change; Chakra Seal can't be re-applied while active (refresh only); Lock Seal never stacks over an existing longer cooldown; Barrier blocks everyone's bodies (allies too) and is 1 per player.

## Recommended coder: **Sonnet** (persistent objects, triggers, caps/cleanup, Lock Seal through CastingService, Barrier).

---
## Implementation notes (coder)
- `Kit.run(A, ctx, {tag="fuin", jutsu=true})`; on start `Kit.addChakra(char, ctx.chakraCost*0.15)` if Class Fuinjutsu (remove once S6 lands). `life(S, base)` = base x Lasting x (1.5 Seal Master), min 90. Placing: `Kit.track(S, obj, kind, life)`; over cap → destroy `Kit.oldest(player, kind)`. Quick: startup x placeMult; Potent/Quick/Area/Chain power via `S.powerMult`.
- Tag visual: `Kit.asset("ServerStorage.Assets.Throw.ExplosiveTag", cf, life)`; thrown with `Kit.projectile(S, {visual=tag, speed=90, range, radius=2, onHit, onEnd})` + a raycast each step against the map to stick (weld to enemy root or anchor on surface). Explosion: fx `Explosion`, `Kit.burst(pos, {Shock=14, Smoke=10, Spark=6})`, `Kit.enemies(S, pos, blast)` → `Kit.hit(S, v, {damage, typee="Splash", stun=0.6, kb=away*30})`. Mine check: 0.1 s loop. Anim `ThrowGround` (fallback `TornadoThrow`), sound `FistSwing`.
- **Binding / Chakra / Lock Seal** projectile with the tag visual (fast, 110). Binding → `Kit.root(v, min(root x power x lastingMult, 2.5))` + optional `JutsuFXFolder["Chain Bind"]` beams 1.5 s, anim `SealingTrap`. Chakra Seal → `CombatCore.addTimed(v.Effects, "BoolValue", "ChakraSealed", nil, min(silence, 4))` (CastingService already blocks casting on it; legacy jutsu tools: lead to verify); Seal Master `Kit.addChakra(v, -40)`. Lock Seal: target player's latest of attributes `KuraiCD_G/V/C/Jutsu` → `require(SSS.Kurai.CastingService).startCooldown(target, key, lockDuration)` only if that ends later than now; NPC → `Kit.root(v, 0.5)`.
- Delayed: tags fuse 2 s (x0.6 Tag Specialist); Binding/Chakra → anchored seal at clamped aim, after delay apply to `Kit.enemies(pos, 6)`. Chain: after the first target, nearest other enemy within 20 gets the same at x0.7. Area: effect on `Kit.enemies(pos, 10)` x0.8. Hidden: tag/ward `Transparency=1` + decals hidden. Sensor/Ward alert: caster attr `KuraiWardAlert` = JSON `{dir, t}` + fx `Tap` at caster root; one alert per intruder per 5 s.
- **Storage Seal:** first Tool in `player.Backpack` with `WeaponStats.has(name)` → `humanoid:EquipTool(tool)`, `Kit.burst(root, {Poof=8, Smoke=8})`; none → `Kit.refund(S, 1, 1)`.
- **Ward:** `Kit.ring(feet, radius, (200,170,90), life, 0.8)` kept (no fade: own part), 0.25 s scan for non-squad characters.
- **Release:** nearest object in `workspace.KuraiClassObjects` with other Owner within range of aim → destroy + `Kit.burst(Poof)`; else self-cleanse: Effects `ChakraSealed`, `KuraiGenjutsu`, children with attribute `Kurai=true` (Speed/Jump).
- **Tag Barrage:** `Kit.fan(aimDir, tags, spreadDegrees)` projectiles, burst on hit/end. **Barrier:** anchored CanCollide part (ForceField material, gold), wall 16x12x1.5 facing you or dome sphere radius 12 (Area); HP attribute; `Kit.projectile` hits reduce it; S4 → `Jutsu.classDefence`. Absorb/Reflect: warn "needs S4".

## Playtest checklist
1. Seal Tag on a wall, walk a dummy in: explodes once; 6th tag removes the 1st.
2. Seal Tag+Hidden+Delayed: invisible, explodes after 2 s.
3. Binding Seal+Chain+Area: two dummies rooted ≤2.5 s, can still attack.
4. Chakra Seal on a 2nd client: their Z→G and jutsu fail for 3 s ("sealed"); Release frees them.
5. Death of the caster removes all their tags/wards/barrier.
