# Better jutsu effects, round 2 (2026-12-24)

Follows [[2026-12-24-vfx-method-research]]. Studio was not touched, nothing uploaded, nothing installed. **None of this has run in Roblox yet.**
Marks: **[D]** Roblox docs or release notes, read today (pages dated 18 Dec 2026). **[S]** other source. **[L]** our local library (its author's own numbers). **[M]** measured or looked at here. **[E]** my estimate.
The owner widened the scope late: any method counts, not only ours. That part (section 2) is thinner than the rest, see "Not done".

## 1. What changed against round 1
**Confirmed**
- Layers instead of one picture: still my pick for the Fireball. Offline it now holds together (picture below), and head and tail can move apart in the world.
- Dark layer behind the bright one, small faint glow, normal blending by day. The library's reviews say the same [L].
- No custom shaders and no mesh particles. The fall 2026 roadmap names neither; its only particle item is 2D particles for the screen [S1].

**Corrected**
- **"Neck too narrow" was a scaling mistake, not a flaw in the method.** Round 1's strip picture is 1.35 ball widths high but was drawn at 0.95. In the target's own code the tail starts slightly wider (radius 1.56) than the ball (1.48) [M]. Drawn at 1.8 ball widths the ball-on-a-ribbon look is gone.
- **"The baked picture is the main reason v9 failed" is not proven.** Rough count of fire colours, target against v9: flight 23/26/51% against 26/30/44% (yellow/orange/red), burst 18/43/39% against 17/55/28% [M; the lit ground may count as red]. So v9's flight colours were close. Its *shapes* were wrong, and the burst has too little deep red.
- **Strips must be drawn standing up.** A Beam runs from the top of the picture to the bottom [S2, L]. Round 1's 1024 wide x 256 high strip would lie across the tail. Make it 256 wide x 1024 high.
- **Texture size:** engine version 699 lifted the size limit on flipbook layouts [D1]. A user still reported scaling down to 1024 in March 2026, no staff answer [S3]. Keep 1024 until tested.
- **Beam scrolling now known:** `TextureSpeed` = picture lengths per second, positive runs from Attachment0 to Attachment1. `Stretch` repeats `TextureLength` times over the whole beam [D2].

**New**
- `Decal` got `UVOffset`, `UVScale`, `Rotation` and an emissive mask in 2025-2026 [D1, D3]. But users report decals are *projected* onto a mesh side and do not follow its UVs [S4], so this is no sure way to scroll a texture round a tube.
- `FlipbookBlendFrames` (711), low-count emitters no longer slowed at low graphics quality (729), hidden beams and trails are skipped (737) [D1].
- Soft see-through edges on a mesh need `SurfaceAppearance.AlphaMode = Transparency` **and** `MeshPart.Transparency` of at least 0.02 [D4]. At 0 the edges come out hard.
- `EditableImage`: at most 1024, only one updated per frame on screen, switched off in published games until the owner allows it [D5]. Not for combat effects.
- `ForceField` material needs a MeshPart with UVs filling the square and a texture with a wide dark-to-light range [D6]. Users report a glowing rim and movement, but also changes in look between lighting modes [S5]. Try it for wind and water shells, not for fire.
- Bloom only touches colours above its `Threshold`, and counts for the whole scene [D7]. `Brightness` works only when `LightInfluence` is below 1 [D2]. Never tune scene bloom for one jutsu.

## 2. Methods ranked for the owner's glowing style [E unless marked]
| # | Method | Look | Effort | Cost / risk | Today? |
|---|---|---|---|---|---|
| **1** | **Layers with pictures rendered from the target's own shader (pick for Fireball)** | High | Medium | Free. Risk: beams look flat almost end-on | Yes |
| 2 | Blender meshes with painted streak textures | High for wind, water, stone, slashes; weak for soft fire | Medium to high | Free. Risk: flicker where see-through layers overlap [L] | Yes, except mesh import may need a hand |
| 3 | Learn from good effects: read the values of free models or of effects already in the game, rebuild in our style | Medium to high | Low | Free. Needs a licence check; free models can hold scripts, so read only | Yes, in Studio |
| 4 | Fire or smoke simulation in Blender, rendered to a flipbook | High for smoke and bursts | Medium | Free, slow on 4 GB | Yes, not tested |
| 5 | Whole effect in one flipbook (v7 to v9) | Medium | Medium | Rejected three times | Yes; only as fallback |
| 6 | EmberGen or similar live simulation tool | High for bursts | Low to medium | Paid, by hand, not drivable by us as far as I know | Owner |
| 7 | Studio VFX plugin (building, timing, emitting) | Same as the art you put in | Low | Paid or free; mainly saves a human time | Owner |
| 8 | Ready effect packs | Medium, rarely our style | Low | Licence; sameness with other games | Partly |
| 9 | AI picture or video turned into frames | Uneven, frames do not match up | Medium | Paid credits, rights unclear | Owner |

**Why number 1 for the Fireball:** the owner's target is our own render and its source code runs on this PC. No other method starts from the exact look he approved.
**For the other elements number 2 wins**, because their references (`north`, `jettelly`, `aquifye`) read as real shapes [M].

## 3. Why our earlier attempts look wrong next to the reference [M: looked at, side by side]
1. **Burst made of round lumps.** v9's burst is a cluster of balls with a dark edge each. The target is one body with upright tongues, see-through at the rim, that tears apart.
2. **Head wiped out by its own glow.** The yellow glow on top of the ball hides the folds; the target keeps orange folds inside the yellow.
3. **Tail short, solid and smooth.** The target's tail is long streaks with dark gaps between them, bending, with loose ends.
4. **Different stage.** Bright sky and brown field against dusk. The same fire looks weaker by day; the owner sees both.
5. **Three pictures fading into each other** (side, quarter, behind) can never bend or lag.
6. **Small and behind the caster's head** in the player's camera. In v8 the first half of the flight is hidden. Side close-ups did not show this.
7. **Changing three style targets** (flat cartoon, ink, glow) within days. The old `STYLE-NOTES.md` still says "cel-shaded, not soft", which contradicts the target. Mark it as old.

## 4. Fireball recipe
Offline test: `jutsufx/ink/research-2026-12-24/cmp3.jpg` (top day, middle dusk, bottom target), script `run3.py`.
**Better than round 1:** neck closed, no glow disc, almost no pink by day, all angles hold. **Still wrong:** the tail ends in a straight cut, is too even, and lacks the white-hot swirl right behind the head.

D = ball width as in the book (do not enlarge). All values [E] unless marked; colours [M] from the target in round 1.

**Pictures** (from a copy of `Pyre.py`, real alpha, rim colour carried outward)
| Name | Size | Content |
|---|---|---|
| `head` | 1024, 4x4 loop | Ball only, few big folds, 1.1 D inside the cell, empty margin |
| `tailA` | 256 wide x 1024 high, repeats in height | Long streaks with dark gaps |
| `tailB` | same | Other seed, fewer and brighter streaks |
| `lick` | 512, 2x2 | Four different torn flame tongues, for neck and tail end |
| `burst` | 1024, 4x4 once | The source's hit part, 0.04 to 0.72 s, no smoke. Upright tongues, no lumps |
| `smoke` | 512, one puff | Existing `f9smoke`; tint warm dark brown, not grey [L] |

**Flight, back to front**
| Layer | Object | Values |
|---|---|---|
| Soot | `Beam`, tailA | FaceCamera, 2.6 D long, width 1.2 to 1.5 D, colour (28,16,14), LightEmission 0, clear at the head, strongest at 35 to 70%, gone at the end |
| Tail A | `Beam`, tailA | FaceCamera, 2.3 D long, **width 1.8 D to 0.75 D**, starts in the ball's centre, LightEmission 0, Brightness 1.5, `Stretch`, TextureLength 0.6, TextureSpeed 1.0 away from the head |
| Tail B | `Beam`, tailB | 1.6 D long, **1.45 D to 0.4 D**, TextureSpeed 1.5, Brightness 1.8, ZOffset slightly in front |
| Licks | `ParticleEmitter`, lick | Not locked, so they really stay behind. 12 a second, life 0.25 to 0.4 s, size 0.7 D to 0.2 D, `VelocityParallel`, random still frame. Hides neck and straight tail end |
| Head | `ParticleEmitter`, head | 1 particle, LockedToPart on an Attachment, 24 fps (limit 30 [D8]), Brightness 1.5, LightEmission 0, LightInfluence 0 |
| Glow | `ParticleEmitter`, soft dot | **Behind** the head, not on it. 1.9 D wide, Transparency 0.78, LightEmission 1 |
| Sparks | `ParticleEmitter` | 1 per D flown, 0.08 to 0.12 studs |
| Lamp | `PointLight` | No shadows, (255,158,84), range 5 D, Brightness 2 by day and 0.7 after dark (v9's values) |

- Colour along the tail: `#fee18b` 0 > `#feba4f` 0.3 > `#d86342` 0.65 > `#7a2a22` 1. Transparency 0, 0 at 45%, 0.45 at 80%, 1 at the end. `Segments` 12 (at least one fewer than the colour points [D2]).
- Tail end follows 0.08 to 0.12 s late; `CurveSize0/1` about 0.3 D, turning slowly.
- **Almost end-on** a beam gets very short. Good from straight behind, where the target shows only a ball; check it at about 20 degrees.
- Beams show a solid bar until the picture is loaded [D2]: preload first.
- Remember our own finding: an emitter's `Size` is half the width drawn.

**Timing** (flash, peak and fade read from the target [M], the rest [E])
| Seconds | What |
|---|---|
| Cast time | Ball grows at the mouth from 0.1 to 0.6 D, lamp rises with it |
| 0 to 0.16 of flight | Swells to full size, tail grows out |
| Hit, 0 to 0.05 | Ball stays. Short flash one frame **after** contact, smaller than the burst [L] |
| 0 to 0.2 | Tail runs into the ball, burst swells to at most 2.2 D, fast first, then slowing |
| 0.2 to 0.7 | Tears open, yellow > orange > deep red. Never empty before 0.5 s |
| 0.4 to 1.3 | One wisp of smoke. No floor mark, no ring |

## 5. Short recipes for the others [E, layer ideas from L]
- **Lightning (yellow, owner's rule):** 2 to 3 jagged Beams of 6 to 9 pieces, white core 0.15 to 0.3 studs, amber copy behind 3x as wide. New shape every 0.05 s, gone within 0.2 s. Star burst at the hit (one 0.1 s picture), 4 to 6 thin arcs, short lamp. Keep beam Brightness low: bloom turns thin bright lines into bars [L].
- **Wind:** Blender mesh: one or two twisted ribbons, streaks along the flow, pale mint, white only in the middle, see-through rim. Spin the mesh 1 to 2 turns a second, let two ribbons turn at different speeds. Instead of a dark layer: a little ground dust [L]. 0.5 to 0.9 s.
- **Water:** curved mesh body in deep blue to teal, foam as a second mesh or strip on the edge, LightEmission 0 so it looks solid [L]. Grow 0.15 s, hold, collapse with 10 to 15 drops that fall.
- **Stone:** as Earth Wall. Real rock meshes, up in 0.1 to 0.15 s with a small overshoot, hold, sink or crumble. 2 to 4 dust puffs, 5 to 8 chips. No glow.
- **All:** each element has its own movement: fire rises, stone falls, water arcs, wind spirals, lightning jumps [L]. Quick build-up, hard peak, slow fade; let parts end at different times [S6].

## 6. How to make and check it
1. **Pictures:** fire from the shader with moderngl; streaks, noise and masks in numpy; meshes in Blender, view transform Standard, Roblox colours converted to linear first [L].
2. **Arrow test once in Studio:** a picture with an arrow and numbers on a Beam and on a mesh. Settles direction, mirroring and scrolling in one go.
3. **Offline scene** (`run3.py`): side, quarter, behind, by day and dusk, target frame below. Fix here first.
4. **Match it to Roblox once:** put one known layer in Studio, screenshot it, adjust the script's brightness until both agree [L]. Until then its colours are only a guess.
5. **Studio at 1920 wide:** the player's camera first, side view second. A strip of frames every 0.1 s under the target's strip.
6. **Seeing motion:** Studio records about 6 frames a second here (own note), so run the effect about 4.6x slower and speed the clip up. Read strips of 8 to 12 frames, never one still.
7. **Judge with fixed questions:** same outline at thumbnail size? folds visible in the head? gaps in the tail? fire in every frame until 0.5 s? disc, bar or square visible? Let a fresh helper compare without knowing which attempt it is.
8. Give the owner one clip. No other jutsu before the yes.

## 7. Limits per cast on a modest PC [E, unless marked]
| | Fireball | Any jutsu, at most |
|---|---|---|
| Particles alive | 25 to 40 | 80 |
| Emitters | 5 | 8 |
| Beams / trails | 3 | 6 (lightning 10) |
| Meshes | 0 | 6 |
| Lamps | 1, no shadows | 1 |
| Big see-through layers over each other | 4 | 5 |
| Screen covered at the player's camera | under 15% | 35% [L] |
| New textures | 3 of 1024 or smaller | 3 |

- Known limits: 400 particles a second per emitter, 30 fps loops, 20 s life [D8]. `OneShot` ignores the 30 limit, it spreads its frames over the life [D9].
- A 1024 picture takes four times the memory of a 512 one [D10]. Uncompressed 1024 is 4 MB; what Roblox really keeps is unknown.
- Cost comes from see-through area times layers, not from the number of particles [D8, D10]. One huge puff near the camera is worse than 50 sparks.
- Setting emitter properties every frame is expensive [L]. v9 does this while flying; move the attachments instead and leave the emitters alone.
- Others' casts: half the particles, no sparks beyond 160 studs [L]. Check with `Stats` render breakdown (particles, see-through) [D1].

## 8. Tools to ask the owner for
**None is needed for the Fireball.** Try the recipe first. Price, size and licence were NOT looked up (the 280k lock stopped the search); check them before asking for a yes.
| Tool | What it could do better | Source | Cost, size | Risk |
|---|---|---|---|---|
| VFX Forge (Studio plugin) | Previews and emits whole effects; its page lists mesh effects and picture strips on meshes | [itch.io](https://zilibobi.itch.io/vfx-forge) (search summary only) | Paid; price and size not checked | Third-party code in Studio; may be made for clicking by hand, not for an agent |
| EmberGen (live fire and smoke simulation) | Natural bursts and smoke as picture strips | JangaFX | Not checked | May be too heavy for 4 GB; unknown if an agent can drive it |

- Importing meshes with File > Import 3D may need a hand, if our own route fails.

## 9. Not done, not verified
- Nothing ran in Roblox. Beam direction rests on a forum answer and a library note; the docs do not say it.
- Decals on meshes, ForceField look, sheets above 1024: test in Studio.
- **Next helper, start here (fresh chat):** section 2, rows 3, 4 and 6 to 9, were ranked from general knowledge. Still to look up: prices and licences, VFX plugins and emit modules, effect packs (also the local `intelfy-vfx` skill), Studio's own generators in the MCP, AI-agent projects that make or judge effects, reading values from good free models, how professional Roblox VFX artists work from start to finish.
- No reliable step-by-step from a known anime-Roblox VFX artist found; most show clips, not values.
- The colour count is rough, and my picture test imitates Roblox by eye.

## Sources
[D1] [Release notes 676 to 750](https://create.roblox.com/docs/release-notes/release-notes-699) · [D2] [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam) · [D3] [Decal](https://create.roblox.com/docs/reference/engine/classes/Decal) · [D4] [SurfaceAppearance guide](https://create.roblox.com/docs/art/modeling/surface-appearance) · [D5] [EditableImage](https://create.roblox.com/docs/reference/engine/classes/EditableImage) · [D6] [Material](https://create.roblox.com/docs/reference/engine/enums/Material) · [D7] [BloomEffect](https://create.roblox.com/docs/reference/engine/classes/BloomEffect) · [D8] [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters) · [D9] [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) · [D10] [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
[S1] [Roadmap fall 2026](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208) · [S2] [Beam texture sideways](https://devforum.roblox.com/t/can-you-rotate-a-beam/147314) (search summary only) · [S3] [Particle resolution](https://devforum.roblox.com/t/allow-us-to-use-any-resolution-texture-on-particleemitters/4468250) · [S4] [Decals and mesh UVs](https://devforum.roblox.com/t/allow-decalstextures-to-read-meshpart-uv-maps/1978587) (summary only) · [S5] [ForceField texture](https://devforum.roblox.com/t/documentation-regarding-the-new-force-field-material/280851), [lighting change](https://devforum.roblox.com/t/forcefield-material-no-longer-has-outline-effect/3850375) (summaries only) · [S6] [Timing in VFX](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx)
Also read: [UE5 fireball in layers](https://80.lv/articles/how-to-design-and-animate-a-fireball-vfx-in-unreal-engine-5) (core, two shells, flame emitter that forms the tail, two kinds of sparks), [explosion phases](https://80.lv/articles/creating-league-of-legends-inspired-explosion-vfx-with-ue5), [stylised explosion critique](https://realtimevfx.com/t/stylized-ue4-explosion/4557), [mesh flipbooks](https://devforum.roblox.com/t/open-source-mesh-flipbook-pack/3635032).
[L] `.lihfolk`, folder 07: Projectile VFX, VFX Readability and Value, Elemental VFX Kits, Beams and Trails, VFX Performance Budgets, VFX Previews in Blender; folder 45: Mesh VFX Packs.
