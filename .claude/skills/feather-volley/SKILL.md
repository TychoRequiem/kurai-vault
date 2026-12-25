---
name: feather-volley
description: Fan of curved white feather projectiles fired along the ground from a boss/NPC (ranged volley, with trails and hit splatter). Use for ranged boss attacks or any multi-projectile fan.
---
# Feather volley (see roblox-vfx-basics)

## Look (ref 0:38)
Boss at distance fires ~5-9 white curved feather blades in a fan (~40-60 deg) low across the ground toward the player. Each has a thin white streak trail, slight curve/spiral, flies fast (60-90 studs/s). Pale against the dark fog; hits give red splatter + a small white puff; misses stick/fade into ground with a dust puff.

## Timing
Brief windup: boss pose + feather glint 0.5-0.8s (optional faint white lane lines on ground as telegraph). Fire all in 0.0-0.25s (slight stagger). Lifetime ~1.2s or max range 80 studs.

## Build
Server `FeatherVolley(originCF, count, arcDeg, speed, damage)`:
- Directions: `for i=1,count do angle = -arc/2 + arc*(i-1)/(count-1); dir = (originCF * CFrame.Angles(0, math.rad(angle), 0)).LookVector end`.
- Simulate each projectile on server without parts: per `Heartbeat` step, `workspace:Raycast(pos, dir*speed*dt, params)` (blockcast with `Shapecast`/`workspace:Blockcast` for width 1.5). On character hit: `TakeDamage`, mark dead; on world hit: dead. Max range/time end. One shared Heartbeat connection for the whole volley, disconnect when all dead.
- Fire `VfxEvent("Feathers", {cf=originCF, count, arc, speed})` once; client re-derives the same directions (deterministic) so the server sends no per-projectile data.
Client:
- Template feather: thin Part (Size ~0.2,0.1,2.5; or a MeshPart/ wedge pair) `Neon`, white, with a `Trail` (2 Attachments, `Lifetime=0.3`, `Transparency` 0.2->1, `WidthScale` taper).
- Move with `RenderStepped`: `pos += dir*speed*dt`, curve = rotate dir slightly (`dir = CFrame.Angles(0, curveRate*dt, 0):VectorToWorldSpace(dir)`), keep Y at ground+1 via raycast every few frames, spin about its look axis.
- On client-visible end (time/range): tween Transparency 1 in 0.15s, Destroy. On hit event from server (`VfxEvent("FeatherHit", pos)`): `Emit` red droplets + white puff.
- Sounds: whoosh on fire.

## Checklist
[ ] server hit detection independent of client visuals [ ] same speed/curve on both sides (or server uses straight path, client visual curve minimal) [ ] fan angle gaps leave a dodge lane/jump window [ ] trail objects destroyed [ ] projectile count/speed exposed as attack params
