# Best way for Claude to make jutsu effects like the owner's references (2026-12-24)

Research only. Nothing built in Studio, nothing uploaded. Stopped early (main chat closing), see "Still open".
Marks: **[M]** measured or looked at here, **[S]** from a source with link, **[J]** my judgement.

## Recommendation
**Build each jutsu from 4 to 6 simple layers that each do one job, instead of one picture that contains everything.**
One clear main shape + a tail/ribbon that really lies in the world + a glow + a dark backing + one light. **[J]**
- **Fire:** smooth round flame head (small looped flipbook), tail = 2 scrolling flame strips (`Beam`), 1 dark soot strip behind.
- **Water, wind:** real meshes from Blender with a streaky texture, plus few splashes. **Lightning:** jagged Beams + star burst. **Earth:** as Earth Wall.
- **Fallback:** v9's way (whole fireball in one flipbook), but rendered from the target's own source, with the layers under "Always".
- Make the still picture right offline first, next to the target. Only then go into Studio.

It is the best direction I tested, **not yet a finished look**: see "Offline test".

## Found: the target is our own render [M]
`vfx-textures/reference/owner-clips/fireball-TARGET.mp4` is byte for byte `Documents\Codex\2026-12-20\make-vfx-for-jutsu\Pyre.mp4` (same MD5).
Its full source is `Pyre.py` in that folder (GPU shader through moderngl in `.renderlibs`, works on this PC). So colours, shapes and timing can be read
from the code and rendered again; no guessing. The brief's "never copy its pixels" is not needed for this clip. `PyreFinal.py` is a variant.

## What the references look like [M: looked at]
| Style | Seen in | What makes it |
|---|---|---|
| **Main target: glowing fire** | fireball-TARGET | One round head with few big folds, near-white yellow middle, soft red rim, no outline. Tail = long streaks along the flight that tear off. Dark soot behind. Red light on the ground. Tiny sparks. |
| Roblox fire | SourceFedd, Zxqm | Burnt-out yellow body, orange-red torn edge, dark scene, strong bloom. SourceFedd's ball has thin flame lines round a solid head |
| Wind / water | north, jettelly, jay_rblxx | One twisted shape with streaks, white-hot in the middle, colour at the rim; reads as mesh, few sparkles |
| Lightning | Sevymas, bent, Tuana | White core, coloured rim, star-shaped burst, thin arcs |
| Earth | aquifye | Real rocks + glowing dust |
| Flat cartoon | owner-picks 2, magnific | 3 to 4 hard tones, small star > ball > hollow ring > gone |

The glowing clips and the flat cartoon pictures contradict each other. The owner's last word (24 Dec 06:24) is the glowing target: drop hard bands and outlines.
All glowing references play in a **dark** scene.

## Why the earlier Fireballs failed
1. **Everything baked in one picture.** v7 to v9 show one billboard with head + tail + smoke; three views (side, quarter, behind) fade into each other. It reads as a sticker, and the tail can't lag or bend. [M: read in InkFire.luau; J: that this is the main cause]
2. **Light limited to picture white.** Body has `LightEmission` 0 and 8-bit colours, so the middle becomes flat yellow instead of glowing. v8 has no glow at all; v9 adds two weak glow sprites. [M/J]
3. **Judged in bright day on a bare brown field**, while the target is dusk. Added light vanishes against a pale sky. [M: seen in v8/v9 clips, and in the test below]
4. **v9 used a rewritten shader**, not the target's: head flat, burst like popcorn blobs, tail short and thin, few sparks. [M]
5. **Tiny in the player's own camera** and partly behind the head; the side close-ups hid that. [M]
6. **Not the cause:** 256 versus 512 pixels per frame. At about 620 px on screen I saw practically no difference. "Pixelated" more likely came from noise in the picture and hard edges. [M for the test, J for the conclusion]

Why Earth Wall worked [J]: real shapes in the world, lit by the game, right from every side, one simple movement, soft dust only as support.

## Offline test done here [M]
Own small script with the target's shader, put on a day and a dusk background, next to target frames. It imitates Roblox, it is not Roblox.
- **26 detailed fire puffs left behind in a row:** bad. A noisy sausage without head or tail. Do not build fire from many puffs.
- **Whole picture in one cell (256 and 512):** fire itself fine, but flat, no glow.
- **Round head + 2 scrolling strips + soot strip + glow + ground light:** closest. Colours and the view from behind come near the target; all angles work without switching pictures.
  Still wrong: the head sits on the tail like a ball on a ribbon (neck too narrow), tail too thin and too tidy, big glow disc too visible, and by day the tail turns pink where light is added.
- Files, may be cleaned up at any time: `C:\Users\matvo\AppData\Local\Temp\claude\s\720463893295\scratchpad\sim\sim2.py` and
  `C:\Users\matvo\AppData\Local\Temp\claude\s\720463893295\scratchpad\sim\cmp2.jpg`. The changes needed to rebuild it are in the recipe.

## Four methods compared [J unless marked]
| Method | Close to target | Claude can make and check it | Cost in game | Work per jutsu |
|---|---|---|---|---|
| **1. Layers: head sprite + Beams + glow + light (pick)** | Good, best in test | Yes: each layer is one still picture, angles need no extra art | About 3 Beams, 3 to 4 emitters, 1 light | Medium, later less (strips reused) |
| 2. Whole effect in one flipbook (fallback) | Good in a still, weak in motion | Yes, but needs 3 views | Lowest | Medium; tried in v7 to v9 |
| 3. Mesh shells with moving texture | Weak for soft fire, good for water/wind | Yes (Blender), Earth Wall proves it | Low to medium | High first time |
| 4. Ready effects (Intelfy library) | Weak: "Fire Cast Orb" (4901) is thin glowing lines round a ball [M: poster only] | Only choosing | Not checked | Low, but not the look |

EmberGen, EditableImage and Highlight outlines: not researched far enough to judge; not needed for this recipe.

## Fireball recipe (first test)
**Size:** keep v9's ball size from the book; do not make it bigger. D = width of the ball.

**Colours read from the target** (middle to rim) [M]: `#feeea6` > `#fee18b` > `#fdd663` > `#feba4f` > `#f68e44` > `#d86342` > `#a1413d`.
The darkest ones also contain some background and ground light. Only about 1% of the fire is near-white: glow comes from the soft rim and the light around it, not from a big white spot.

**Pictures** (render with a copy of `Pyre.py`'s volume shader; Blender isn't needed for fire):
1. `head`, 1024 x 1024, 4x4, 16 frames, closed loop. Flight branch without tail and smoke: `tail=0`, ball = `1.62-length(p)+.50*n`, noise 4 steps instead of 6 (big folds). About 1.1 to 1.2 D inside the cell, empty margin round it.
2. `strip`, 1024 x 256, repeats along its length. Same branch with fixed `tail=2.6`, no ball part, noise stretched along the flight (`p*vec3(.42,1.35,1.35)`); cross-fade the last quarter into the first. Make the outline more ragged than in my test.
3. `burst`, 1024 x 1024, 4x4, from the `hit==1` branch, time 0.04 to 0.72, smoke left out.
4. `smoke`, one soft puff. Existing `f9smoke` and `f9glow` can be reused.
Take the background out properly (real alpha) and carry the rim colour outward, or dark edges appear; `fire_v9.py` (`straight`, `sheet`) already does this. Its colour correction `grade_inv.npy` only fits Brightness 1.5, LightEmission 0, LightInfluence 0.

**Layers in flight, back to front** (start values, tune by eye) [J]:
| Layer | Roblox object | Start values |
|---|---|---|
| Soot | `Beam`, `strip`, colour near black | LightEmission 0, 3.2 D long, starts at 0, strongest at 70% of the length, then 0 |
| Tail A | `Beam`, `strip`, FaceCamera | 2.6 D long, width 1.0 D at the head to 0.55 D, slow scroll, LightEmission 0 by day and at most 0.1 at dusk |
| Tail B | `Beam`, `strip` mirrored | 1.8 D long, 0.8 D to 0.25 D, about 1.5x faster scroll, a bit brighter |
| Neck | 2 to 3 torn flame particles overlapping head and tail | This fixes the "ball on a ribbon" fault |
| Head | `ParticleEmitter`, 1 particle, LockedToPart, `head` | 24 fps, loop, Brightness 1.5, LightInfluence 0, blend frames on |
| Glow | 1 emitter, soft round picture, LightEmission 1 | about 2 D wide and faint; no visible disc |
| Sparks | 1 emitter | 1 per ball length flown, tiny |
| Lamp | `PointLight`, no shadows, warm orange | weaker after dark, as v9's `lamp()` does |

Tail colours along the length: yellow > orange (40%) > red (75%) > dark red. The far end of the tail follows a little late, so it bends in turns.
It can use the one step callback v9 already has per projectile (`Kit.flight`); no extra loop per player.

**Timing.** Target [M]: flash under 0.1 s, burst largest at about 0.2 s after the hit, half gone at 0.4 s, flames gone at 0.6 to 0.7 s, smoke until about 1.3 s. For the game [J]:
| Part | Seconds | What happens |
|---|---|---|
| Charge | existing cast time | Head grows from 0.1 to 0.6 D at the mouth, lamp rises with it |
| Flight | existing speed | Reaches full size in the first 0.16 s |
| Hit | 0 to 0.08 | Short warm flash of the lamp and glow, no screen flash |
| Hit | 0 to 0.25 | Ball stays where it hit; both tails run into it and shorten |
| Burst | 0 to 0.2 | Swells out of the ball to at most 2.2 D. Source goes to about 2.6 times the ball; the owner wants smaller |
| Burn out | 0.2 to 0.75 | Tears open, yellow > orange > red |
| Smoke | 0.4 to 1.3 | One thin wisp. No floor mark, no ring |

Keep from v9: the ball staying at the hit, fading by clock with `FX.run` (Roblox plays strips too slowly below about 16 fps, measured earlier by the fire agent), and one ball per cast.

## Always, for every jutsu [J]
- Something dark behind something bright; otherwise it disappears by day.
- By day use normal blending for the shape and added light only for the small glow.
- Few big folds or streaks, no fine noise. One main shape, one tail, one hit.
- Mesh jutsu in Blender: one low-poly shape with UVs along the flow, streak texture greyscale, export, swap or scale 3 to 5 stages instead of a loop per frame.

## Check loop (Claude can't see motion directly)
1. **Offline still:** side, quarter, behind, on day and dusk, with a target frame beside each. Fix it here until it passes.
2. **Studio, frozen or slowed:** same three angles, same crop, on a dark and a bright background.
3. **Player camera:** the owner's normal distance, at 1920 wide. This picture counts most.
4. **Real cast on a dummy:** frames every 0.1 s from charge to smoke, under the target's frames.
5. Show the owner one clip and one comparison picture. No other jutsu until the yes.

**Pass only if all are true:**
- [ ] Head and tail read as one body, also in the quarter view; no straight cut-off edges.
- [ ] Colour steps present from pale yellow to dark red rim; near-white is at most about 5% of the fire.
- [ ] No visible glow disc, no pink by day, no grey square round a picture.
- [ ] From behind it is a clear round ball, not hidden by the caster.
- [ ] After the hit there is fire in every frame until at least 0.5 s; nothing vanishes between two frames.
- [ ] No mark on the floor; no more than about 40 particles alive per cast; everything removed after 2 s.
- [ ] At thumbnail size, side by side, the same shape is recognisable as in the target.

## Checked in sources [S]
- Flipbook speed is at most 30 frames a second; one emitter gives at most 400 particles a second; large see-through particles cost most through overlap. [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
- LightEmission 0 = normal blending, 1 = added light; Brightness works when LightInfluence is 0; custom grids exist (`FlipbookSizeX/Y`), and the sheet size must divide exactly by the grid. [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- Custom grids: 1 to 64 per side, announced October 2025 as client beta. [Announcement](https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128)
- One developer reports (March 2026) that flipbooks are still scaled down to 1024 x 1024; no staff answer. Plan for 1024. [Thread](https://devforum.roblox.com/t/allow-us-to-use-any-resolution-texture-on-particleemitters/4468250)
- `SurfaceAppearance` has EmissiveStrength and EmissiveTint; the page shows no property to scroll the texture. [SurfaceAppearance](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance)
- Emissive masks are live in published games; the spring 2026 roadmap names no custom shaders or mesh particles. [Roadmap](https://devforum.roblox.com/t/creator-roadmap-2026-spring-update/4625473)

## Still open
- **The recipe has never run in Roblox.** All start values are guesses until the first Studio test.
- Beam details (which way the picture lies, how scrolling and Brightness behave, how it looks seen almost end-on) were not checked in the docs. Test first with a numbered picture.
- Bloom values: not looked up, and main's own settings not read.
- Whether sheets above 1024 stay sharp, and whether custom grids work for all players.
- How well-known anime Roblox games build theirs: found no reliable breakdown. What I say about the reference clips is from looking, not from their makers.
- Real cost per cast is not measured.
- Water, wind and lightning advice is judgement; only fire was tested.

Comparison picture and scripts kept in `jutsufx/ink/research-2026-12-24/` (cmp2.jpg, sim.py, sim2.py).
