---
tags: [combat]
date: 2026-12-20
---
# Combat tuning after the owner's first playtest (2026-12-20)

The owner's verdict: "results are good, just needs some stat changes". All in `ServerScriptService.Services.CombatCore` (comments "owner tuning 2026-12-20"). Compiles, not re-tested.

| Change | Where | Before → after |
|---|---|---|
| Parry stagger was too short; the attacker could swing again straight away | `Config.parryStagger` | 0.4 s → **0.9 s** (swing cancelled, Stunned + no move/jump for the whole time) |
| Parry posture damage +30% | `Config.parryPostureMult`, applied in `onParried` before the per-cast cap | ×1.3 |
| Block posture damage +30% | `Config.blockPostureMult`, applied in `onHit` (block path) | ×1.3 |
| Block/parry possible from the 2nd M1 of a string | `Config.blockFromHit = 2`; `Moves.light` gives the target `CanBlock` for the hit-stun after each non-final hit from the 2nd on | Before: hit-stun locked the defender out of blocking for the whole string (only a short TrueBlock gap). Now pressing F during hit-stun from hit 2 on starts a block. The first 0.2 s is still the parry window, so a mistimed press is just a block |

## Round 2: M2 knockback, no infinite M1
- **A clean M2 hits like the 5th M1:** it uses the finisher stun and finisher knockback, plays the Fling reaction and drops a carry. A blocked M2 only does posture damage (`dropKnockback` for `attackKind == "M2"` in `CombatCore.onHit`). M2 still can't be parried.
- **Anti infinite M1:** each target counts the hits it takes in a row, from anyone, as long as they land less than `Config.stringGap` (1.2 s) apart. The `Config.maxStringHits` (5th) hit is always a finisher, even if the attacker reset their own counter with an M2 or a pause. The count resets after a finisher or an M2. It's stored in the target's attributes `KuraiStringN`/`KuraiStringT`.
- **Knockback reliability:** the finisher was 85 speed for only 0.1 s, too short to reliably reach the player's client. It's now 55 for `Config.finisherKnockbackTime` (0.35 s), about 19 studs.
- Playtest: "full M1 string knocks back; M1 x4 → M2 → M1 still knocks back on the 5th hit in a row; clean M2 knocks back + finisher stun; blocked M2 = posture only, no knockback".

## Round 3: push (E)
- `Config.pushCooldown` changed from 2 s to **5 s**.
- Knockback: same as the finisher / a clean M2. It uses the attacker's `knockback.finisher` (55) for `finisherKnockbackTime` (0.35 s), blocking or not. `pushBlockKnockback`/`pushKnockback` are no longer used.
- Through a block: BlockSound (pitch 0.8) plus the BlockBreak sound, posture ×`blockPostureMult` (1.3, so it's consistent with blocking), and **chip damage** `Config.pushBlockDamage = 3` HP. The chip never takes a target below 1 HP, and squadmates take half.
- Playtest: "E on cooldown 5 s; pushes ~19 studs like a finisher; pushing a blocker plays the break sound, chips ~3 HP, fills posture".

## Round 4: guard pressure and push effects (after the academy-HP fight)
- Owner: posture never broke at base HP. New rule: **a full blocked string from 0 posture leaves you at ~95/100, so the next hit breaks you**. Only someone at perfect posture can block a whole string.
  - Posture per blocked hit (×1.3 `Config.blockPostureMult`):
    - Default/Fists and Katana: m1 14 / finisher 17, about 95 per string.
    - Black Rod: 13 / 20, about 94.
    - Executioner's Blade: 15 / 14, about 96.
    - Old weapons (`legacyM1Posture`/`legacyFinisherPosture`): 14 / 17.
  - Per-weapon defender `blockPostureMult` (Katana 0.9, Rod 0.8, Executioner 0.85) set to **1** so the rule holds for every weapon.
  - Heavy posture unchanged.
- Push effects: a whoosh (`FistHeavySwing`) at the strike, then on every target hit a `HeavyHit` sound plus a Smoke/Spark burst (DamageService emitters; more sparks through a block). The block and guard-break sounds stay.
- Playtest: "block a full string at 0 posture → bar ~95%, next M1 breaks; push makes a whoosh + impact sound + dust/sparks".

## Apply to
- The combat design page: parry stagger 0.9 s, +30% block/parry posture, block from the 2nd hit.
- Playtest queue: "Get parried: no swing possible for ~0.9 s. During a combo, press F after hit 2: timed = parry, late/early = block. Posture fills ~30% faster on block and on being parried".
