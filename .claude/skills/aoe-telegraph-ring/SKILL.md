---
name: aoe-telegraph-ring
description: Build the red ground-ring damage telegraph (target-style AoE warning) under a player or at a point, then resolve damage. Use for boss slams, spread attacks, any dodgeable AoE.
---
# AoE telegraph ring (see roblox-vfx-basics)

## Look (ref frames 0:08, 0:14, 0:44)
Flat on terrain. Bright red outline ring + faint translucent red fill (~0.8 transparency) + a thinner inner ring (~60% radius), reads like a target. Radius ~2-3 player widths for hits, larger for slams. Appears under/near the player BEFORE the hit; fill grows/brightens as the hit nears. At impact: ring flashes white-red, fades 0.2s, dust/blood particles.

## Timing
Windup 0.8-1.5s (shorter = harder). Spawn: scale-in 0.15s. Fill: inner disc tweens from radius 0 to full over windup (a "charging" cue). Impact at windup end. Fade 0.2-0.3s.

## Build
Server `AoeAttack(origin, radius, windup, damage)`:
1. `VfxEvent:FireAllClients("AoeRing", {pos=origin, r=radius, t=windup})`.
2. `task.delay(windup, ...)`: `workspace:GetPartBoundsInRadius(origin, radius, overlapParams)` (or XZ distance on HumanoidRootParts, ignore Y), dedupe by Humanoid, `Humanoid:TakeDamage(damage)`; skip players with i-frame/dodge flag.
Client `AoeRing`:
- Raycast down to ground; 3 parts: outline ring (Cylinder, thin neon red, or ring PNG on SurfaceGui Top face), fill disc (red, transparency 0.8), inner ring. Easiest: one flat Cylinder with a ring-texture `Decal` on Top (Color3 red) for outline + a second cylinder for fill.
- Ring tween: `Size` from 0 to full 0.15s; fill disc `Size` 0 -> full over `t` (Linear); `Transparency` of fill 0.85 -> 0.55.
- At `t`: flash `Color3` to white then tween `Transparency` to 1 in 0.25s; `ParticleEmitter:Emit(15)` of dust; `Debris` cleanup.
- Optional: follow target for first 60% of windup (re-send position from server every 0.1s or let client lerp to the target HRP), then lock position for the last 40% so it's dodgeable.

## Checklist
[ ] snaps to slope/terrain [ ] lock position before impact [ ] radius identical in server hit check and visual [ ] ring uses red only, scene stays muted [ ] works for multiple rings at once (spread: loop with offsets) [ ] cleanup
