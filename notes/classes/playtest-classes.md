---
date: 2026-12-20
tags: [playtest, class-kit]
updated: 2026-12-20
---
# Playtest: Ninjutsu / Kenjutsu / Medical / Fuinjutsu / Genjutsu (2 playtest starts)
Method as [[build-taijutsu]]: dummy rig HP 10000 in workspace.Alive, DevGrant + SetBuild G, CastMode + Ability remote. Owner reset to Taijutsu, dummy removed. Max chakra is 250 (clamps refills).
Note: execute_luau (plugin) `require` gives its own module copies, so hook/spy tests must run inside a Script.

## Ninjutsu: 7/7 PASS
Flicker 0 dmg (teleport only), Pulse 12, +Wide 12, +Infused 18, +Quick 9.6 (x0.8), Shield OK, Flicker+Heavy cast OK. Shield registered via `Jutsu.classDefence`: fake enemy Fire projectile died on it, wall hp 80 -> 50, player HP unchanged.
## Kenjutsu: 13/15 PASS (2 = need a live attacker/mover)
DrawCut 13.8, Thrust 16.1, SpinSlash 12.7, Disarm 9.2 (+KuraiDisarmed), BladeDance 11.5, Cleave 23, Bleed adds KuraiBleed, Heavy 25.2, Infused 21.8. Double = 16.1 + 9.7 (x0.6) = 25.8 OK. Volley (after fix) 5 kunai x 8.05 = 40.2; Volley+Double 64.4 OK. BladeThrow 13 and the Katana is re-equipped. Riposte, WireTrap: 0 on an anchored dummy (untested).
## Medical: 14/14 PASS
Scalpel 10, Fist 22, Poison Mist ticks, Toxic poison, Drain heals the caster, Severing sets KuraiSeveredUntil, Diagnose/Rebirth/Purify/Transfer cast. Palm healed the caster to <= Max; the enemy dummy was NOT healed. With a faked squadmate: Palm +35, Potent clamps at MaxHealth (10000), Revive clears Knocked and sets HP 40% (4000).
## Fuinjutsu: 9/9 PASS (after fix)
Seal Tag 14 (follows the enemy, blast), Tag Barrage 27, Tag+Area 11.2, Binding (Speed/Jump root), Chakra Seal (ChakraSealed present the whole cap; CastingService.blockEffects blocks casting), Lock Seal (NPC root 0.5 s), Ward (KuraiWardAlert set), Storage, Release. Barrier wall registered as defence: fake projectile died, hp 120 -> 90. Area dome registered (kind dome; hit not proven). Tags/defences gone after switching class.
## Genjutsu: 9/9 PASS
Illusion applies to the dummy (Glare needs eye contact = dummy facing you; after an illusion the target is immune 3 s). Light ones break on damage, Torment/strong ones survive a hit. Durations: Glare 1.8, Hallucination 4.5, Blackout 4.5, Melody 4.5, Torment ~1.8 s, Bind 2.2 s (needs an existing light illusion from you), all end by themselves. False Image spawns a decoy.

## Fixes
- `ServerScriptService.Kurai.Abilities._Kit` `Kit.projectile`: server Heartbeat dt was ~0.11 s, so a step (9 studs) skipped the hit radius and Volley/Blade Throw never hit. Now sub-steps along the segment.
- `ServerScriptService.Kurai.Abilities.Fuinjutsu` `throw`: same tunnelling for tags (0 damage); sub-stepped.
## Open / not tested
- Ninjutsu Shield hitbox `cf` is fixed at cast; the visual follows the player, so the jutsu hitbox lags behind if you move.
- Not tested: Riposte/Disarm vs a live attacker, WireTrap with a moving target, Flicker Heavy range, Feint, Counter-play passives, 2-client Genjutsu client effects (KuraiGenjutsuClient), dome hit.
## Design gaps (unchanged)
Missing passives (Severing consumer, Poison Master resist, Combat Medic posture regen, Blade Dancer/Tool Master), Absorb/Reflect no effect, Blackout vision circle/Mind's Eye marker, Diagnose/Ward readout UI, X key clash for the Genjutsu break.
