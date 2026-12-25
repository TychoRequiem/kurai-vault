---
tags: [combat]
date: 2026-12-20
---
# Combat animation overlap investigation (read-only, 2026-12-20)

Method: read CombatCore, Moves, Config, WeaponStats, DamageService hit/block/stun sections, Input client script, QoL_Server rest. Real animation priority/length was read from the published KeyframeSequences via KeyframeSequenceProvider in Edit (no changes made).

## Measured priorities and lengths (s)
| Anim | Priority | Len | Notes |
|---|---|---|---|
| Hit0 / Hit1 / Hit2 / Hit3 | **Idle** | .40/.32/.27/.35 | Fist M1 1-4 |
| Hit4 | Action | .82 | Fist finisher |
| Katana0-4, Heavy0-4 | Action | .50 / .70 | Katana0-3 swings |
| Block, KatanaBlock | Action, **loop** | .60 | block hold |
| Blocks/1-4 (blocked-hit reaction) | Action | .20 | DamageService:997, played on every blocked hit |
| Stuns/1-3, Fling | Action | .30 | hit reaction (stun is .6-.7) |
| KunaiCounter / KatanaCounter / SameCounter | Action (code sets **Action2**) | .60, cut at .45 | parry counter |
| Recoil | Action | .23 | parryStagger is .9 |
| Blockbreak | Action | .60 | breakStun 1.2 |
| Push | Action | .80 | push lock only .4 |
| Run, SwordRun, KunaiRun (client Input) | Action, **loop** | ~.5 | sprint |
| Sit (campfire rest) | Action, loop (forced) | - | QoL_Server:283 |

Nearly everything is `Action`, so overlap is decided by play order/weight blending, not by priority. Only the Action2 parry counter and the Idle Hit0-3 break that pattern.

## Findings, ranked by how visible they are in a normal fight

### 1. Counter-attack after a parry is hidden under the parry counter anim (visible jank, gameplay feel) - HIGH
- Input: defender parries (F tap), then M1 immediately (the intended "free counter" within `parryStagger` 0.9).
- `parryFeedback` plays the counter at Action2 for 0.45 s (CombatCore:309-314). `Moves.light` drops Block and plays the swing at Action (Fist Hit0-3 = Idle!) (Moves:180-193). Action2 (and Action over Idle) wins on every limb the counter keys, so the swing is mostly invisible/blended for up to ~0.4 s while the hitbox goes live at +0.2 s. Looks like the hit lands with no swing.
- Fix (minimal): keep the counter track in state (`st.parryTrack = track` in parryFeedback) and in `Moves.light`/`heavy`/`push`, before playing, `if st.parryTrack and st.parryTrack.IsPlaying then st.parryTrack:Stop(0.05) end`. (CombatCore.getState(character).) Alternatively cut the counter to ~0.25 s via `Config.parryAnimTime`.

### 2. Fist M1 hits 1-4 play at Idle priority (visible jank) - HIGH for fists
- `Hit0-3` are Idle; `Hit4` Action. Anything Action/Movement overrides them: the sprint Run loop (Input:154, Action), Crouch (Movement), Blocks/Stuns (Action). Sprinting + M1 with fists shows the run cycle, not the punch, for hits 1-4 and then Hit4 pops in. Katana string (Action) blends with Run instead.
- Cause: asset priority of Hit0-3, not code. Fix: re-export Hit0-3 as Action in the animation editor, or `track.Priority = Enum.AnimationPriority.Action` in `Moves.light` right after `playAnim` (Moves:192) - one line, safe for all weapons.

### 3. Sprint (client, Action loop) runs underneath swings and block (visible jank) - MED-HIGH
- Input:154/560 starts `Run`/`SwordRun` and never stops it on attack/block/stun. Server only locks WalkSpeed (`Speed -6`, `Speed -600000`), so legs keep running in place while swinging or blocking, blending with the server's Action tracks (same priority, both weight 1).
- Also: server `cancelSwing` cannot stop these (client-owned tracks).
- Fix: in Input, stop `sprintAnim`/`swordSprint` while `Effects.Attacking`, `Block` or `Stunned` exists (the client already tests these at line 1470), or set Run to Movement priority (below Action).

### 4. Hit reaction vs a swing that is still playing (visible, gameplay-affecting) - MED
- Input: attacker mid-swing / mid-M2 wind-up gets hit. DamageService plays `Stuns/N` (Action, .3 s; :2120/:2130) and stuns. Nothing stops the attacker's swing/heavy track (Moves only checks `Stunned` after the windup and returns, :219, :322). The 0.45-0.7 s heavy anim (or Katana 0.5) keeps playing and blends with the flinch; heavy is the worst (Heavy0 .7 s vs 0.3 s flinch). Hitbox correctly never spawns.
- Fix: in `Moves.light`/`heavy`, store `track` and on the post-windup `Stunned` return do `track:Stop(0.1)`. Even better, in DamageService before the Stuns LoadAnimation (:2108) call a shared `stopSwingTracks(hitchar)`.

### 5. `cancelSwing` stops every Action+ track (gameplay-affecting, usually cosmetic) - MED-LOW
- CombatCore:326-338 stops all Action/Action2/3/4 server-owned tracks on the parried attacker: Block hold track, campfire `Sit` rest (Action), weapon-hold/emote tracks played from the server, `Blocks/N` flinches. Since almost every animation here is Action, "Action+" is effectively "everything". Resting players cannot be in combat so practical impact is low, but any server-played emote/hold on a parried attacker is cut.
- Fix: stop only tracks named in an allowlist you recorded: store swing track in `st.swingTrack` (set in Moves.light/heavy) and stop just that one; or filter by `track.Animation.Name` starting with the weapon's `anims.light`/`heavy`.

### 6. Special-block tracks left looping after guard break / hit (visible jank, fist only) - MED
- Fist has `characterBlockSpecials = true` (WeaponStats:122). With Ribcage/ItachiSusanoo/RightSand, Moves.block(true) starts `RibBlock` (4 s loop) / `ItachiSusanooBlock` / `SandHandsBlock` on the construct's own animator (Moves:437-448). These are only stopped by Moves.block(false) (:457-464). `breakPosture` (CombatCore:194) and DamageService:1721/2179 call `AttackService.StopBlock`, which only stops "Block"-named tracks on the humanoid (AttackService:81-95). Result after a guard break or a stunning hit: Susanoo/rib arms keep guarding while the Block value and DefenseBoost are gone.
- Fix: make CombatCore.breakPosture (and a hit with stun) call `Moves.block(character, false)` instead of `StopBlock` for characters with these specials; or extend `StopBlock` with the same three stopTracks.

### 7. Push anim outlasts the push lock (visible, small) - LOW-MED
- Push is 0.8 s, `lock = windup .15 + active .15 + .1 = 0.4` (Moves:479). At 0.4 s the player can M1 / F again while Push still plays: Push (Action) blends with the swing or the block hold for 0.4 s; no cancel.
- Fix: stop the Push track on the next action (store `st.pushTrack`, stop in light/heavy/block-start), or `AdjustSpeed(2)` on the Push track, or raise lock to 0.55.

### 8. Block hold vs. the 0.2 s blocked-hit flinch and parry counter (cosmetic, by design) - LOW
- `Blocks/N` (Action, 0.2) layered on `Block` (Action loop): brief blend, intended. The Action2 counter hides the hold for 0.45 s then it "snaps back" (the comment says so). The snap is a hard cut: `Stop(0.15)` fade but hold resumes at its own time position, so it can pop. Optional: fade 0.25.
- Guard break: `Blocks/N` (0.2) plays immediately before Blockbreak (0.6): 0.2 s overlap (DamageService:997 then CombatCore:200). Cosmetic. Fix: skip the Blocks anim when `kcResult.breakGuard`.

### 9. Defender is hit again while the Action2 counter is playing (cosmetic) - LOW
- If someone else hits the parrier (jutsu / other player) in the 0.45 s, Stuns/Blockbreak/Fling (Action) are drawn under the Action2 counter, so the reaction is invisible for that long. Fix: same as #1: stop `st.parryTrack` in DamageService before the reaction anim, or `onHit` calls `Stop`.

### 10. Block-in-stun (CanBlock) overlap (cosmetic, by design) - LOW
- After hit 2 the target can start Block while Stuns/N (0.3 s) still plays: Block hold blends with the flinch in the first 0.3 s. Acceptable; fade-in time: `CombatCore.playAnim` uses default 0.1; passing `:Play(0.05)` for Block would hide it.

### 11. Recoil much shorter than the stagger (cosmetic) - LOW
- Recoil 0.23 s vs parryStagger 0.9 s: attacker stands neutral for ~0.65 s while stunned. Fix: AdjustSpeed(0.3) on the recoil track or a second idle-stagger pose.

### 12. Fling (finisher / clean M2) vs knockback (cosmetic) - LOW
- Stuns/Fling 0.3 s vs knockback 0.35 s vs stun 0.6-0.65 s: flinch ends, character slides the last 0.05 s upright, then stands stunned 0.3 s. Not an overlap bug. M2 on a blocker is blocked correctly (knockback dropped, only Blocks/N plays; `if not trueblock` at DamageService:1119 skips the Stuns reaction, so no hit reaction on a blocking/parrying defender - verified OK).

### 13. Repeated LoadAnimation per swing / hit (track churn) - LOW (no real leak found)
- `CombatCore.playAnim` (:152) loads a new track each call; Moves.light per swing, DamageService:997/2120/2130 per hit, parry/recoil/blockbreak per event. Roblox's hard limit is 256 *playing* tracks and unreferenced finished tracks get collected, so no leak at normal rates, but a tournament of NPCs adds churn. Looping tracks are only Block (stopped on release/break/stun - the only long-lived ones, apart from #6).
- Fix (optional, later): cache `track` per (animator, animation) in a weak table inside `playAnim`, `track:Play()` re-uses it. Keep `:Stop()` before re-play.
- Client/server doubling: no combat swing/block/parry anim is played by both client and server. The client only plays sprint/dash/jump anims. Old (unmigrated) weapons load KatanaBlock without naming it "Block" in their own scripts, so `stopTracks` would not find those: only matters for weapons still on old scripts.

### 14. Timing vs swing windows (fine, minor) 
- Fist M1: anim .40/.32/.27/.35 vs windup .2 + active .2 + recover .4 -> no overlap with next swing. Hit4 .82 vs finisherRecover 1.0 OK.
- Katana/Black Rod: anim .5 vs `recover` .45 (minus ComboBoost) -> the next swing starts up to 0.05 s (more with ComboBoost) before the previous anim ends: harmless blend since both Action.
- Executioner: animSpeed .85 -> .59 s vs recover .6 OK. Heavy: Katana4 at .75 = .67 s vs windup .45 + recover .55 OK; Executioner heavy .83 vs windup .6 + active .2 = .8, fine.
- Hitbox ends before anim in all cases; M1 anim plays at t=0 while the hitbox opens at +0.2 s, so whether the strike pose lines up needs keyframe markers/eyeballing (playtest).
- Fade times: swings use the default 0.1 fade-in; cancelSwing stop 0.05; counter 0.15; rest 0.3. No issues.

## Not verified / needs a real playtest
1. Whether Hit0-3 at Idle are overridden by the Animate tool-hold / Katana hold animation (no Animation instance found under the three tools; the hold comes from Animate's tool animation). Test: equip Katana, M1 x5, look for "sword hold pose" fighting the swing.
2. Sprint + M1 / sprint + block (finding 3): confirm Run keeps playing while WalkSpeed is locked.
3. Exact feel of finding 1 (parry -> M1 inside 0.45 s) on fists and Katana.
4. Whether `Hit0-3` Idle was intended (e.g. to let an upper-body walk show through) - owner call.
5. Keyframe timing (hit frame vs windup 0.2/0.26 s) for each weapon.
6. Susanoo / Ribcage / Sand fist blocks (finding 6) need those jutsu active.

## Suggested first patch (smallest, highest value)
1. Moves.light: set swing track Priority to Action; stop `st.parryTrack`, Push track before swinging (#1, #2, #7).
2. Store swing track; stop it when a stun begins (Moves post-windup + DamageService before Stuns anim) (#4).
3. `cancelSwing`: stop only the stored swing track (#5).
4. Input: stop sprint anim during Attacking/Block/Stunned (#3).
5. breakPosture: use the full block-stop for special blocks (#6).

## Fixed (KuraiAnimFix 2026-12-20)
Animation only. Backups in ServerStorage.KuraiCombatOld: CombatCore_, Moves_, Input_ `_preAnimFix_2026-12-20` (disabled). All three compile (loadstring). Not playtested.
New helpers in CombatCore (after `playAnim`, ~line 163): `stopCounter(character)` and `setSwingTrack(character, track, slot)` (stores the track in the posture state; stops it with a 0.1s fade if `Stunned` appears, then disconnects).

1. **Counter swing hidden after parry**: CombatCore `parryFeedback` stores `getState(victim).parryTrack`; `Moves.light` / `heavy` / `push` call `CombatCore.stopCounter` (0.05s fade) before their anim. Check: parry, then M1/M2/E at once; the swing must show and the counter must cut.
2. **Fist Hit0-3 at Idle**: `Moves.light` sets `track.Priority = Action` after `playAnim` (~line 195). Heavy not changed (assets are Action). Check: sprint + fist M1 x5.
3. **Sprint Run loop over swings/block**: `StarterCharacterScripts.Input`. New `sprintSuppressed()` (~line 144) plus a RenderStepped watcher (~line 172) that stops Run/JinRun/FanRun and tool run anims while Attacking/Block/Stunned exists and resumes base Run after. The tool-run replay loop (~line 270) now also checks `not sprintSuppressed()`. Sprint logic is unchanged. Check: hold shift, M1 and block with fists, katana and kunai; legs must stop running and run must resume after.
4. **Swing/heavy not stopped when hit**: `setSwingTrack` is called from `Moves.light` and `Moves.heavy`. The track is stopped on `Effects.ChildAdded "Stunned"`. The watcher is dropped when the track stops, or after 2s. Check: hit an NPC mid-heavy wind-up; its heavy anim must cut.
5. **cancelSwing**: CombatCore `cancelSwing(character)` now stops only `st.swingTrack` and `st.pushTrack` (0.05s). Check: a parried attacker's swing cuts; block, rest and emote tracks are untouched.
6. **Special blocks after guard break**: `breakPosture` calls `Moves.block(character, false)` (lazy `pcall(require, script.Moves)` to avoid the circular require) before `AttackService.StopBlock`. Check: Ribcage/Susanoo/Sand block, get guard-broken; the construct block must stop. The DamageService stun paths (:1721/:2179) are NOT changed; they still only call StopBlock.
7. **Push anim vs lock**: `Moves.push` stores the Push track and `task.delay(lock)` stops it with a 0.1s fade. Also stopped on Stunned. Check: push, then M1 at ~0.45s; no Push pose bleed.

Skipped: the optional blocked-hit flinch stop at Blockbreak (needs a DamageService edit; cosmetic). No balance, timing, damage, posture or cooldown values were touched.
