---
date: 2026-12-20
tags: [build, class-kit, followup]
updated: 2026-12-20
---
# Build: class kits followup, non-UI (2026-12-20)
Follows [[build-kit-shared]], [[playtest-classes]]. Only shared script touched: `Abilities.Jutsu` (backup `ServerStorage.KuraiCombatOld.Jutsu_preFollowup_2026-12-20`).

## Added
- **Jutsu** `hitDefence`: first lines call optional `D.onProjectile(P, D)` (pcall); true = handled, skips damage to the defence.
- **_Kit**: `Kit.dot` ticks carry `extra={kuraiDot, kuraiDps}`; a tick loop stops if target attr `KuraiPurgedAt` >= dot start (Purify). `Kit.startup` consumes player attr `KuraiHasteHits` (startup /1.3).
- **Kenjutsu**: Blade Dancer = parry (postureMult hook, parrier arg) sets `KuraiHasteHits`=2. Heavy Blade finisher vs a blocking target: posture x100 via postureMult (guard break). Tool Master: Volley +1 kunai.
- **Medical**: `M.hooks.damageMult`: Severing (`KuraiSeveredUntil`) M1/Finisher x0.75; Poison Master takes x0.5 from poison ticks <= 5 dps. Combat Medic Scalpel hit sets target posture `regenMult` x0.6 for 4 s (restores). Purify sets `KuraiPurgedAt` (stops running DoTs). ClassData `Med_ChakraScalpel.chipFrac = 0.3`.
- **Fuinjutsu Barrier**: Reflect = projectile reversed, owner = you (x returnMult). Absorb = stores one jutsu's damage (attr `Stored`), the next Release cast fires it at the aim point (x returnMult); otherwise Release works as before.
- **Ninjutsu Shield**: the Jutsu defence record `cf` follows the shield part each frame.

## Test (1 playtest, hooks via a temp Script/Bindable, then removed)
PASS: Scalpel+Toxic hit, regen 0.6 (restores), purge stops DoT ticks; Severing M1 0.75 (M2 untouched); Poison Master weak 0.5 / strong / bleed unaffected; Blade Dancer parry sets haste 2, a cast consumed one; Heavy finisher vs Block = 100 (no block / M1 = nil); Shield defence moved 15 studs with the player; Absorb stores 1 (second refused), Release did 20 dmg to the dummy; Reflect flips dir and owner. Owner reset to Taijutsu, dummy removed.

## Still open
- Severing's attack-speed x0.8 half; Tool Master throw cooldown x0.7 (legacy throw system).
- Real projectile reflect/absorb with a live jutsu caster not run (fake projectile only); Volley +1 and Blade Dancer haste on a real Kenjutsu move untested.
- Not done (UI, separate agent): ward alert, hidden seals view, Diagnose readout, Blackout vision circle, Mind's Eye marker. Ninjutsu `firstSignFree` still missing. Genjutsu X key unchanged.
