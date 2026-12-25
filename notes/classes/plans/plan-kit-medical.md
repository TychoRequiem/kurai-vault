---
tags: [classes]
date: 2026-12-20
---
# Plan: Medical class kit (2026-12-20, for owner review)

Built like Taijutsu: 1 Action + Modifiers = one move on G/V/C (Z → key). Healing is **full strength in combat** (owner), but only ever on **you or your squadmates**, never above max HP. Healing scales off Ninjutsu (`jutsuDamageMult`); Chakra Fist scales off Strength.

## Actions
- **Mystic Palm:** channel for 2 s on the squadmate nearest the mouse within reach (or yourself if none): heals in 4 pulses. Getting stunned or the target leaving reach stops it (pulses already given stay).
- **Chakra Scalpel:** a fast chakra-blade cut in front. Even if blocked, 30% of its damage cuts through.
- **Purify:** removes bleed, burn, poison and class slows/roots from you or a squadmate.
- **Revive:** 2 s channel on a knocked squadmate: they get up with 40% HP.
- **Chakra Transfer:** moves 60 of **your** chakra to a squadmate (you lose what they gain; their max is the cap).
- **Diagnose:** reads a target's HP % and statuses for 10 s (shown by the UI pass later).
- **Chakra Fist** (Combat Medic): a huge chakra punch that launches the target back.
- **Poison Mist** (Poison Master): a poison cloud at the mouse point (≤20 studs) for 6 s: enemies inside take poison each second.
- **Rebirth** (Battle Healer): burst-heal yourself and blast nearby enemies away.

## Modifiers
- **Area:** affects all squadmates (heals/cleanse) or all enemies (attacks) around you, 70% strength.
- **Quick / Potent:** faster (shorter channel), 75% strength / 1.5x strength.
- **Lingering:** heals become a heal-over-time for 5 s (110% total) and you can move; attacks leave a 5 s lingering effect.
- **Reach:** heal/support range becomes 15 studs.
- **Numbing:** hits slow the target 40% for 3 s.
- **Severing** (Combat Medic): hits weaken the target's M1s (x0.75 damage) for 4 s. *(needs lead S2)*
- **Toxic** (Poison Master): hits poison the target (3 dps, 5 s; stacks to 3 for Poison Master, else 1).
- **Drain** (Battle Healer): heals you for 30% of the damage the move lands.

## Numbers (ClassData, owner can change)
| Part | Chakra | CD | Values |
|---|---|---|---|
| Mystic Palm | 25 | 6 | heal 35, channelTime 2, range 6 |
| Chakra Scalpel | 20 | 5 | damage 10, range 7 (+ new `chipFrac` 0.3 to add) |
| Purify / Revive | 20 / 40 | 8 / 20 | range 8 / reviveHpFrac 0.4, reviveTime 2 |
| Chakra Transfer / Diagnose | 10 / 15 | 10 / 10 | transfer 60, range 8 / duration 10, range 20 |
| Chakra Fist | 38 | 14 | damage 22, posture 20, range 7 |
| Poison Mist | 35 | 14 | dps 4, duration 6, radius 12 |
| Rebirth | 40 | 20 | heal 80, pushRadius 14, pushDistance 20 |
| Area / Quick / Potent | 12 / 5 / 12 | +2/0/+1 | radius 14 x0.7 / x0.75 speed x1.5 / x1.5 |
| Lingering / Reach / Numbing | 8 / 8 / 8 | +1/+1/+1 | 5 s x1.1 / 15 / slow 0.4 3 s |
| Severing / Toxic / Drain | 12 / 10 / 10 | +2/+1/+2 | M1 x0.75 4 s / 3 dps 5 s / 30% |
Incompatible (ClassData): attack mods (Numbing, Severing, Toxic, Drain) can't go on support actions; Quick-Potent; Toxic-Rebirth.

## Passives
- **Medical Knowledge:** +10% healing received (in `Kit.heal`); +25% natural regen → regen script (lead S6).
- **Combat Medic:** Scalpel hits slow posture regen (x0.6, 4 s) → posture regen is in CombatCore, later (lead).
- **Poison Master:** poison stacks to 3 (kit); resist weak poisons 50% → later hook.
- **Battle Healer:** self-heals +25% (kit); regen while combat-tagged at half rate → lead S6.

## Fairness
Heals only self/squadmates (`CombatCore.areSquadmates`), never enemies or dead/knocked (except Revive); all heals clamp to MaxHealth with NaN/inf guards; Transfer costs your own chakra, can't target yourself; Rebirth/Revive long cooldowns; Poison Mist max 1 per caster; poison stacks capped.

## Recommended coder: **Haiku** (mostly `Kit.heal`/`Kit.hit`/`Kit.dot`; Revive is the one unknown, stub it if the knock system is unclear).

---
## Implementation notes (coder)
- `Kit.run(A, ctx, {tag="med", jutsu=true})`; Chakra Fist/Scalpel use `meleeMult(player, "Strength")` for Combat Medic (set `S.dmgMult` in the action). `power = S.powerMult`, `speed = S.speedMult`; heal amount = `value("heal") x power x jutsuDamageMult x (Area 0.7) x (1.25 if Battle Healer and target is self)`.
- Support target: `pickAlly(S, range)` = squadmate from `Kit.allies(S, aim, range)` nearest the aim within range of you, else self. Range = Reach `Kit.mv(S,"range")` or action range.
- **Mystic Palm:** anim `Heal` (ally) / `SelfHeal` (self) looped for channel, `Kit.lock(S, channel, -12)`; 4 ticks of heal/4 every channel/4 (channel = channelTime/speed); stop if `Kit.stunned(S)` or distance > range+2. Lingering: no channel, `task` loop 5 ticks of heal x1.1/5, 1 s apart. Area: `Kit.allies(S, root, 14, true)`. fx `ReplicatedStorage.Assets.HealParticle` via `Kit.asset` on target root (3 s).
- **Chakra Scalpel:** anim `VacuumPalm1` 0.35 s (fallback `Hit2`), sound `Stabs`; `Kit.front(S, range)[1]`; if `Kit.isGuarding(v,S)` add `Kit.hit(S, v, {damage=dmg*chipFrac, blockable=false, parryable=false, posture=0, stun=0})`.
- On landed hits (Scalpel, Fist): Numbing `Kit.slow(v, 0.4, 3)`; Severing victim attr `KuraiSeveredUntil`; Toxic `Kit.dot(S, v, 3, 5, "Poison")` stack cap 1/3; Drain `Kit.heal(S, S.character, dealt*0.3)` (dealt = damage x dmgMult); Area attacks → `Kit.enemies(S, root, 14)` x0.7; Lingering attacks → slow/dot length 5 s.
- **Purify:** remove from target Effects: `Bleed`, `Burn`, `PoisonProc`, `KuraiBleed`, `KuraiPoison`, and children with attribute `Kurai=true` named `Speed`/`Jump` (not `Stunned`). Grep DamageService for other burn/poison effect names first.
- **Revive:** target = squadmate with `Effects.Knocked` within range; channel `reviveTime/speed` (anim `Heal`); then clear Knocked the way the game does (grep `"Knocked"` creation/removal in ServerScriptService first) and set Health = MaxHealth x min(1, reviveHpFrac x power). Unclear → leave a stub that warns, note it.
- **Chakra Transfer:** amount = min(transfer x power, caster chakra); `Kit.addChakra(caster, -amount)`, `Kit.addChakra(target, amount)`; anim `ExplosivePalm` short; target ≠ self (else `Kit.refund`).
- **Diagnose:** `Kit.nearestToAim(S, range, 20)`; caster attr `KuraiDiagnose` = JSON `{name, hp=%, statuses={names}, untilT}`. 
- **Chakra Fist:** anim `ExplosivePalm`, startup 0.3, `Kit.front(S, range)[1]`, kb 50 + `anim="Fling"`, fx `Bang` + burst Shock. **Poison Mist:** `JutsuFXFolder["Hidden Mist"]` emitters (tint green) on an anchored part at clamped aim, `Kit.track(S, part, "mist", duration)`, max 1; 1 s loop `Kit.enemies` inside → `Kit.dot(S, v, dps, 1.2, "Poison")`. **Rebirth:** `Kit.heal(self, heal x 1.25)`, `Kit.enemies(S, root, pushRadius)` hit damage 0 posture 5 kb `pushDistance/0.25`, `Kit.burst(Shock, Smoke)`, anim `SelfHeal`.

## Playtest checklist (2 clients in one squad + 1 dummy)
1. Mystic Palm on a hurt squadmate heals 35 (x stat) over 2 s; on an enemy/dummy: self-heal instead.
2. Mystic Palm+Area+Lingering heals self + squadmate over 5 s; never above max HP.
3. Chakra Scalpel+Quick+Numbing vs blocking dummy: chip damage lands, dummy slowed.
4. Chakra Transfer: caster -60, squadmate +60 (capped at max).
5. Poison Mist (Poison Master)+Toxic Scalpel: poison ticks, stacks ≤3; Purify clears it.
