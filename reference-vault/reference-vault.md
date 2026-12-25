---
tags: [reference]
status: current
updated: 2026-12-19
---
# Reference vault

Links and ideas saved for later, to use as reference when building things for Kurai.

| Added | Link | Note |
|---|---|---|
| 2026-12-19 | https://vm.tiktok.com/ZGd4oJf7T/ | **Running/dash and punch VFX reference** (Hovark, "First 2D VFX Test", 7 s, #robloxanimation). Frames in `reference-vault/hovark-2dvfx/`. See notes below. |
| 2026-12-19 | https://vm.tiktok.com/ZGd4E3gBs/ | Reference sent by the user, no note yet (not yet watched or described) |
| 2026-12-19 | https://vm.tiktok.com/ZGd4oFAj8/ | Reference sent by the user, no note yet (not yet watched or described) |
| 2026-12-19 | https://streamable.com/z5cnvo | **Style reference for VFX, NPC (boss) behaviour and damage AoE circles.** 48 s Roblox clip: player fights a large bird/feathered boss in a foggy dark pine forest. Frames saved in `reference-vault/z5cnvo-*.jpg/png`. See notes below. |

## z5cnvo: boss fight style notes

What I saw, sampled every 6 seconds (0:02–0:44):

**Damage AoE circles (telegraphs)**
- Flat red rings on the ground, drawn as a bright red outline with a faint red fill and an inner ring, so they read like a target. They sit flat on the terrain.
- They appear under the player before the hit lands, giving time to dodge (0:08, 0:44).
- Several rings at once for a spread attack, placed where lightning bolts then strike (0:20).
- Size is about 2–3 player widths for single hits and larger for slams.

**VFX**
- Lightning: thin white jagged bolts falling from the sky onto the rings, with a white-gold burst of shards on impact (0:20, 0:32).
- Feathers: volleys of white curved feather projectiles fired in a fan across the ground (0:38).
- Blood or red splatter particles on hits (0:14, 0:26).
- Purple and white slash/energy flashes on the player's own attacks (0:44).
- Everything is muted and desaturated apart from the red telegraphs and the white flashes, which makes the danger easy to read.

**NPC (boss) behaviour**
- The boss is large and keeps moving: it lunges along the ground at the player, flies up and hovers out of melee range, then dives back down (0:14, 0:26, 0:44).
- It switches between a close lunge/slash, a ranged feather volley, and lightning called down onto red rings.
- There are short gaps after each attack where the player can punish it.
- A boss health bar sits at the top centre under the player's bars, with the boss name.

**Setting:** dark pine forest, heavy green-grey fog, a dirt path.

## hovark 2D VFX: running and punching effect notes

The clip is a plain grey R6 rig on a Studio baseplate, animated in Blender/Studio, with hand-drawn **2D effects**: flat white shapes with jagged, brush-stroke edges, no glow and no colour. Frames in `reference-vault/hovark-2dvfx/`.

**Running / dash (0:01–0:02)**
- At the start of the dash, short white **speed streaks** with ragged edges trail behind the limbs (behind the forward foot and arm).
- In the middle of the dash, a **swirl of curved white strokes** wraps around the body: crescent shapes arcing around the torso and legs, like wind being cut. There's a wider **ground ring** of strokes around the feet where the body leans into the move.
- The shapes are opaque white with jagged, torn edges, and they last only a few frames before vanishing. There's no fade-out, the effect pops. It reads like anime smears, not particles.

**Punch (0:03–0:05)**
- The arm extends first with no effect (3.6 s). On the strike frame, a **horizontal white streak** shoots straight out from the fist along the punch direction (5.0 s): a long ragged-edged smear about twice the arm's length, thicker near the fist and torn into strands at the far end.
- The effect only lives for the impact frames. The windup and recovery have no effect.

**"After export" comparison (0:06–0:07)**: a small torn white shape on the foot, showing the effect is drawn per-limb and attached to body parts.

**How this maps to Roblox:** flipbook decals/`ParticleEmitter`s with `FlipbookLayout`, or a few frames of white jagged-edge textures on billboard/flat parts welded to limbs and the HRP. They're shown for 2–4 frames (~0.05–0.12 s each), use `LightEmission` 0 (no glow) and white `Color`, and are oriented along the motion (`ParticleOrientation` VelocityParallel or a `Beam`). Use for: sprint start/dash (streaks + swirl), each M1 strike frame (punch streak), and maybe the finisher (bigger swirl).

Back to [[Home]]. Build guides made from these references live in `.claude/skills/`.
