---
name: roblox-vfx-basics
description: Shared rules for building combat VFX/telegraphs in Roblox (Kurai). Read first when using aoe-telegraph-ring, lightning-strike-rings, feather-volley or boss-lunge-flight.
---
# Roblox VFX basics

## Style (from the reference boss clip, dark foggy forest)
Muted/desaturated world; only danger = saturated red (telegraphs) and hits = white/white-gold flashes. Player attacks: purple+white slashes. Hit feedback: small red splatter particles. Keep readable: one colour language per meaning.

## Architecture
- Server: owns timing, hitbox, damage, state. Never trusts client.
- Client: all visuals. Server fires one `RemoteEvent` (`VfxEvent:FireAllClients(name, params)`), params small (Vector3, CFrame, numbers). Client looks up `name` in a ModuleScript table of effect functions.
- Telegraph timing is server-authoritative: server sends `windup` seconds; damage resolves at `windup` after send. Client plays the same duration.
- Hit check at resolve time only (`workspace:GetPartBoundsInRadius(pos, r, overlapParams)` or distance on XZ). Use `OverlapParams` with `FilterType = Include` on characters.
- Cache RemoteEvent/effect templates; store templates in ReplicatedStorage/VfxTemplates, `:Clone()` per use.

## Building blocks (current APIs only)
- Part effects: `Anchored=true, CanCollide=false, CanQuery=false, CanTouch=false, CastShadow=false, Material=Neon`.
- Flat ground ring: Cylinder part (`Shape=Cylinder`, size `(0.2, d, d)`, rotated `CFrame * CFrame.Angles(0,0,math.rad(90))`) or a decal/`ImageLabel` on a `SurfaceGui` (Face=Top). Snap to ground with `workspace:Raycast(pos+Vector3.yAxis*20, Vector3.new(0,-60,0), rp)`; orient with hit Normal.
- Trails: `Trail` + 2 `Attachment`s. Lines: `Beam` (Attachment0/1, `FaceCamera=true`, `Width0/1`, `Transparency` NumberSequence).
- Bursts: `ParticleEmitter:Emit(n)` (`Enabled=false`), `Lifetime`, `Speed`, `SpreadAngle`, `Size` sequence shrinking to 0, `LightEmission=1`, `Rotation`/`RotSpeed`.
- Animate with `TweenService:Create(inst, TweenInfo.new(t, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {Size=..., Transparency=...})`; per-frame motion with `RunService.RenderStepped` (client) / `Heartbeat` (server). Prefer tweens; avoid `while wait()` loops (use `task.wait`, `task.delay`, `task.spawn`).
- Cleanup: `Debris:AddItem(inst, t)` or tween `.Completed:Once(function() inst:Destroy() end)`. Disconnect every RenderStepped connection.
- Screen shake / camera: client-only, small amplitude, <0.3s.
- Sounds: `SoundService`/`Sound.Parent = part`, `:Play()`; windup cue + impact cue.

## Perf rules
Pool or cap concurrent effects (~30 parts); `Emit` not continuous emitters; no per-frame instance creation; effects on client only (never replicate parts from server except hitbox-less when needed); skip VFX for far players (distance check).

## Checklist
[ ] visuals client-side, damage server-side [ ] windup given by server [ ] everything destroyed/disconnected [ ] CanQuery/CanCollide off [ ] test with 2 clients (Studio Test > Players 2)
