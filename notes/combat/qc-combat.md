---
tags: [combat]
date: 2026-12-20
---
# QC: push (E) and combo-stun movement (2026-12-20)
Owner report: "the stun increase changed the movement physics, push doesn't work anymore". **No scripts were changed.** Nothing was backed up because nothing was edited.

## What was checked
- Push path: `StarterPack.Combat V2` E → `Combat V2.Push` → `Push.Script` → `CombatGuard.check("Push")` → `CombatCore.Moves.push` (:491) → `CombatCore.applyPush` (:533). Diffs against `KuraiCombatOld` (preAnimFix / preClasses / preKits) show the push path only gained the AnimFix track handling and one `kuraiHook("postureMult")` multiplier (Taijutsu x1.15). Nothing in it can stop a push.
- Combo stun: `Config.comboStunBonus = 0.15` (added in round 5, before classes) is used only at `Moves.light` :252. DamageService (:2146-2168) applies Stunned for `stun`, and Speed/Jump/SpeedSet for `stun + 0.2`. The Input speed code (:1510-1632) is unchanged apart from the NaN guard and `kuraiHpFrac`. None of the class/kit changes touch WalkSpeed, BodyVelocity, AutoRotate or PlatformStand on the non-class path.

## Playtest (solo Studio, class Taijutsu, dummy in workspace.Alive)
- Real **E** key on a dummy that isn't blocking: Push, PushCD and Attacking are added, and the dummy moves ~15 studs (finisher knockback 55 for 0.35 s).
- E into a **blocking** dummy (front cone): block and break sounds play, posture goes 0 → 52 (35 x 1.3 x Tai 1.15), and it moves ~15 studs. The next push is refused for 5 s (`pushCooldown`). This is by design (round 3): **one push does not break a fresh guard**.
- Dummy Fist string on the player (client measured): WalkSpeed 16 → 6 (SpeedSet 6) and JumpPower 0 for the whole string. M1 knockback is 15 for 0.1 s, the finisher 55 for ~0.4 s. Speed and jump **return to 16/50 about 0.2 s after the last stun**. No stuck speed, no leftover BodyVelocity, state stays Running.
- Player M1 on the dummy: own WalkSpeed is 10 during swings, 0 on the finisher, and back to 16 afterwards.
- A parry-only F while stunned: the Block and Jump effects are added and then cleaned up. Speed and jump are restored.
- Test-harness note: modules required from execute_luau are separate copies (`_G.AddItem` is nil there, so DamageService:2053 errors). Drive moves through a Script inside the game instead.

## Likely explanations (design interactions, not bugs)
1. Fist hits land every 0.4 s and stun lasts 0.75 s (it was already 0.6). A victim is locked for the whole string plus about 0.95 s of slow/no-jump after it. E and Q need `CanAttack`, so you **can't push or dash out mid-combo**, and the escape after the last hit comes 0.15 s later than before.
2. Push while your own M1 recovery (`Attacking`, 0.4 s) is running is silently refused. There's no feedback on the 5 s cooldown either.
3. Push only adds posture to a blocker. It breaks a guard only if the bar is already high.
4. In Studio, class hooks are always on: a Taijutsu jump+M1 runs the legacy air combo (`AirGate.fistAir`), which uses AirComboVel hover/knock-up physics.

## Still to verify (needs 2 players, or live)
- Push on a **player** victim, blocking and not (BodyVelocity on a client-owned root).
- Whether the "movement" complaint is (1) or (4) above. Ask the owner which: during the victim's stun, or jump+M1 as Taijutsu.
- If the owner wants escape windows back: lower `comboStunBonus` (e.g. 0.05), or let Push ignore `Stunned` (a "burst"). Both are owner decisions.
