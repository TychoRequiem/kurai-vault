---
tags: [classes]
date: 2026-12-20
---
# Plan: Ninjutsu class kit (2026-12-20, for owner review)

Ninjutsu's power is its **jutsu** (all Forms, 2 Modifiers, first sign free); that already runs in `Abilities.Jutsu`, including the subclass Forms/Modifiers 66 (Dragon, Clone Assault, Array, Overcharge, Point-blank, Echo). This kit is only the **3 class actions on G/V/C** (Shadow Step dropped by the owner) and their 4 modifiers. Built like Taijutsu: 1 Action + Modifiers = one move, Z → key.

## Actions
- **Body Flicker:** a chakra blink toward the mouse (stops before walls), with a puff of smoke where you left and arrived. No damage on its own.
- **Chakra Pulse:** a burst of chakra around you: damages and shoves every enemy nearby away from you.
- **Chakra Shield:** a chakra wall in front of you for 2 s that soaks up to 80 damage (jutsu included once the lead's S4 change is in); when it breaks or ends it fades.

## Modifiers
- **Quick:** faster and cheaper-feeling: Flicker travels faster but shorter, Pulse/Shield come out faster but are weaker.
- **Heavy:** stronger and slower: Flicker goes farther but with a short wind-up, Pulse hits harder, Shield soaks more.
- **Infused:** adds your main nature: Flicker leaves a small nature burst where you left; Pulse applies the nature effect (Fire burns, Lightning stuns, Wind posture, Earth stagger, Water slow); Shield bursts with your nature when it breaks.
- **Wide:** bigger Pulse radius and a wider Shield; Flicker's burst is bigger.

## Numbers (ClassData, owner can change)
| Part | Chakra | CD | Values |
|---|---|---|---|
| Body Flicker | 20 | 8 | distance 25 |
| Chakra Pulse | 30 | 10 | damage 12, radius 12, pushDistance 25 |
| Chakra Shield | 35 | 12 | duration 2, absorb 80 |
| Quick | 5 | +0 | speedMult 1.4, powerMult 0.8 |
| Heavy | 10 | +2 | powerMult 1.4, speedMult 0.8 |
| Infused | 12 | +2 | natureDamage 6, effectDuration 3 |
| Wide | 8 | +1 | sizeMult 1.5 |
Incompatible: Quick-Heavy. "power" scales damage, soak and Flicker distance; "speed" scales travel speed and startup (startup / speed).

## Passives (already handled elsewhere)
- **Chakra Control:** first sign free (CastingService, done); 2 jutsu modifiers (ClassData rules); jutsu chakra -15%: **not found** in CastingService cost code → lead S6.
- **Elementalist / Battle Ninja / Professor** passives are jutsu-side (`Abilities.Jutsu` / CastingService; Professor's foreign-nature 75% is done). Elementalist +25% nature damage and Battle Ninja +30% within 10 studs / -20% sign delay: lead to verify in Jutsu/CastingService. No class-kit hooks needed.

## Fairness
Flicker never passes through walls or into the ground (raycast, 3-stud margin); can't Flicker while rooted/stunned (CastingService already blocks stunned). Shield soak capped at `absorb x power`, never heals above the HP you had at cast. Pulse pushes are horizontal only.

## Recommended coder: **Haiku** (3 small actions, all `_Kit` calls; good first test of `_Kit`).

---
## Implementation notes (coder)
- `Kit.run(A, ctx, {tag="nin", jutsu=true})` (damage x `StatsService.jutsuDamageMult`). `power = S.powerMult`, `speed = S.speedMult`, `size = S.sizeMult`. Ignore any action id starting with a jutsu slot (`values.jutsuSlot`): warn + return.
- **Body Flicker:** startup `0.1/speed` (+0.15 if Heavy); `dir` = flat aim direction (fallback LookVector); `from = root.Position`; `Kit.teleport(S, dir, distance*power)`; `Kit.burst(from, {Smoke=14, Poof=6})` and at arrival; sound `Poof`/`SwiftEscape` (DamageService children). Infused: `Kit.enemies(S, from, 6*size)` → `Kit.natureHit(S, v, natureDamage, effectDuration)`. Anim `DashW` 0.3 s.
- **Chakra Pulse:** anim `LightningStomp` (used by Jutsu Dome; fallback `Smash`), `Kit.lock(S, 0.4)`, startup `0.2/speed`; `Kit.ring(root - (0,2.8,0), radius*size, nature colour, 0.6)`, `Kit.burst(root, {Shock=20, Smoke=10})`, sound `ShockS`; each `Kit.enemies(S, root, radius*size)`: `Kit.hit(S, v, {damage=damage*power, posture=damage*power, stun=0.5, kb=awayDir*(pushDistance/0.25), kbTime=0.25})`; Infused → `Kit.natureHit`.
- **Chakra Shield:** anim `FourSymbolsSeal` (fallback `KatanaBlock`) held for duration; visual = anchored neon/ForceField part 8x7x1 (width x size) 4 studs in front, welded-follow via Heartbeat CFrame, nature colour, `Kit.track(S, part, "shield", duration)`. Soak: `S.humanoid.HealthChanged` while active: on a drop, give back `min(drop, left)` with `humanoid.Health += back` (direct, self only, clamp MaxHealth, guards as Kit.heal) and `left -= back`; break when left ≤ 0 (fx `BlockBreak`). If lead S4 exists: `Jutsu.classDefence(ctx, Kit.natureOf(player), {kind="wall", visual=part, cf=part.CFrame, size=part.Size, hp=absorb*power, duration=duration})`. Infused on end: `Kit.enemies(S, part.Position, 8*size)` natureHit.
- Colours: Fire (255,120,40), Wind (170,255,200), Lightning (120,190,255), Earth (170,130,80), Water (60,140,255); default chakra blue.

## Playtest checklist
1. Body Flicker toward a wall: you stop in front of it; smoke at both ends.
2. Body Flicker+Heavy goes ~35 studs; +Quick ~20 studs.
3. Chakra Pulse+Wide on 2 dummies 15 studs away: both hit and pushed out.
4. Chakra Pulse+Infused (Fire nature): dummy burns.
5. Chakra Shield: a dummy hit of 30 leaves HP unchanged; 3rd hit after 80 soaked does damage.
