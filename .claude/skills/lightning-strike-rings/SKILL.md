---
name: lightning-strike-rings
description: Lightning bolts that call down from the sky onto several red AoE rings with a white-gold impact burst. Use for boss spread attacks / storm phases; combines with aoe-telegraph-ring.
---
# Lightning onto rings (see roblox-vfx-basics, aoe-telegraph-ring)

## Look (ref 0:20, 0:32)
Several red rings spread around the player at once (some near, some offset). Then thin white jagged bolts fall straight from above the clouds onto each ring centre; on impact a white-gold burst of shards/dust plus a brief white flash, ring vanishes. Bolts are thin (0.3-0.6 studs), bright white, flicker 2-3 frames; world stays dark so the flash pops.

## Timing
Rings telegraph 1.0-1.4s, staggered 0.1-0.2s each. Bolt visual 0.12s ahead of damage (or exactly at impact), lasts ~0.2s. Impact burst 0.4s. Camera shake tiny.

## Build
Server `LightningVolley(centre, count, spread, radius, windup, damage)`:
- Pick `count` points: 1 on target + others randomly in `spread` (min spacing 2*radius*0.8 to avoid overlap); fire `VfxEvent("LightningRings", {points, r, t})`.
- `task.delay(windup + i*stagger, ...)` per point: hit-check radius, `TakeDamage`.
Client:
- For each point run the aoe ring (red), staggered.
- Bolt: build 8-12 segments from `p + Vector3.new(0, 80, 0)` down to ground; each point jittered: `offset = Vector3.new(rand(-3,3),0,rand(-3,3))`, decreasing near the ground. Use one `Beam` per segment between `Attachment`s on small invisible anchored Parts (`Segments=1`, `Width0=Width1=0.4`, `LightEmission=1`, `Color` white, `FaceCamera=true`, `Texture` optional). Or: `Beam` with `CurveSize0/1` + `Segments=10` and tween Width to 0.
- Flicker: tween `Transparency` 0->1 over 0.2s, optionally re-randomise segments once at 0.06s.
- Impact: `ParticleEmitter` (white-gold `ColorSequence`, `Emit(25)`, short Lifetime 0.3-0.5, upward Speed 20-40, `LightEmission=1`) + shockwave: a flat ring part tweening Size 0 -> radius, Transparency 0 -> 1 in 0.3s + brief `PointLight` (Brightness 8 -> 0, 0.2s).
- Sound: thunder crack at impact; low rumble at windup.
- Cleanup via `Debris`.

## Checklist
[ ] bolt x/z = ring centre [ ] damage only inside ring radius at impact [ ] spawn points validated on ground via raycast [ ] stagger gives readable rhythm [ ] bolts capped (<=8 per volley)
