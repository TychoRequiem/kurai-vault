STATUS: DONE

# Better jutsu effects, round 3 (2026-12-24)

Follows [[2026-12-24-vfx-method-research-2]]. Studio was not touched, nothing uploaded, nothing bought, no account made. **None of the new pictures has been in Roblox yet.**
Marks: **[D]** Roblox docs. **[S]** other source, link at the point. **[L]** local library. **[M]** run or looked at here. **[E]** my estimate.

## 1. What to change, most valuable first
1. **Make tails and wisps with the new fire simulation** (section 2). It gives long streaks and a torn, loose end by itself, the exact part that is still weak on the Fireball. Free, about 7 seconds per strip, run by script [M]. Picture: `tools/vfx/warp-fire/test/COMPARE.png` (left: burst; right: three tail frames, target below them).
2. **Keep the head and the burst from the target's own shader.** The simulated burst is good fire, but it rolls like a petrol explosion; the target is softer with upright tongues [M]. Use the simulated one for explosions in other jutsu.
3. **Soot blue against the sky:** the simulated tail goes to deep red and then to nothing, and holds on a bright blue backdrop without a dark layer [M]. Try the tail with much less soot, or none by day [E].
4. **Judge in pairs, never one picture alone.** A study of AI judges found "which of these two is closer" the most reliable form and scoring one picture alone the least; judges still miss errors in shape and place ([S](https://arxiv.org/html/2604.21523)). So: old and new next to the target, named points (outline, folds, gaps, end, colour), then the same again with left and right swapped. The owner stays the last judge.
5. **At most four rounds, and undo what did not help.** An agent system for Unreal effects (render, criticise, patch, compare with the last version) went from 3.3 to 4.4 out of 5 with 20 artists, in at most 4 rounds. Without undoing useless changes, errors piled up ([S](https://arxiv.org/html/2608.00629)).
6. **Consider the free `forge-vfx` emit module for other jutsu**, not for the Fireball (section 2). It plays particles, beams, meshes and lightning with delays from one call. It would sit next to our JutsuFX, so the main chat decides.
7. **Do not wait for scrolling textures on meshes.** Still no clean way (point 7). Spin or scale the mesh, or use Beams.

## 2. Tools obtained
### Warp fire simulation: ready to use
| | |
|---|---|
| What | `fire_sim.py`, written here, on NVIDIA Warp 1.20.1 (3D simulation on the graphics card) |
| Source, licence | [PyPI](https://pypi.org/project/warp-lang/), Apache-2.0 [M]; the pictures are our own |
| Folder, size | `C:\Users\matvo\Documents\Claude Game\tools\vfx\warp-fire\`, 439 MB with its own Python |
| Run | in that folder: `.\venv\Scripts\python.exe fire_sim.py tail out.png --size 512 --grid 1.25 --seed 7` or `fire_sim.py burst out.png` |
| Knobs | `--seed` other shape, `--cool` higher = shorter fire, `--swirl` higher = more torn, `--grid` finer detail |
| See it on dusk and day | `.\venv\Scripts\python.exe backdrop.py out.png` |
| Time | burst 2 to 3 s, large tail 6 to 7 s; about 9 s extra the first time [M] |
| Test pictures | `test\tail3_dusk.png`, `test\tail3_day.png`, `test\burst6_dusk.png`, `test\burst6_day.png`, `test\COMPARE.png` |
| Remove | delete the folder; nothing was installed elsewhere |

- Output: 16 frames, real alpha, rim colour carried outward. The tail strip is made to loop (its end fades into its start); I looked at the frames, not at it moving.
- **Tail cells are twice as high as wide, 8 across and 2 down, head at the top.** That fits our upright Beam pictures: cut one frame out, or slices of several frames. It does **not** fit a Roblox particle flipbook as it is; paste the frames into a square 4x4 sheet for that. Large tail sheet is 2048 x 1024: scale down before upload.
- Still wrong: in this seed one lump of the burst drifts to the right and is cut at the cell edge late on (try another seed). Colours are paler and flatter than the target, without its white-hot core.

### Files to read only, in `tools\vfx\read-only\` (not in Studio)
| What | Licence, size | What I found |
|---|---|---|
| `forge-vfx` 3.6.2, 22 Dec 2026, the emit module of VFX Forge ([npm](https://www.npmjs.com/package/@zilibobi/forge-vfx)) | VFX-DL 2.0: free in games, also commercial; code written by an AI assistant for our own Studio session is allowed; the licence notice must stay; not inside a plugin; not for training AI. 0.8 MB | `init()`, `emit(effect)`, `retime`, `recolor`, scale, seeds. Read: licence, first part of the README, parts of the type list. **The code itself is packed in an .rbxm and was NOT read.** Read it before it goes near the game |
| Effect Designer Suite source, 18 Aug 2026 ([GitHub](https://github.com/MiaGobble/Effect-Design-Suite)) | GPLv3: do not copy its code into our game without the owner knowing what that means. 2 MB | `PlayEffect` is a readable example of delay, count and duration as attributes. Its "almost 7,000" pictures are lists of asset ids by type; who owns each picture is not stated. Only partly read |
| Two `intelfy-vfx` fire samples | No licence for the effects found | 8x8 sheet, the fire is only about 25 pixels wide in a frame. Not usable for our look |

Remove: delete `tools\vfx\read-only`.

## 3. Waiting for the owner
| Tool | Better for | Price seen on the seller's page | Licence | Risk |
|---|---|---|---|---|
| **VFX Forge + Plus** ([zili.dev/forge](https://zili.dev/forge)) | An AI agent can work in it through MCP: effects, textures and meshes from nodes, timeline | Personal EUR 14.99 once (sale until 1 Jan, then 24.99) **plus** Plus at EUR 7.99 a month or 69.99 a year; agent access is only in Plus; 7-day trial | What we make is ours, commercial use allowed; full refund within 14 days ([terms](https://zili.dev/terms)) | Needs an account. Agent access is "early access". Closed code in Studio. Size and hardware not stated. One buyer called the setup hard |
| EmberGen ([pricing](https://jangafx.com/software/pricing)) | Live fire simulation with strip export | $300 first year, then $180 a year if wanted (under $1M revenue) | Not read | Made for clicking; I found no command line. **Not needed now** |

**My advice:** ask for neither before the Fireball is approved. If the owner wants one, VFX Forge, because an agent can drive it.

## 4. Ranking, corrected (replaces section 2 of round 2)
| # | Method | Look | Effort | Cost, risk | Status |
|---|---|---|---|---|---|
| 1 | Layers with pictures from the target's own shader | High | Medium | Free | Works in Studio (main chat) |
| **2 (new)** | **Own fire simulation on the graphics card** | High for tails, wisps, explosions | Low now it exists | Free, Apache-2.0 | Runs here [M], not in Roblox yet |
| 3 (was 2) | Blender meshes with painted textures | High for wind, water, stone, slashes | Medium to high | Free; no texture scrolling on mesh UVs | As round 2 |
| 4 | Fire simulation in Blender 5.3 | Good shapes, needs tuning | Medium | Free; 20 to 28 s to simulate 24 frames at 96, 1 s a frame to render [M] | Works without a window [M]; slower than row 2, no gain for us |
| 5 (was 3) | Learn from good effects | Medium to high | Low | Free. "Free" is not proof of rights [L]; read values, rebuild with our own pictures | Yes, in an empty place |
| 6 (was 7) | Studio plugin or emit module | Same as the art you put in | Low | Module free, VFX Forge paid | Module: files here. Plugin: owner |
| 7 (was 6) | EmberGen | High for bursts | Medium, by hand | $300 | Not needed |
| 8 | Ready packs | Mixed, rarely our style | Low | Licence differs per pack | Only with a written licence |
| 9 (was 5) | Whole effect in one flipbook | Medium | Medium | Rejected three times | Fallback |
| 10 (was 9) | AI picture or video into frames | Uneven | Medium | Credits, rights unclear | **Not looked up**, still [E] |

## 5. Findings per point
**1. Plugins and modules** (forum claims unless marked)
- VFX Forge and its module: sections 2 and 3. The old itch.io page no longer sells it.
- [Effect Designer Suite](https://devforum.roblox.com/t/effect-designer-suite-%E2%80%94-vfx-tooling-assets-and-more/4754553): free, v1.2.0 of 18 Aug 2026. Mostly by hand.
- [Sine VFX](https://devforum.roblox.com/t/plugin-sine-vfx-a-vfx-plugin-for-roblox-studio-and-library-with-14k-assets/4803771): "7 bucks" in the post, Aug 2026, 14,000 assets, can be called from code. Licence not stated.
- [Arc](https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133): free, autumn 2026, timeline that exports a script with `Start` and `Cancel`. By hand; the maker dropped the open-source plan.
- [Beziers](https://devforum.roblox.com/t/beziers-advanced-modular-vfx-plugin-10000-assets-add-ons/4180222): paid, price not in the post, can be called from code.

**2. Simulation**
- Blender: drive colour and see-through with the `flame` attribute through Emission + Absorption. The Principled Volume setup I tried came out grey [M].
- EmberGen's pricing page asks for a GTX 1060 or better (read through a search summary). Whether 4 GB is enough is not confirmed.
- [Fumaris](https://digitalproduction.com/2026/10/30/fumaris-blender-gpu-smoke-fire/) (Blender add-on on the graphics card): $39, Blender 5.2 or newer. No word on running without a window. Not needed next to row 2.
- Our simulation follows the known method: move, burn, cool, rise, swirl, keep volume ([S](https://andrewkchan.dev/posts/fire.html)).

**3. Packs and free models**
- Free Creator Store assets may be used in your own projects; restricted parts inside do not load without permission ([D](https://create.roblox.com/docs/production/creator-store)). The exact terms on *changing* a free model were not readable (help page refused).
- Reading values safely [L]: insert only in an empty scratch place, scripts disabled, read every script, note the numbers, delete the place. Never in the live game.
- `intelfy-vfx` 0.10.1: 6,100 effects, 5,000 also as flipbook. The code is MIT; for the effects no licence was found on the repository or the site. **Do not ship them.**

**4. Studio's own generators** (from the tool descriptions in the MCP, not run; no separate guide page read)
- `generate_mesh`: a textured solid object, 12 to 20,000 triangles. Useful for rocks, shards, debris [E]. Not for flames.
- `generate_texture`: new skin on an existing mesh, can keep our UVs. Nothing about transparency, so not for soft edges [E].
- `generate_material`: a surface for parts and terrain. Only for ground or stone [E].
- `generate_procedural_model`: built from simple parts with sliders. Clashes with the owner's rule against makeshift block models.
- None of them says it makes particle pictures, flipbooks or anything animated.

**5. AI agents that make effects**
- [ParticleGen](https://arxiv.org/html/2608.00629) (Aug 2026): plan the layers, fill the values, render, criticise, patch. No code link in the paper. Copy: plan first, one cause per fix, undo.
- [3AGameFactory-VFX](https://arxiv.org/html/2612.03822) (Dec 2026): an effect as a list of elements, each with role, timing, spawning, movement and look. The judge describes the frames **before** seeing the request, then ticks about 12 yes/no points. Frames of the *wrong* reference made results worse. [Code](https://github.com/OpenDCAI/GameFactory-3A) is Apache-2.0, for Unreal, Unity and Godot, not Roblox.
- Fitting values automatically to a reference clip: one search, nothing usable for games. Not worth building now [E].

**6. How Roblox effect artists work**
- No start-to-finish breakdown with values from a known anime or battleground artist found; mostly clips and questions.
- Best real write-up, [Stoic Bomb remake](https://devforum.roblox.com/t/stoic-bomb-vfx-recreation-and-personal-workflow-overview/3608056) (Apr 2025, 4 days of work): reference video first; one part holds all emitters, joined to the character with a Motor6D and animated like a limb; named animation events start each piece; each emitter carries its own `EmitCount`; moved later from server to clients.
- A freelance artist's page (search summary only) says: sketch, particles in Studio, own textures in After Effects, meshes in Blender, code steps through the frames.
- Layer order and timing [L, "starting points"]: build-up, hot frame (one to a few frames), body 0.2 to 0.4 s, sparks and debris 0.3 to 0.8 s, ground 0.3 to 0.7 s, haze 0.6 to 2 s. "When an effect starts to feel long, cut it hard."
- For us: start each layer from the cast animation's events, not from fixed waits.

**7. Moving textures on meshes**
- `MeshPart` and `SurfaceAppearance` list no offset or scroll property ([D](https://create.roblox.com/docs/reference/engine/classes/MeshPart), [D](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance)).
- `Texture` offsets can be animated ([D](https://create.roblox.com/docs/parts/textures-decals)), but users say its mapping cannot be controlled on curved meshes ([S](https://devforum.roblox.com/t/scrollable-textures-for-meshparts/2820890), 2024).
- `Decal` has `UVOffset` and `UVScale`; the docs do not say how they lie on a mesh, and a user reported glitches at a distance in April 2026 ([S](https://devforum.roblox.com/t/decal-uvoffset-uvscale-distance-issue/4583944)).
- What the community does: one texture per frame, swapped by code ([mesh flipbook pack](https://devforum.roblox.com/t/open-source-mesh-flipbook-pack/3635032), May 2025). Costs a full texture per frame, so few and small ones.
- Shifting UVs through EditableMesh works according to users, with a loop every frame. That breaks our speed rule.

## 6. Not confirmed
- How the simulated tail looks in Roblox, on a Beam and in motion.
- What is inside the `forge-vfx` code; size and hardware needs of VFX Forge; what its agent tools can do (docs need a login).
- EmberGen command line and licence text; Fumaris without a window; Beziers' price; Sine's licence; the exact Creator Store terms on changing free models.
- AI video into frames (row 10) was not researched.
- This helper stopped at its memory limit: Material Maker 1.8 (free texture tool, 105 MB) was only noticed, not tried.

## 7. Next step for the main chat
Take 2 or 3 frames from `test\tail3.png` (or a new seed), scale them down, use them for the three tail Beams, and compare with fire_v10 at the player's camera, by day and at dusk.
