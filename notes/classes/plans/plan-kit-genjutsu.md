---
tags: [classes]
date: 2026-12-20
---
# Plan: Genjutsu class kit (2026-12-20, for owner review)

Built like Taijutsu: 1 Action + Modifiers = one move on G/V/C (Z → key). **Light** genjutsu are screen effects shown only to the victim (others just see them act oddly); **strong** genjutsu freeze. All genjutsu are **short and breakable**: press **X** (Kai, 10 chakra a press) to break out; light ones need 1 press and also break when you take damage; strong ones need 3 presses and don't break on damage.

## Actions (light unless marked)
- **Glare:** eye contact only (the target is facing you, within 30 studs, clear line of sight): blurred screen and **reversed movement** for 2 s.
- **False Image:** a see-through copy of you appears beside you and mirrors your movement for 8 s; it vanishes the moment anything hits it.
- **Hallucination:** the target sees 3 grey copies of you lunge at them from around and vanish, with fake bursts.
- **Blackout:** the target's screen goes almost black for 4 s (a small clear circle comes later with the UI pass).
- **Mirage:** for 5 s the target sees you 8 studs to the side of where you really are.
- **Bind (strong):** only on a target already in one of **your** light genjutsu: frozen for 2 s.
- **Puppet Mind** (Illusionist): the target's movement drifts in random directions for 4 s.
- **Haunting Melody** (Sound Weaver): everyone within 15 studs gets a distorted, tinted screen and is slowed 40% for 4 s. No eye contact needed.
- **Torment** (Tormentor, strong): a 2 s freeze with damage over time. Works alone (long cooldown).

## Modifiers
- **Lingering:** lasts 50% longer. **Quick:** faster cast, 30% shorter.
- **Area:** hits every enemy within 12 studs of the mouse point, no eye contact, 30% shorter (not on Bind, Torment, Puppet Mind).
- **Subtle:** the victim gets no "you're in a genjutsu" flash at the start, only the effect.
- **Deep:** +2 presses to break.
- **Layered:** when it ends or breaks, a second layer at half length starts once.
- **Mind Lock** (Illusionist): X presses do nothing for the first 1 s.
- **Resonance** (Sound Weaver): your squadmates deal +15% damage to your victims while it lasts. *(needs lead S2)*
- **Drain** (Tormentor): you gain the HP and chakra the victim loses to it.

## Numbers (ClassData, owner can change)
| Part | Chakra | CD | Values |
|---|---|---|---|
| Glare | 20 | 6 | duration 2, range 30 |
| False Image | 25 | 10 | duration 8, range 40 |
| Hallucination / Blackout | 30 / 25 | 10 / 9 | duration 4, range 30 |
| Mirage | 30 | 10 | duration 5, offset 8, range 35 |
| Bind | 40 | 16 | freeze 2, presses 3, range 30 |
| Puppet Mind / Haunting Melody | 30 / 35 | 10 / 12 | 4 s drift 0.6 / 4 s radius 15 slow 0.4 |
| Torment | 45 | 18 | freeze 2, dps 5, presses 3 |
| Lingering / Quick / Area | 8 / 5 / 12 | +1/0/+2 | x1.5 / startup x0.6 dur x0.7 / radius 12 dur x0.7 |
| Subtle / Deep / Layered | 8 / 14 / 12 | +1/+2/+2 | — / +2 presses / second layer x0.5 |
| Mind Lock / Resonance / Drain | 8 / 10 / 10 | +1/+1/+2 | 1 s / +15% / 100% |
New tuning constants in the module (owner can change): break cost 10 chakra/press, **hard caps light 6 s / strong 2.5 s**, immunity 3 s after any genjutsu ends.

## Passives
- **Mind's Eye:** your genjutsu last 20% longer; genjutsu on you are 30% shorter (both in the kit's duration maths). Seeing others in genjutsu: UI later (S7).
- **Illusionist:** single-target genjutsu +30% (kit). **Sound Weaver:** Area radius +50%, Melody no eye contact (kit). **Tormentor:** your victims lose 3 chakra/s while caught (kit).
- Sharingan resistance / eye genjutsu: with the dojutsu pass later.

## Fairness
Hard caps above after all multipliers; 3 s immunity after any genjutsu ends (no chain-locking); taking damage ends light ones; NPCs get a 20% slow instead of screen effects (strong freeze works on NPCs); max one active genjutsu per victim (new replaces old only if stronger).

## Recommended coder: **Sonnet** (server state + new client renderer + break remote, edge cases).

---
## Implementation notes (coder)
- Needs lead S5 first: `ReplicatedStorage.Kurai.Remotes.GenjutsuBreak` + `StarterPlayer.StarterPlayerScripts.KuraiGenjutsuClient`. No Lighting, no GUI: effects are `BlurEffect`/`ColorCorrectionEffect` parented to `workspace.CurrentCamera`, removed on end.
- **Server state:** `apply(S, victim, kind, dur, opts)` makes `victim.Effects.KuraiGenjutsu` (Folder, one at a time) with attributes `Kind, Caster (UserId), EndsAt (workspace:GetServerTimeNow()), Strong, Presses, LockUntil, Subtle, Offset (Vector3), Drift`. Duration: base x Lingering/Quick/Area mults x (1+0.2 caster Mind's Eye) x (1-0.3 victim Mind's Eye) x Illusionist 1.3 (single) → clamp caps. Skip if victim attr `KuraiGenImmuneUntil` > now. `end(victim, why)` destroys folder, sets immunity, Layered re-apply once (`opts.layer=2`).
- Damage break: `Humanoid.HealthChanged` drop while `not Strong` → `end("damage")`. Remote: X press → if `LockUntil` passed and `Kit.addChakra(char,-10)` ok → `Presses -= 1`, 0 → `end("kai")`; rate-limit 6/s.
- Strong freeze: `Kit.stun(v, dur)` + Jump lock; Torment `Kit.dot(S, v, dps, dur, "Torment")`; Drain → `Kit.heal(S, S.character, tick)` + chakra moved with `Kit.addChakra`. Tormentor passive: 1 s loop `Kit.addChakra(victim, -3)` while folder exists.
- Targets: `Kit.nearestToAim(S, range, 20)`; Glare eye check: `(casterPos - vPos).Unit:Dot(vLook) > 0.5` + raycast clear. Area: `Kit.enemies(S, clamp(aim, 30), radius x (1.5 Sound Weaver))`. Melody: `Kit.enemies(S, root, radius)` + `Kit.slow(v, slow, dur)`.
- False Image: server clone like Taijutsu `afterimage` (T 377-435), transparency 0.5, follows caster CFrame + 4 studs side each Heartbeat, removed on its Humanoid HealthChanged or duration.
- **Client renderer** (watch own `Effects.KuraiGenjutsu`): Glare blur 12 + reversed move: `RunService:BindToRenderStep("KuraiGen", Character+1, ...)` → `humanoid:Move(-controls:GetMoveVector(), true)`; Puppet Mind: same + rotating random vector x Drift; Blackout: ColorCorrection Brightness -0.75 + Blur 6; Hallucination: 3 local clones of caster (`Archivable` clone, grey, anchored) tweened at the victim then destroyed, `Poof` emit; Mirage: caster parts `LocalTransparencyModifier=1` + local clone at Offset following; Melody: Blur 8 + TintColor purple, low-pitch `ShockS`. Subtle false → short white flash on start. X → `GenjutsuBreak:FireServer()`.
- Anims: caster `FourSymbolsSeal` short segment (0.4 s) for casts; Glare no anim. Sounds: grep `ServerStorage.JutsuTools` genjutsu tools' Sound children (e.g. "Sharingan Genjutsu") for a cast sound, else `Tap`.

## Playtest checklist (2 clients)
1. Glare facing → blur + reversed WASD 2 s; Glare from behind → no effect, chakra spent.
2. Blackout+Lingering: 6 s dark; hitting the victim ends it early.
3. Hallucination then Bind: frozen 2 s; 3 X presses break it early; Bind with no light genjutsu fails.
4. Torment+Deep needs 5 presses; Drain heals caster; caps hold (≤2.5 s freeze).
5. Re-casting right after a break is blocked for 3 s (immunity).
