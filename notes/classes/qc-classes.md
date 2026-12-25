---
date: 2026-12-20
tags: [qc, class-kit, combat]
updated: 2026-12-20
---
# QC: class kits vs movement / push (static review + 1 playtest)
No scripts changed. No class-code bug found that breaks movement or push.

## Playtest (1 start; unanchored dummy without its AI, rebuilt before every cast)
Cast: Tai Charge/Strike/Blink/Anchor/Launch, Ken DrawCut/BladeDance/WireTrap (Katana), Nin BodyFlicker, Fuin BindingSeal, Gen Hallucination, Med ChakraFist. Checked at 0.15 s and 2 s on caster + dummy: network owner, movers, WalkSpeed/JumpPower/AutoRotate/PlatformStand, Effects.
- Ownership: the server takes the root mid-dash (Strike step, BladeDance blink), and it was always back with the player by 2 s (owner = player, manual). No leftover movers, no Anchored, WS 16 / JP 50 / AutoRotate on / PlatformStand off.
- Timed effects all cleared. The only leftovers were Tethered (Anchor, 3 s by design) and KuraiGenjutsu (4.5 s by design). Combat2/NoRegen are the normal combat tags.
- Push (Combat V2 `Push`) as Taijutsu and as Kenjutsu: dummy got the knockback BodyVelocity and the caster got Push/PushCD. Works.
- No class errors in the log.

## Static review
- `_Kit.slide`/`teleport`, Taijutsu `slide`, Kenjutsu `blinkTo`: ownership is handed back on every exit, including Stunned or death mid-dash. Overlapping slides can hand it back ~0.1 s early (a small jitter, not a stuck state).
- Hooks are gated on class (`isTai`/`subOf`/`gate`). A nil Class gives nil (no change). Push uses `postureMult` (attackKind "Push"): Tai receiver -10%, Heavy Blade blocking -25% (design). The parry 5th arg is used only by Kenjutsu.
- Genjutsu recs end on damage, death, caster death, removal, leave and time. Kit world objects are cleaned on CharacterRemoving/leave. The Shield Heartbeat disconnects on its timer.
- The Medical regen loop and the showcase refill (every 0.15 s) are cheap per player.

## Air combo trigger (NOT changed; owner decides)
`Moves.light` (Fist) -> `Taijutsu.hooks.fistAir` -> `AirGate.fistAir` takes the M1 when:
Class == Taijutsu AND (Humanoid Freefall or Jumping, or Effects.ForceAir) AND (Effects.AirCombo, or none of AirCDL / AirCombo / NoAir).
So ANY jump+M1 by a Taijutsu player with Combat V2 runs the legacy Aircounter: a zero-velocity BodyVelocity that hovers them for 0.3 s, then AirCDL for 2 s. This happens even with no target (confirmed). Kenjutsu jump+M1 = a normal M1 (confirmed).
Proposed fix: in `AirGate.fistAir` drop the `airCounter` branch (only take the M1 when Effects.AirCombo is set by Launch/Rising). Alternative: only allow the counter if an enemy within ~8 studs has KnockedUp.

## Possible "movement feels different" causes (not class-kit bugs)
- The Taijutsu air hover above.
- Showcase `KuraiInfinite` keeps HP at max, so sprint speed (16 + 11 + 5*HP fraction, Input) is always the top value.
- Test harness only: the client Humanoid once sat in `Physics` state. Input's RenderStepped recovery did not run in the MCP client, so it is likely an artifact. Watch for it live.

## Cleanup
Ended on class Taijutsu, dummy and QC remotes removed, NoCD cleared, playtest stopped.
