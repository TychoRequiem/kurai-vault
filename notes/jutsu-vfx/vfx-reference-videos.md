---
tags: [jutsu-vfx]
date: 2026-12-20
---
# VFX reference videos (owner-supplied, 2026-12-20)

Both are by YorusDevs. Used as inspiration only; we copy nothing.

## 1. "ASTRA 6.3 JUST SOLVED AAA SPECIAL EFFECTS" (youtube.com/watch?v=8SPHFJUQk1s, owner pointed at 2:25)
- 33 stylized effects made with GPT Astra 6.3 and Unreal Niagara.
- Core idea: make it look powerful **from behind the player**. The build order is a bright first burst of light, then a readable core, then layered secondary energy, then lingering dust, embers or mist that hangs in the air.
- Already added to Astra's Ball + Stream brief.

## 2. "Best AI method for VISUAL EFFECTS for roblox or any game" (youtube.com/watch?v=DKJsMwCeQRM)
Pipeline, from the chapters:
1. Set up Unreal Niagara.
2. Use a **real video as reference**.
3. Get an **anime look**.
4. The **black-and-white trick**.
5. **Bring it into Roblox.**
Also covered: waves and a sword swing, timing (5:57), and "what AI got wrong" (6:22).
- Method: build the effect in Unreal Niagara with AI help. Render it **frame by frame into flipbook sprite sheets**, then upload those to Roblox as ParticleEmitter/Beam flipbook textures.
- **Black-and-white trick:** export the textures in greyscale and colour them in Roblox through the emitter's `Color`. One texture set then covers all 5 elements, which means fewer uploads and less runtime memory.
- **What it needs from us:** Unreal Engine 5 (free but large) on this PC, plus **uploading new textures** to Roblox. That uploading needs the owner to lift the "existing assets only" rule.
- **Applies without Unreal:** the greyscale-and-tint approach for any textures we do add; the timing pass; using real footage as reference.
