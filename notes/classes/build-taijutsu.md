---
tags: [classes]
date: 2026-12-20
---
# Build: Taijutsu class kit (2026-12-20)

## Built (paths)
- `ServerScriptService.Kurai.Abilities.Taijutsu` (ModuleScript): `execute(ctx)` = 1 Action + its Modifiers as one move; `M.hooks` = class/subclass passives (called by CombatCore, switch on only).
- `ServerScriptService.Kurai.AirGate` (ModuleScript): gate + helpers for the **original** NI2 air combat (no new air system, per owner change).
- Edits marked `KuraiClasses 2026-12-20`: `Services.CombatCore` (`kuraiHook` loader + 5 call sites), `CombatCore.Moves` (light: Fist air hand-off, string length, anim index, dash-cancel flag), all 64 legacy `CombatFunctions.<weapon>.Light` (one gate on the air-string line and, where present, the air-counter line).
- Backups: `ServerStorage.KuraiCombatOld.CombatCore_preClasses_2026-12-20`, `Moves_preClasses_2026-12-20`, folder `LegacyLight_preClasses_2026-12-20` (64 Light copies, `<weapon>#n`).

## Parts in code (numbers from ClassData via `ctx.value`; mod-only keys read from the modifier itself)
- Damage = value("damage") x `StatsService.meleeMult(player, subclass scaling or Strength)`; block posture = value("posture") x `postureDamageMult`. Startup = base (0.1-0.35 s in code, ClassData has none) x startupMult + startupAdd, / `attackSpeedMult`. Every hit is a `combat=true` packet through `DamageService.damage` (block, parry, posture, tags, hit-stun, knockback, TaiBoost all apply).
- Strike: closes the gap to the target, punch (Hit2). Kick: longer reach (Kick2). Charge: server dash (`dashDistance`), hits the first body met (DashW → Hit3). Launch: (Launch anim) hit + `AirGate.enter` (`launchHeight`). Sweep: front arc, `knockdown` stun + Fling (LeafWhirlwind segment). Grab: unblockable/unparryable catch (30%), hold 0.45 s, throw `throwDistance` (Grab → ThrowGrapple, victim Grappled1). Counter: opens a block with a `window` parry window; if a hit lands in it (CombatCore parry), counter-strikes (Hit4). Air Strike: only in the air state (AirHeavy), refreshes the air state (`AirGate.extend`); on the ground it refunds chakra and sets a 0.5 s cooldown.
- Quake: AoE `radius`, `stagger` stun, Smoke/Spark + Crack/Bang (Smash anim). Blink: teleport `behindDistance` behind the target nearest the aim (`range`), hit. Anchor: pull target in (`range`), hit, plain Beam tether `tetherDuration` (re-pulls past 10 studs) (ChainPull/Pulled).
- Heavy/Quick: damageMult/postureMult/startup. Rising: landed hit → `AirGate.enter(lift)`. Diving: in the air → `AirGate.spike` (ends air state, drives down `diveSpeed`) + `spikeDamage`; on the ground a short slam. Spin: targets all within `radius` (LotusSpin segment). Flurry: `hits` hits (Hit0-3 segments). Chakra Burst: shockwave `shockwaveRange`/`shockwaveDamage` (Shock emitter + ShockS). Wall-splat: knockback x`knockbackMult`, `wallStun` on a wall within 0.45 s. Crush: unblockable unless the target is inside its parry window (then the normal parry happens). Afterimage: a see-through clone in `workspace.Alive` takes the next hit (`decoyHits`, `decoyDuration`), you slide 6 studs aside. Absorb: SuperArmor during startup, soaks up to `soakMaxHits`, adds `damageAddFrac` of it.
- Caster movement (Charge, Strike step, Afterimage) takes network ownership of the root for the dash, then gives it back: server BodyVelocity/CFrame on a grounded client-owned character did not move it.

## Passives (hooks; nil = unchanged; only Class == Taijutsu, switch on)
- Conditioned Body: unarmed (no Tool) combat hits +15% posture on block; Taijutsu takes -10% posture (block, parried, push). Dash-cancel after hit 3: sets character attribute `KuraiDashCancelUntil` (see Needs).
- Strong Fist: finisher and M2 +25% posture. Swift Fist: 6-hit unarmed string (anims Hit0-3, Hit1, Hit4 finisher; anti-infinite counter raised to 6), dash-cancel flag after any hit. Steadfast: parry window x1.5 (`onBlockStart`), blocked hits x0.8 HP damage.

## Air combat (owner change: reuse the original, no new system)
- Legacy Lights: `if inAir and effects:FindFirstChild("AirCombo") and kuraiAirOK(character)` (+ same on the air-counter line). `kuraiAirOK` → `AirGate.allowed`: switch off = always true (unchanged); players need Class Taijutsu; NPCs unchanged; puppets follow the owner.
- Taijutsu unarmed: `Moves.light("Fist")` hands an M1 to the original `CombatFunctions.OldFist.Light` when its air branch would fire (airborne state / ForceAir, and AirCombo or air-counter conditions). That code plays Air0-Air4 / Aircounter with its own Swing sound and AirComboVel.
- Launch / Rising / Air Strike / Diving only set the existing state: victim KnockedUp + NoAir, attacker AirCombo + ForceAir, `AirComboVel` clones (OldFist template with its Time script) to lift and hover both.

## Playtest (1 run, Studio switch on): PASS unless noted
- DevGrant Taijutsu/StrongFist, SetBuild G/V/C ok; Strike+Heavy+Quick → `incompatible`.
- Damage (dummy HP 10000, TaiBoost +0.055): Strike+Heavy 13.56 (10x1.35), Kick+WallSplat 12.06, Strike+Flurry 14.22 (4x3.5), Sweep+Spin 7.25 (9x0.8), Launch+Flurry 11.42, Charge+Crush 12.06 (knocked back to 18.6 studs), Launch 8. Grab/Quake/Blink(+Afterimage decoy spawned)/Anchor(+Absorb, pulled to 2.3 studs) all hit.
- Chakra/cooldown: Launch -25 / 9 s; Strike+Heavy+Burst -40 / 8 s; Kick+WallSplat -28 / 6 s; out of chakra → `chakra`.
- Launch → dummy KnockedUp + AirComboVel, me AirCombo + ForceAir, risen ~10 studs; 3 air M1s all hit with KnockedUp kept (legacy string); V Air Strike+Diving hit and dropped the dummy to the ground, KnockedUp cleared.
- Non-Taijutsu (Class "") in an air-combo state: M1 ran the normal ground string (no NoAir/AirCDL). Taijutsu same setup: legacy air branch (NoAir set). Air counter: `AirGate.fistAir` → AirCDL set (direct call; the remote attempt was rate-limited).
- Swift Fist: hit counter reached 5 (6-hit string). Dash-cancel attribute set.
- Not tested: Counter (needs a real attacker), Steadfast parry window/block reduction, Strong Fist posture bonus, Crush vs a live parry, Wall-splat on a wall.
- Reset: Class/Subclass/Utility/OwnedParts/Builds and dev attributes cleared, dummy removed.

## Follow-up edits (after the playtest, not playtested)
- Dash-cancel wired: `StarterCharacterScripts.Input` Q handler (~L1150) ignores "Attacking" in its CanAttack check while the character attribute `KuraiDashCancelUntil` (server-set, replicates; only set with the switch on, unarmed Taijutsu, 1 s window) is in the future. Backup: `KuraiCombatOld.Input_preClasses_2026-12-20`.
- Steadfast: the parry-only (hit-stun) timer in `Moves.block` now uses the same `parryWindowMult` hook, so the x1.5 window is consistent.

## Tuning suggestions
- Damage per chakra is flat (Strike 10 dmg for 15 vs M1 4 free); consider Strike 12, Kick 14 so parts beat M1s. Flurry 0.35 x 4 = 1.4x is strong with Heavy (1.89x); cap Flurry+Heavy or set Flurry 0.3.
- Charge `dashDistance` 18 feels short for 22 chakra; 24 suggested. Launch cooldown 9 s is long for the air-combo opener; 7 s.
- Animation picks (Hit2, Kick2, LeafWhirlwind, Smash, AirHeavy, ChainPull) are first guesses: many DefaultAnims failed to load in Studio (group asset permissions), so they need an owner eye-check in a live server.
