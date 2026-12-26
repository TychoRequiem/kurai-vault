# How to make proper stylised effects (26 December 2026)

For the owner and SmexyWaffles. Research only: nothing in the game was changed. Second pass on the same day: water, wind, hits, seals and one look for all elements are now measured. It builds on the three notes `vault-inbox/2026-12-24-vfx-method-research*.md` and does not repeat them.

Where a claim comes from: **[1]** and so on = source, listed in `stylised-vfx-sources.md`. **[L]** = our local library. **[D]** = Roblox documentation. **[M]** = measured or looked at here. **[E]** = own reasoning, not proven.

## The short version

### The ten rules
1. **Tempo and belief beat beauty.** The makers of the Naruto Storm games judge an effect first on its rhythm (start, change, end, with pauses) and on whether it convinces. Fine textures come last [1].
2. **One main shape.** Each effect has a main part, a second part, and small extras. If the extras are gone it must still work [2, 3].
3. **Few tones.** 2 to 3 tones in the main shape, 4 at most, close to each other in colour, plus a little of one bright colour. Example from the same studio: 60 to 70% yellow, 20 to 30% orange, a little dark [2, 3]. Their fire in Storm 4: one orange covers 74% [M].
4. **Hard where the eye must stop, soft everywhere else.** About 30% hard edges and 70% soft ones, counted in parts [4, 5].
5. **Light in one place.** The brightest spot is the source or the point of contact. After-waves are darker [5]. No large areas of pure white or black; Riot avoids both altogether [6].
6. **Quick to the peak, slow out.** The peak comes in the first quarter of the life [7]. Never everything at once: parts start and stop one after the other [2].
7. **Draw in steps, move smoothly.** New drawing 8 to 15 times a second; the flight itself stays smooth [8, 9]. Water too: 12 [M]. Only wind is drawn 24 times a second [M].
8. **Things die by tearing open, not by turning see-through** [10, 11, 41, 42]. Exception: wind, which is see-through from the start and gone in a third of a second [M].
9. **Say where, which way and when.** Something on the ground under it, something stretched along the movement, a sign before the hit [5].
10. **The ground shows the power.** A small jutsu feels strong when the ground breaks and smoke rises [12].

### Our jutsu, honestly
Strong: the solid water shapes, Thunderbolt's shape and timing, the colours of the Fireball. Weak: in Leaf the fire is the only blurry thing in a crisp painted street; the big water pieces have the same fine streaks everywhere; every element is made of a different kind of material; the hits have no shared "punch". Details in chapter 8.

### The three improvements that would give most
1. **One drawing rule for all elements** (next chapter): clear outline, large calm areas, 3 to 4 tones, soft only inside and around it. "A bit of both" is possible: row 3 of both pictures.
2. **Better endings:** as long as now, because the owner does not want fire that burns out too quickly, but opening up after 0.3 s: holes, torn pieces, dark scraps. No large see-through blob.
3. **One shared hit for all jutsu:** contact flash, a very short stop, a clear shape, debris along the blow, dust in the colour of the ground. Stronger rank, more of it.

![Same fire, three ways](stylised-vfx-example.jpg)
![Same water, three ways](stylised-water-example.jpg)
*Own tests, offline [M]. Row 1: what we have (fire simulation, present water picture). Row 2: drawn. Row 3: a bit of both. Scripts: `stylised-vfx-example.py`, `stylised-water-example.py`. The shapes in the water picture are plain test shapes and row 1 is our own render, not the game.*

---

## One look for all elements

**Who does this well**
| Example | What makes all elements one family |
|---|---|
| **Spellbreak** (fire, ice, lightning, wind, stone, poison) | One toon shader for everything; drawings change 12 to 15 times a second in a game at 60; everything ends by erosion, never by fading [41]. Each element keeps **its own shapes and its own colours** in every spell; a fire tornado has the shape of wind and the colours of fire. No blue fire: it would need explaining [43] |
| **Sparkball** (public style guide, anime look) | At most a **two-tone gradient plus one "pop" colour** in a small amount; the gradient pushed together until it almost has steps; big shapes with a crisp edge; realistic smoke and fire pictures are the example of what not to do; no straight-line curves; no fading where it can be avoided [42] |
| **Avatar** (series) | Same recipe everywhere: soft light inside, hard patches on top, one pale tone at the edge. Water measured, fire, smoke and air only looked at [M] |
| **Temtem** | Fixed colours and shapes per element hold more than 350 moves together [44, summary] |

So: what is the **same** is edge, number of tones, drawing speed, ending and hit. What **differs** is outline shape, colour, weight and movement. We have it the other way round now: every element has its own edge and material. [E]

### Rule sheet
**The same for all five**
1. **Edge:** crisp. The step from effect to background takes at most 1% of the height of the effect. Measured: Storm, Hi-Fi Rush, Genshin, Zelda 0.4 to 1.3%; our Fireball 2.7% [M].
2. **Outline:** a rim in the darkest tone of the element, 1 to 3% of the height, broken here and there; never black, never the same thickness all round. Not on wind. Demon Slayer has such a line, Storm and Avatar do without; I choose it because our streets are busy. Try both once. [E]
3. **Four tones:** rim, body, light, core. Body covers 50 to 70%, light 20 to 30%, rim about 10%, core under 10%. Foam counts as core and may be 15 to 30%. [M, E]
4. **Inside:** soft light over large areas, on top of it 3 to 6 patches with a hard edge that follow the movement. At least half of the surface has no detail. [M]
5. **Drawing speed:** 12 a second, first two drawings 24. Wind always 24. Flight smooth.
6. **Tempo:** full within a quarter of the life; the end takes at least twice as long as the start.
7. **End:** tears open along the movement, pieces get smaller, last scraps in the rim tone. Wind: gets thinner and fades.
8. **Glow** only behind the shape, one soft spot, gone before the shape tears.
9. **Hit:** the shared one of chapter 5, star in the core tone of the element.
10. **Ground:** always something, gone within 2 s after the effect.

**Different per element**
| | Fire | Water | Wind | Earth | Lightning |
|---|---|---|---|---|---|
| **Rim** | `#5c141a` | `#10304a` | `#6f8a90`, only as shade | `#2f2822` | `#0826be` |
| **Body** | `#e24e1c` | `#2e7492` | `#b4c8cc`, half see-through | `#6b5a49` | `#1458ff` |
| **Light** | `#ffa02e` | `#8ec6d2` | `#dbe7e8` | `#a48f73` | `#6ea5ff` |
| **Core** | `#ffe896` | foam `#eef6f7`, its shade `#a8cedc` | `#f6faf8` | `#d9c7a4`, lit edges only | `#e2f1ff` |
| **Outline shape** | tongues, points upwards, hooks | arcs, round lobes, drops | crescents, long thin ends | large flat faces, corners | long straight pieces, sudden bends |
| **Weight** | rises | hangs, then falls | none | drops hard | none, jumps |
| **Full size / gone** (s) | 0.12 / 0.9 | 0.2 / 0.9 (large 1.3) | 0.06 / 0.35 | 0.1 / 1.2 with dust | 0.03 / 0.5 |
| **On the ground** | black scorch, orange light | wet ring, flat foam strings | swirl of leaves and dust | crack, raised rim | thin burnt branches |

- Fire is the ramp of our test, lightning is the blue of the approved Thunderbolt. Water, wind and earth are my choice [E]; muted, next to the navy, grey-green and linen of the villages.
- **Checked against the Leaf street [M]:** the lightness runs through the same steps in every element (about 18, 45, 70, 95 out of 100), wind has no dark step. Fire, water, wind and lightning hardly occur in the street. **Earth does: a third to almost half of the street has its rim, body and light tones.** Stone therefore has to stand out by its shadow, lit edges and pale dust, not by colour. Only Leaf was checked.
- Two elements mixed: shape of one, colours of the other [43].
- **Quick test:** all five next to each other, in grey, 64 pixels high. You must be able to tell them apart by outline alone, and still think one hand drew them.

---

## 1. Principles

### Shape
- **Work from the outline.** Anime effects are flat, so the outline has to do the work; it must change a lot between drawings, not only grow [8]. Test: fill the effect with black. Still recognisable? [E]
- **Mix large, middle and small.** An effect with equal lumps looks like popcorn. Hashimoto (Steamboy, Evangelion) swaps large and small pieces from drawing to drawing; if one frame has a large piece, he puts fewer others in it [8].
- **Build forms from S, C and hook.** S for the sweep, C to bite pieces out, hooks for the points [13].
- **Rest areas.** Detail on the rim and near the focus, calm in the middle. Riot asks for painted textures with little detail and warns against photo textures [6].
- **Sharp means danger, round means soft.** Stronger spells are larger, brighter, sharper [14].

### Three ranks in one effect
| Rank | Job | Edge | Brightness | How many | First to go on a slow PC |
|---|---|---|---|---|---|
| Main | what is it, where does it hit | hard | highest | 1 | never |
| Second | size, direction | half | middle | 1 to 2 | last |
| Extras | life, material | small and sharp, or soft | low, short sparkle | a few | first |

The table joins [2], [5] and [6]. Riot's version of the same: main parts have strong contrast, clear outline and strong movement; secondary parts are smaller, vaguer, calmer [6].

### Light and dark
- Look at every effect in grey. If main shape and background melt together, colour will not save it. [E]
- Three steps in every frame: thin bright core, coloured body, dark but **coloured** rim (deep red, navy), never grey [L].
- Everything equally bright = nothing to look at. Cygames lowered the after-waves of an ice wave and kept only its front edge bright; at once it had a direction [5].
- Too bright close to the camera tires people. Cygames dims effects by distance to the camera instead of fading them out, because fading spoiled the look [4, 5].

### Colour
- One main colour, neighbours next to it, one small accent. If you use the opposite colour, make it dull or tiny [6, 7].
- Shift the colour, not only the brightness: fire goes pale yellow > orange > red > dark wine red. In one League-like explosion the darkest parts were pushed towards blue, against the yellow [15].
- Shift over time too: a layer that starts yellow and ends dark red dies more believably than one that fades. [E]

### Fit with the world
- Decide whether effects lean towards the background or the characters, because those are often drawn differently [10]. Ours: painted texture, crisp edges, saturated roofs [M]. So: painted shapes with crisp edges. [E]
- "The best effects are made on the worst backgrounds" [10]: test on busy, bright, red Leaf, not on empty soil.
- Effects are information for the player: what happened, where, how far, how long, when [5].

### How known games look, measured
From official trailers and store pictures [M, S2]. "Edge" = width of the step from effect to background, in % of the height of the effect. Colours grouped by computer into five; pictures are compressed, so take them as rough.
| Picture | Share of the screen | Edge | Tones (share of the effect) | What you see |
|---|---|---|---|---|
| Storm 4, fire | 35% at the peak | 0.8% | `#e07f25` 74, `#d8562d` 14, yellow 9 | almost flat, one darker patch, no line around it; the whole scene turns orange |
| Storm Connections, water wall | 38%, later 23% | 0.4% | `#c4e3f6` 43, `#e8f6fb` 31, `#a6c5d8` 16, `#749eb3` 7 | broad pale streams, grainy white spray at the foot, dark pool under it |
| Storm Connections, blow | 3% | 1.3% | white 88, pale yellow 6 | uneven star, a second one in yellow behind it, a few thin rays |
| Hi-Fi Rush, blow | 5%, ring 4% | 0.4 to 0.7% | yellow, orange, red, 3% turquoise | spiky ball with printed dots, broken white ring |
| Genshin, fire creature | about 13% | 0.9% | five from `#fbca7a` to `#e23918`, evenly | most detail of all, but the outline stays crisp |
| Zelda (Tears of the Kingdom), flash | 5% | 0.9% | five turquoise tones | flat spikes, broken ring in brush style, small soft glow |
| **Our Fireball v12** | | **2.7%** | five from `#f2d165` to `#d14e3e`, evenly | soft all round |
| **Our Falling Curtain** | | 0.9% | `#1e5a80` 34, `#3e7a99` 19, `#103e60` 18 | crisp, but darker than any of these and finely streaked |

What follows: **all of them are crisp, whether flat (Storm) or rich (Genshin).** Softness is what sets our fire apart, dark and fine streaks what sets our water apart. Storm goes far over 15% of the screen, but it is one against one; for a village our limit stays. [E]

## 2. Timing

### The numbers
| Thing | Value | Source |
|---|---|---|
| One film frame | 1/24 s = 42 ms | |
| Drawing on twos | 12 drawings a second, 83 ms each: normal anime action | [16] |
| On threes | 8 a second, 125 ms: heavy, huge | [9, 17] |
| On ones | 24 a second: very fast things, water in one film otherwise on twos | [17] |
| Guilty Gear Xrd | 15 a second as base; one move holds its poses 2, 3, 3, 1, 1, 2, 2, 3, 4 sixtieths. **Jumps and projectiles move at 60** | [9] |
| Orbitals (retro anime game, 2026) | effects at 12, some at 6; camera at least 30 | [18], read only through search summaries |
| Flame loop | 6 to 8 drawings | [8] |
| Spellbreak, all effects | 12 to 15 a second in a game at 60 | [41] |
| Water and wind in three series each | water 12 (once 8), wind 24 | [M], tables in chapter 5 |
| Hit, as drawn by Hashimoto | 1 frame contact, an in-between, then a hold of 3 to 4 | [8] |
| Peak of a League effect | within the first quarter | [7] |
| Computer effects against drawn ones | a little slower, because there is more to see; Ghibli explosions 1.3 times slower | [8] |

**The most useful sentence of this whole research [9]:** the drawing changes in steps, but the thing itself flies smoothly.

### The course of an effect
| Part | Small jutsu (rank E, D) | Large (B, A) | What happens |
|---|---|---|---|
| Wind-up | 0.15 to 0.3 s | 0.5 to 1.2 s | things pull together, get smaller or darker, a glint |
| Release | 0.03 to 0.08 s | 0.05 to 0.1 s | largest jump in size of the whole effect |
| Peak, held | 0.05 to 0.1 s | 0.1 to 0.2 s | the picture people remember |
| Break-up | 0.25 to 0.4 s | 0.4 to 0.7 s | holes, torn pieces, colour goes dark |
| Remains | to 0.8 s | to 1.5 s | a few sparks, a wisp, dust. Nothing that hides anyone |

These are starting values [E], in line with [7], [L] and what we measured on the approved Thunderbolt (full at 0.01 to 0.17 s, in pieces at 0.49 s, gone at about 0.7 s [M]).

- **Curves:** never linear. Growth `1-(1-t)^3` or steeper; shrinking slow at first. Drag on everything that flies off. [6, L]
- **A pause makes the hit.** Between wind-up and release a small gap where almost nothing moves. CyberConnect2 names pause and change of speed as one of its two main points [1]. Exception: very large effects close to the player go at an even pace, because strong contrast flickers there [2].
- **Order:** start main > second > extras. For the end the two reports of the same talk differ: one says second, main, extras [2], the other the same order as the start [3]. Both agree on what matters: not together.
- **Test by sound.** If you can say the effect aloud ("ffff-DOMM-krrr") the timing is usually right [19].
- **Too long is the usual mistake.** If it feels long, cut it hard [L].

### Hit stop, shake, impact frames
**How long others stop** (s; 60 frames a second converted)
| Game | Light | Middle | Heavy | Who stands still |
|---|---|---|---|---|
| Genshin Impact, sword / heavy sword [45] | 0.03 | | 0.15, last blow of a series | the attacker slows to 1% speed, the world goes on (about the one hit the page is not clear). +0.06 while the enemy is unshaken. **Spells and arrows: 0**, a head shot 0.12 |
| Super Smash Bros. Ultimate [46] | 0.15 (5% damage) | 0.2 (10%) | 0.25 (15%), at most 0.5 | both. Electric x 1.5. With eight players down to x 0.75 |
| Older fighting games [20] | 0.15 | 0.18 | 0.22 | both; a **projectile stops only the one it hits**, 0.13 to 0.2 |
| Storm Connections, normal blows [M] | not visible, the pose moves on after 0.03 to 0.05 | | | the flash does the work |
| Hi-Fi Rush, last blow [M] | none visible in normal blows | | slowed for more than 0.6 | everybody, single player |

**For us** [E, from the table]: Genshin is the nearest, an online game with this look. The library's short values were right.
| | Who | How long | Shake |
|---|---|---|---|
| Fists, weapons | both | 0.03 to 0.05; last blow 0.08 to 0.12 | tiny; heavy: along the blow, 0.15 s |
| **Jutsu from a distance** | **only the one hit and the effect itself; the caster goes on** | rank E, D 0.03 to 0.05; B, A 0.08 to 0.12 | only the one hit, and whoever stands close |
| Lightning | same | x 1.5 | trembles instead of standing still |
| Continuous damage, own summons, blows on blocks | nobody | 0 | none |

- The victim shakes: sideways on the ground, up and down in the air; starts large and dies down within the stop [21]. Attacker and victim may have different times: a fist stops both, a blade that cuts through hardly stops the attacker [47].
- **Impact frames** are pictures with extreme contrast at contact, usually in one colour [22]. Counted in six scenes of Naruto, Boruto, Jujutsu Kaisen and My Hero Academia [M]: **1, 2, 4, 4, 6 and 9 film frames, so 0.04 to 0.4 s, most under 0.2**, with a new drawing in every frame (24 a second). The series often goes black-on-white, white-on-black, then lines only, and ends on a black or coloured frame. Shadowverse: black with red edges, then red with white edges [23].
- Keep them for rank A, only for the caster and the person hit. Fast black-white flashing can trigger seizures: no more than one series per hit, anime puts an in-between tone in [8].
- A softer form for every jutsu: the *effect itself* is one tone (near-white shape, dark rim) for its first drawing. Storm and Hi-Fi Rush both do this: a plain white shape for 0.03 s, then the coloured one [M].

**Online, with lag**
- A stop on one screen lasts 0.03 to 0.12 s, a message to the server and on to others usually takes as long or longer. So: **never send the stop, never wait for each other.** Every PC starts its own when it hears of the hit. [E]
- **Show at once, count later.** Advice from the Roblox forum: let the attacker's PC show sparks, sound and a short freeze as soon as it sees a touch, and leave push and movement to the server; waiting for the server is what feels slow [48]. The same goes for Roblox's new server authority: effects outside the simulated part, and written so that a wrongly guessed hit can be hidden [D10]. Another source wants stop and shake only after confirmation [49]. My middle way [E]: flash and sound at once; stop, shake and impact frame only when the server confirms.
- **Late message** (more than 0.25 s after the hit): leave out stop and flash, start at the break-up. A stop that comes late looks like lag. [E]
- For pure looks there is `UnreliableRemoteEvent`: may get lost, never holds up the rest [50].

**What a PC in Roblox can do by itself**
| Want | Do | Watch out |
|---|---|---|
| hold the effect | `ParticleEmitter.TimeScale` 0, own models: stop their clock | works, only here |
| hold the victim | `AnimationTrack:AdjustSpeed(0.02)` on its running tracks | for others' characters only on this screen [E, from D11]. After `Play`, or it is overwritten |
| hold yourself | same | **your own character passes it on to everybody** [D11, 51], and not always neatly. Harmless for a look, but do not let damage or the end of a move hang on the time of that animation |
| let the victim tremble | move the picture (camera, or `Motor6D.Transform` after the animation), not the character | moving the root part = push = the server's business |
| impact frame | `ColorCorrectionEffect` for 1 to 4 pictures | Lighting: own object, remove afterwards |

### How things end
Erosion compares a grey picture with a rising limit: whatever is darker disappears. The shape tears where the picture is dark [11]. Fading makes everything equally weak and leaves a ghost in front of the players.
- Even out the noise first (Photoshop: Equalize), so 10% progress removes 10% of the area [24].
- Let the pattern follow the material: along the flame, along the stream, along the brush stroke.
- Alternatives that also work: shrink, let it fly off, cover it with something else [10].

## 3. Building methods

| Method | Who uses it | Good for | Weak at |
|---|---|---|---|
| **One model per drawing** | Guilty Gear Xrd: smoke, fire, flashes, each step modelled by hand, because flat pictures looked poor when the camera turns [9] | water, smoke, stone, dragons | soft fire; many models to load |
| **Picture strip (flipbook)** | almost everybody | fire, smoke, sparks, bursts | seen from above or close by |
| **Fixed mesh + texture that runs and tears** | League, Genshin-like games, Demon Slayer slashes: CyberConnect2 began with trails, which looked thin from some angles, and changed to meshes [25] | slashes, rings, swirls, beams | needs a shader; see chapter 4 |
| **Trail or ribbon** | extra layer on top of the mesh [25] | speed | wide turns |
| **Realistic simulation, then 2 tones** | CyberConnect2 teaches it: real smoke, two tones in Photoshop or After Effects, and you have anime smoke with real movement [2, 3] | fire, smoke | needs simplifying first |

**We already do the first one.** SmexyWaffles' six-step water splash (`wsplash0-5`) is the Guilty Gear method. It is the strongest thing we have.

### From simulation to drawing, step by step
This is `stylised-vfx-example.py`; it works on our own fire simulation [M]:
1. **Simplify.** Blur the height of the fire so that small curls melt into large lumps. EmberGen users do the same: coarse grid, large and gentle turbulence, few colour steps, thicken the smoke [26].
2. **Bite.** Take pieces out of the rim with tall noise; points that aim up appear.
3. **Cut.** Everything above a limit is solid, the rest clear, with a very thin soft border. Work three times larger and scale down last: clean edges.
4. **Band.** Brightness into 4 fixed colours; the bands follow the outline. For "a bit of both" make only these inner borders soft.
5. **Tear.** From half way, holes open along the noise.
6. **Choose drawings.** Not every frame. Quick ones once, slow ones twice in the sheet (chapter 4 says why).

Filmed fire can go through the same steps. [E]

### Making textures
| Need | How | Watch out |
|---|---|---|
| Flames, tears | smooth noise, stretched 2 to 3 times along the movement, two sizes 70/30 | round holes look like cheese |
| Cells, cracks, foam | Voronoi, with its borders thinned | even cells look like a net |
| Streaks | noise stretched 10 times or more, then **only 3 to 5 broad bands** kept | many fine lines become hair |
| Swirls | shift the noise by a second, larger noise | too strong = marble |
| Stars, flashes | draw them: 4 to 7 points of uneven length | even stars look like stickers |

- Free tools are enough: Python (numpy), Blender without a window, Krita by hand. Photoshop and Substance are paid and give no better result for these shapes. [E]
- Grey picture + colour in Roblox when one tint is enough; baked colour when you need several hues in one picture. [E]
- Colour must also stand under the clear part, or dark rims appear (the script does this).

## 4. What Roblox can and cannot do (checked 26 December 2026)

**No own shaders, no mesh particles, no texture that runs along a mesh's own UVs.** The roadmap of autumn 2026 names none of them; it does name 2D particles for the screen (late 2026) and material layers with masks (mid 2027) [27]. So everything that is a shader elsewhere must be **baked into pictures or models beforehand**.

### The tools
| Tool | What it does | Know this |
|---|---|---|
| `ParticleEmitter` strip | 2x2, 4x4, 8x8 or own grid (1 to 64 per side, announced as beta in October 2025 [28]) | At most 30 pictures a second; `OneShot` ignores that and spreads its pictures evenly over the life. Picture size must divide exactly by the grid [D1] |
| `FlipbookBlendFrames` | Melts pictures into each other | **Off for a drawn look.** Our Fireball has it on [M] |
| `Squash` | Above 0 = thin and tall, below 0 = wide and flat [D1] | Free squash and stretch; one curve over the life |
| `Orientation` | `FacingCamera`, `FacingCameraWorldUp`, along or across the movement [D1] | Across = flat card in the air or on the floor |
| `Shape`, `ShapeStyle`, `ShapePartial` | Box, ball, cylinder, disc; volume or only the skin; ring by `ShapePartial` [D1] | Ball and cylinder do not work inside an Attachment [D2] |
| `LightEmission` | 0 = normal, 1 = added light [D1] | Added light vanishes against a bright sky. Body 0, only the glow 1 |
| `Brightness` | Works fully with `LightInfluence` 0 [D1] | |
| `TimeScale` | 0 to 1 [D1] | Slow the effect for a hit stop or for checking |
| `Beam` | Picture along a curve; `TextureSpeed`, `SetTextureOffset`, `Segments` [D3] | Flat when seen from the end. Do not use for the only shape of a jutsu |
| `Decal` | `UVOffset`, `UVScale`, glow by mask, all free for scripts [D4] | See "picture strip on a model" below |
| `MeshPart` | Texture can be changed in play; the model itself only by `ApplyMesh` or by changing to another part [D5] | Keep the steps ready and show one at a time |
| `SurfaceAppearance` | `AlphaMode.Transparency` cuts holes; soft edges only when the part's own `Transparency` is 0.02 or more [D6] | **0 gives the hard edge we want, and is the cheaper way**: it counts as solid. Colour may change in play; the pictures may not |
| `ForceField` material | Moving glow rim; needs a model with UVs and a picture from dark to light [D7] | Look differs between lighting settings; test |
| `Highlight` | Outline or fill, 255 at most in Studio [D8] | For a body in a mantle, not as the rim of an effect |
| `EditableImage` | Draw pictures in play | Memory limits, off by default in published games [L]. Not for combat |

### Fakes for what other engines do with a shader
| Elsewhere | Here | Status |
|---|---|---|
| **Tearing (erosion)** in a particle | Bake the holes into the strip, `OneShot`, blending off | works, documented |
| Tearing on a model | A ready-made model or texture per step; six are enough for our splash | works, in our game |
| Tearing on a ribbon | Tall picture: whole at one end, torn at the other. `Stretch` with `TextureLength` 0.25 shows a quarter; `TextureSpeed` slides that window from whole to torn. One picture, no script per frame. Remove the beam before it starts again | **[E], test first** |
| **Picture strip on a model** | One tall picture with 12 steps; a `Decal` per side, `UVScale` picks one step, `UVOffset` jumps to the next | **works in our own `InkFX.shell`**. Two of the older research notes call this unsolved. Decals are projected per side, so the model needs four clean sides (rings, crowns, slabs) |
| **Colour by brightness (ramp)** | Bake the colours, or split the drawing into 2 or 3 grey strips (rim, body, core) that run together and get their own `Color` | first works; second [E] |
| **Uneven holds** | `OneShot` spaces its pictures evenly, so put a held drawing in the sheet twice | [E], follows from [D1] |
| Rim light (Fresnel) | Second, slightly larger model, inside out, in the rim colour; or paint it | works [L] |
| Running texture on a model | Turn or stretch the model; decal strip; ForceField | turning always works |
| Heat shimmer | Glass bends the light a little; costly, changes with quality | skip it |
| Soft edge where fire meets the floor | `FacingCameraWorldUp`, lift it, small dust over the seam | in our Fireball |
| Screen in negative | `ColorCorrectionEffect`: Contrast and Saturation for 1 or 2 pictures; a published module uses 0.1 s [29] | works, use rarely |
| Dimming near the camera | On spawning, look at the distance once: under 12 studs, `Brightness` x 0.6 and the glow off | [E], after [5] |

### Cost
- The cost is **see-through area times layers**, and new draw calls: particles hardly share them [D9]. Five layers of 6 studs near the camera cost more than 60 sparks. [E]
- Changing an emitter's settings each frame is expensive [D9]. Set once, let it run; move only its part.
- A 1024 picture takes four times the memory of a 512 one. The documentation finds 512 enough for most, 256 for small things [D9]. Drawings with few tones survive 512 better than filmed fire. [E]
- Same model + same material = one draw call [D9]: all jutsu of an element share one material.
- Move on the player's PC, never on the server [D9]. Our `InkFX.run` is right: one loop, which stops when nothing is alive.

**Limits per jutsu on one screen** (starting values from round 2 of the research, [L] and [E]): 25 to 40 particles alive for a basic jutsu, 80 at most; 5 to 8 emitters; 6 models; 1 lamp without shadows; under 15% of the screen for basic, 35% for the largest. Other people's jutsu: half the extras. Order when it gets crowded, from Cygames: danger zone first, own jutsu second, those of others last [5].

## 5. Each element, layer by layer

How to read it: main > second > extras. Times count from the release. What comes from a source has a number; the rest is [E] or [L].

**Measured, picture by picture [M]** (nobody publishes such tables). How: single film frames of clips anyone can watch [S1, S2] and the owner's reference clips (lightning, earth), share of the picture that changes against an empty frame, checked by eye. Drawings per second = how often the picture really changes. Good to about 0.05 s; series are cut for drama, so hold and end are often longer than a game wants.
| Clip | Before | Full size after | Held | Gone after | Drawings a second | Tones |
|---|---|---|---|---|---|---|
| **Lightning:** Sevymas, burst | thin lines close in, 0.2 | 0.07 | 0.15 | 0.5; its middle opens first, then shreds | | |
| bent, strike | ball of 0.07 | 0.07 | one drawing | 0.5; strikes again, thinner, at 0.25 | | |
| **Earth:** aquifye, spikes | almost none | 0.25 to 0.4, row by row | 0.4 | 0.5 after the hold, dust longer | | |
| **Water:** Storm Connections, water wall (**in a game**) | none | 0.2 | 0.4 | low at 0.9, last drops 1.3; **pool on the ground from the first moment**, still there at 1.6 | 30 | 4 |
| Avatar, column out of the sea | **foam boils at the foot for 0.35** | 0.25 to 0.3 | 0.6 or more (cut) | | 12 | 4 to 5, soft light under them |
| Avatar, wave on a lake | sweeps in from the side | 0.15 | 0.1 | half as high at 0.45, foam strip at 0.7, flat at 0.9 | 12 | 4 |
| Avatar, serpent's splash | | 0.4, as spikes | 0.3 | broken up at 1.0, gone at 2.3 | 8 | 3 |
| Naruto Shippuden 134, burst from a pond | | 0.5 to 0.7 | 1.0, a sheet in the air on a few strings | 2.9 | 12 | 2 |
| Naruto Shippuden 167, flood over the floor | | 0.4 across the screen | 0.1 | **holes at 0.5, half open at 1.0, only strings from 1.5** | 12 | 1 to 2 |
| Demon Slayer, opening, splash | first drops | 0.25 to 0.3 | goes on moving | | 12 (24 when the camera flies in) | 4 and a dark line |
| **Wind:** Korra 7, two gusts | none | 0.04 to 0.08 | 0.05 to 0.1 | 0.25 to 0.3 | 24 | 1 to 2 |
| Korra 12, gusts against a belly | | 0.05 to 0.13 | 0.1 | 0.35 to 0.4 | 24 | 2 |
| Korra 7, large whirl | | 0.2 | 0.13 | 0.9 | 24 | 2 |
| Jujutsu Kaisen 16, swing of a spear | none | in the first picture | 0.3 | 0.6 | 24 | 1, see-through |
| Demon Slayer 14, blows of air | | 0.05 | | shreds in 0.2, last thin lines 0.9 | 24 | 1 |

In all of them: full size almost at once, and the end takes at least twice as long as the start. **Sure:** water on 12, wind on 24, wind 2 to 4 times shorter than water. **Less sure:** the exact hold of large water; it depends on the scene. A teacher of drawn splashes comes to the same: almost full by the third drawing, a drop that hangs on top, flat again after a good second [52].

### Fire
- **Movement:** up, faster as it rises, pieces tear off at the top and shrink there. A simple flame: a loose cone that narrows in each drawing until the tip breaks off [30].
- **Drawing:** thick foot, thin tip; S-sweep, C-bites, hooks [13]. Pale core low in the flame, not in the middle of the picture.
- **Layers:** 1) body, 3 to 4 tones, hard outline; 2) two or three loose flames, one tone; 3) 6 to 10 sparks, soft glow behind, coloured light on the floor; little smoke, warm brown.
- **Time:** full at 0.1 to 0.15 s, held to 0.25, first holes at 0.3, only dark red scraps at 0.7, gone at 0.9. This keeps the owner's wish for a long burn-out: it lasts as long, but lets you see through sooner.

### Water
- **Movement:** arcs, then falls. Everything ends in drops.
- **Drawing:** separate the parts: body, crest, spray [31]. Several blues, some darker patches for depth, foam only where water meets air [32]. White highlights are few, rounded, at the edge; small drops are a separate layer, as in Naruto and Bleach [8]. A splash starts sharp and ends in round tips [33].
- **How the drawn water is painted** (Avatar pictures measured next to ours [M]):

| | Avatar | Ours now |
|---|---|---|
| Middle tones | light: `#4a8fac`, `#76b5c7`, `#9dcfdc`, together 60 to 70% | dark: `#1e5869`, `#326e7c`, about 60% |
| Foam | 16 to 30% | 14 to 15%. **So not too little foam; its shape is the difference** |
| Shape of the foam | ribbons that swell from a thread to broad and back, fork, close to loops; closed lobes at crest and foot; with its own pale blue shadow | felt of fine threads, no shadow |
| Dark patches | 3 to 6 long, jagged ones with a hard edge, one step darker | hundreds of fine streaks |
| Light | soft and slow, from pale at the top to deep at the foot | the same everywhere |

- **Per shape** [E, from those pictures]: **ball:** bands wind round it, foam cap in front, torn ribbons behind. **Wave:** thick white crest with lobes, below it the lightest water, deepest tone in the hollow. **Wall:** lines fall straight, foam at top and foot, **the middle third stays empty**. **Dome:** almost nothing on it, 2 or 3 long bands, foam only at the foot, bright rim. **Stream:** 2 or 3 long ribbons that wind, foam at the head.
- **Our test** (picture near the front): the same layout as the present pictures, so it fits the present models without new ones. `python stylised-water-example.py sheets <folder> both` makes both, 1024, seamless. Next to it a much weaker, blurred copy of the present ripple picture for the wet shine. Not seen in Roblox yet.
- **Layers:** 1) model in steps, as now; 2) foam rim as clear white shapes; 3) 8 to 15 drops that fall; 4) a flat dark pool or wet ring from the first moment.
- **Time:** rise 0.15 to 0.2, hang 0.1 (large 0.4), collapse 0.4 to 0.6, drops to 0.9 (large 1.3); before a large one, foam on the ground for 0.3 s. The first version had 0.12 and no warning.
- 12 drawings a second. One film draws water on 24 [17]; of the six series clips here only Demon Slayer does, and only while the camera flies in.

### Wind
- **Movement:** you see what it carries, not the wind [34]. Fast in, long thin out.
- **Drawing:** few tapered bands. Wind Waker keeps the line still and lets a bright section run along it; both ends fade; several lines start at different times [35, read through a search summary]. In Roblox that is exactly a `Beam` whose picture slides once.
- See-through from the start (about half), one or two tones, greyish white; bright only at the front edge. **24 drawings a second and it may fade:** all five clips do [M].
- **Layers:** 1) one crescent or twist with a hard front edge; 2) 2 to 3 lines; 3) leaves and dust in the colour of the ground (we have those). No dark layer: it turns into smoke [L].
- **Time:** full in 0.04 to 0.1, gone by 0.3 to 0.4 s, a large whirl 0.9; leaves to 1 s. Our guess held.

### Earth
- **Movement:** jolt, overshoot, stop dead; heavy pieces fall fast, dust stays.
- **Drawing:** large flat faces, three tones (lit, side, shadow), few cracks. Sizes 1 : 3 : 9.
- **Layers:** 1) stone models; 2) crack or raised rim in the floor, before the stone; 3) 5 to 8 chips, 2 to 4 drawn dust puffs.
- **Time:** cracks 0.1 to 0.3 s ahead (they are the "when" sign [5]); up in 0.08 to 0.12, 8% too far and back; hold; sink or crumble 0.5 s. Dust to 1.2 s.

### Lightning
- **Movement:** jumps, no path to follow. A new, unrelated shape in every drawing [30].
- **Drawing:** one thick bolt, clearly thinner branches; long straight pieces with sudden bends, not even zigzag. JET Studio drew several different outlines, each only 2 to 6 frames long, and let them blink [36].
- A detail from nature that helps belief: shortly before the strike small sparks rise from the ground towards the bolt [36].
- **Layers:** 1) white core; 2) coloured edge and branches; 3) star at the hit, sparks, light on the floor.
- **Time:** sparks from the ground -0.1; bolt 0 to 0.12 in 2 to 3 shapes; a second, thinner strike at about 0.25 s (bent's clip) or one dark drawing in between makes it crack harder; thin remains to 0.5 s in pieces.

### Slash
- One mesh crescent, thickest past its middle, thin at both ends; hard bright front, coloured body, tears from the tail. Only in front of the body, 120 to 200 degrees. Sweep 0.1, hold 0.04, tear 0.35 s [L]. Trails only as an extra [25].

### Hit (shared by all)
1. **0 to 0.03 s:** a plain near-white shape on the point of contact. **To 0.1:** star with 4 to 7 uneven points and a second one in the colour of the element behind it. **To 0.2:** only thin lines. That is how Storm Connections (gone after 0.23 s) and Hi-Fi Rush (0.2 s) do it [M]; about as large as a head to half a body, 3 to 5% of the screen.
2. **0.03 s:** stop (table in chapter 2; for jutsu from a distance only the one hit).
3. **0.04 to 0.15:** main shape of the element grows to full size; something small shrinks at the same moment. In a League-like explosion a shrinking star against growing rings gave more punch than a growing one [15].
4. **0.05 to 0.5:** 6 to 12 pieces **along the blow**, with strong drag.
5. **0.08 to 0.8:** ground: dust in the ground's colour, low and wide; higher rank also a crack.

### Smoke and dust
- Drawn lumps with 2 tones: light above, dark below, about 7 : 3 or 3 : 7, never half and half [31]. Coarse bumps; fine ones look like sand [31].
- Dies by **breaking into smaller and smaller lumps**, as in Turning Red, not by fading [37].
- Two or three good puffs beat twenty soft ones.

### Seals and ink writing
Measured [M]: Okami HD (trailer) and the ink double in Naruto Shippuden 44.
| What | Time |
|---|---|
| short slash with the brush | 0.2 to 0.25 s |
| curl | 0.35 s |
| straight line, slowly | 0.5 s |
| circle | 0.6 s, then 0.1 s nothing, then the effect |
| the finished ink goes | **in one picture**, while the effect starts |
| a body turns to ink | black swallows it from below in 0.15 to 0.35 s, loose clots above it, falls apart in about 1 s, ends as a flat blot with pointed lobes |

- **Appearing:** let it be written, not switched on. JET Studio splits a magic circle into parts that appear one by one, with fire running along the lines, drawn as simply as possible [40]. A tool for magic circles stores the order of drawing as grey steps in one picture; a rising limit then "writes" it [53]. In Roblox: bake that into a strip of 8 to 12 drawings.
- **Order for us** [E]: ring 0.2 s, signs one after another or in two or three groups 0.2 s, middle sign 0.1 s, 0.1 s of nothing, flash, jutsu. Together 0.6 s; for rank E only the middle sign in 0.25 s. Under the seal the ground may turn a little paler and duller: Okami makes the whole world brown paper while you write, so the black stands out.
- **Breaking:** 1) used up: the flash swallows it in one picture. 2) Broken: cracks from the middle, ring falls apart into 5 to 7 pieces that lose their lines, 0.3 s. 3) Runs out: ink dries, lines get gaps from the thin ends. Never fade the whole circle. [E]
- **Drawing:** dark ink core with a coloured edge fits ninja better than a neon ring. One ring, one row of signs, one middle sign, clear differences in line width. The designer of the circles in Re:Creators builds them from circles, triangles and rays, and found that the glow added later made the outline almost unreadable [54]. So: little glow.
- Own finding: a particle with the seal picture did not show; a Decal on a flat part does. With `UVOffset` that Decal can play the writing.

## 6. Mistakes that look amateur

| You see | Cause | Repair |
|---|---|---|
| White lump without shape | all layers added light | body `LightEmission` 0, glow small and behind |
| Blurry picture on a crisp world | soft edge everywhere, blended pictures, too large for its texture | hard outline, blending off, fewer tones |
| Ghost hangs in the air | fades with `Transparency` | tear it, or stop it |
| Hair, plastic, noise | same fine detail everywhere | 3 to 5 broad bands, calm middle |
| Popcorn | equal round lumps | large : middle : small, points upwards |
| Sticker | one picture that turns to the camera | model for the main shape, or two crossed parts and something on the floor |
| Weak hit | no pause, no stop, growth at an even pace | longest pause just before, biggest jump in the first drawing |
| Everything stops at once | same life for all layers | stagger 0.1 to 0.2 s |
| Firework | sparks in all directions | along the blow |
| Muddy | grey dark layer | dark in the colour of the element |
| Floats | nothing under it | light, shadow, dust on the ground |
| Copy-paste | same picture, same turn, same size | mirror, turn, 3 drawings by chance |
| "Low quality rings" | perfect, even circles | broken rim, uneven thickness |

**Four quick tests:** 1) grey; 2) 64 pixels wide; 3) only every sixth frame: does each picture still look good; 4) from the player's own camera in the busiest street.

## 7. Worked recipe: a drawn fire hit

**Why this one:** the fire hit is where our look and our world are furthest apart. It is meant as a new hit for a **small** fire jutsu (a lump of Rain of Cinders, a ball of Scattering Sparks), shown next to the approved Fireball. The Fireball itself stays as it is until the owner prefers this. Steps 1 to 5 were run here [M]; from step 6 on nothing has been in Roblox yet.

**Goal in one line:** a burst of 6 studs, "a bit of both" (row 3 of the picture): hard torn outline, soft glow inside, dies by tearing.

| # | Do | Check before going on |
|---|---|---|
| 1 | **Plan the layers** (table below) and write the life of each. | Every layer has one job; not all start or end together |
| 2 | **Timing with a grey ball first:** in an empty test place, one plain round picture that follows the size curve. | Say it aloud: "ffDOMM-krr". Peak before 0.2 s |
| 3 | **Simulate:** in `tools/vfx/warp-fire`: `.\venv\Scripts\python.exe fire_sim.py burst burst.png --seed 7`. Try three seeds. | Pick the outline with large, middle and small lumps. No lump against the cell border (seed of the example picture has one) |
| 4 | **Compare on our street:** `python notes/jutsu-vfx/stylised-vfx-example.py compare burst.png leaf.png check.jpg` | Reads at 64 pixels? Reads in grey? No specks inside? If too busy: `SIMPLE` higher |
| 5 | **Make the sheet:** same script, `sheet burst.png hit.png both`. 16 cells, slow drawings stand in it twice (`HOLDS`). | The script prints the area per drawing. Here 10, 18, 28, 33, 37, 40, 37, 30, 21, 11, 2%: quick up, slow down, never empty in the middle |
| 6 | **Upload** (someone with rights for the group; keep the id with its origin). Wait a minute, preload. | Picture shows at all |
| 7 | **Build the main shape** with the code below. | Frozen at 0.1, 0.3 and 0.6 s (`TimeScale` 0): hard edge, no square around it, no pale rim |
| 8 | **Add layers one at a time**, in the order of the table. After each: is it better? If not, out. | Main shape still the clearest thing |
| 9 | **Player's own camera, 1920 wide, Leaf, by day, at night.** Strip of pictures every 0.1 s. | Target visible again by 0.3 to 0.35 s; under 15% of the screen |
| 10 | **Ten at once,** then look after 3 s. | Nothing left; frame time next to "no effects" |
| 11 | Film it beside the Fireball, show the owner. | |

**Layers** (D = 6 studs)
| Rank | Layer | Object | Values | From, to (s) |
|---|---|---|---|---|
| Main | drawn burst | 1 particle, the sheet | code below; `LightEmission` 0 | 0 to 0.9 |
| Second | contact star | 1 particle, star with 5 uneven points | 0.6 D shrinking to 0.1 D, pale yellow | 0 to 0.08 |
| Second | glow | 1 particle, soft dot, **behind** (`ZOffset` -1) | 1.6 D, Transparency 0.75 to 1, `LightEmission` 1 | 0 to 0.25 |
| Extra | sparks | 8, `VelocityParallel`, along the blow, cone of 50 degrees | speed 25 to 45, `Drag` 5, falls, size 0.15 to 0 | 0.04 to 0.5 |
| Extra | dust | 3 drawn puffs in the ground's colour, only if the ground is within 4 studs | low, wide, `Drag` 4 | 0.08 to 0.8 |
| Light | lamp | `PointLight`, no shadow, range 2 D | 2 by day, 0.7 at night, to 0 | 0 to 0.35 |

Together 14 particles, 5 emitters, 1 lamp, 2 pictures (sheet 1024, star 128). No loop per player: size and tearing sit in the picture, the rest runs by itself.

The code checks clean in the library's Luau checker; it has not run in Studio.
```lua--!strict
-- The main shape of a drawn hit. Runs on the player's PC only. SHEET = the picture from step 5.
local Debris = game:GetService("Debris")
local SHEET = "rbxassetid://0"
local LIFE, FILLS = 0.9, 0.62 -- seconds; share of a cell the drawing fills at its widest

local function drawnHit(pos: Vector3, wide: number, stop: number)
	local host = Instance.new("Part")
	host.Anchored, host.CanCollide, host.CanQuery, host.CanTouch, host.CastShadow = true, false, false, false, false
	host.Transparency, host.Size, host.Position, host.Parent = 1, Vector3.one * 0.2, pos, workspace
	Debris:AddItem(host, LIFE + 0.6)

	local body = Instance.new("ParticleEmitter")
	body.Texture, body.Enabled, body.Rate = SHEET, false, 0
	body.FlipbookLayout, body.FlipbookMode = Enum.ParticleFlipbookLayout.Grid4x4, Enum.ParticleFlipbookMode.OneShot
	body.FlipbookBlendFrames = false
	body.Lifetime, body.Speed = NumberRange.new(LIFE), NumberRange.new(0)
	body.Size = NumberSequence.new(wide / 2 / FILLS) -- own finding: Size is half the width drawn
	body.Transparency = NumberSequence.new(0) -- never fades: the drawings tear by themselves
	body.LightEmission, body.LightInfluence, body.Brightness = 0, 0, 1
	body.Orientation = Enum.ParticleOrientation.FacingCameraWorldUp
	body.Parent = host
	body:Emit(1)

	if stop > 0 then -- hold the first drawing for a moment, only on this screen
		task.delay(0.04, function()
			body.TimeScale = 0
			task.wait(stop)
			body.TimeScale = 1
		end)
	end
	return host
end

return drawnHit
```
- **Stop:** 0.03 to 0.05 s for a small jutsu, only the effect and the one hit (chapter 2). Damage and position are never touched.
- **Two sheets** from two seeds, chosen by chance, are enough against copy-paste.
- **Other elements:** change `RAMP` in the script to the four tones of the rule sheet; for water tall noise off (`tall` 1.0). For smoke two tones. [E]
- **If it looks wrong in Roblox:** colours too pale: `Brightness` 0.9. Edge soft: picture too small for its size on screen, or blending is on. Dark rim: colour does not run under the clear part. Moves too stiffly: more single drawings, fewer held ones.
- **Four rounds at most**, and take back what did not help (rule from the round 3 note).

## 8. Our jutsu against these principles

**What I looked at:** `water.jpg` (12 water jutsu), `lightning-family.jpg`, `fireball-v10-30-moments.jpg`, `fireball-v12-real-sound.mp4`, `fireball-in-leaf.mp4`, and the code copies in `jutsufx/ink`. **Not seen:** the new wind, stone, other fire, clan and later lightning moves; their films never reached the vault. For those I only have the notes, so no verdict.

### Strong
- **Solid water** (Water Ball, River Jet, Wellspring, River Dragon). Real outline from every side, dark blue body with white edges, holes and strands in the splash. The same principle as Guilty Gear Xrd: one model per moment.
- **Thunderbolt.** One thick bolt, clearly thinner branches, new shape every few hundredths, breaks into pieces instead of fading. Timing close to the table in chapter 2. The best-timed effect we have.
- **Fireball:** clean colour steps from pale yellow to deep red, the burst grows and tears. By itself, on an empty field, good.
- **Technique:** few particles, one shared loop that stops, short lives.

### Weak
1. **Fire does not belong in Leaf.** The street is painted, crisp, saturated. The burst is the only soft thing in the picture, so it looks out of focus rather than glowing: its edge is two to seven times as wide as in the measured games (table in chapter 1). Causes: soft pictures, `FlipbookBlendFrames` on, shown very large. Its red end lies in front of red roofs and becomes a see-through pink smear.
2. **It hides the target for about 0.7 s** from the caster's own camera, and the head of the caster sits in it.
3. **Large water has no calm areas.** Falling Curtain, Still Water Bell and Rising Tide carry the same fine streaks from edge to edge, in dark tones; they read as hair or ice. Chapter 5 shows what drawn water does instead.
4. **Some outlines are plain.** Falling Curtain is a rectangle, the Bell a dome, Rising Tide a hump without a curling crest. In the two pictures of each, hardly anything changes.
5. **No shared style.** Filmed fire, scanned stone, filmed vapour, simulated lightning, glossy water: five materials, five kinds of edge. Check once with a contact sheet of all 60.
6. **Quiet hits.** Thunder Needle ends in a small glow on the head; the Water Ball has a fine splash but no contact flash. In the code copies I found shake, but no hit stop. A jutsu of rank B should not hit as softly as rank E.

### The three improvements in detail
| # | What | First small step | Work |
|---|---|---|---|
| **1** | **One drawing rule for all elements:** clear outline, 3 to 4 tones, calm middle, soft only around it | Fire: recipe in chapter 7. Water: the pictures are ready to make (`stylised-water-example.py`); put them on one model, Falling Curtain, next to the old one | medium |
| **2** | **Endings that tear:** same length as now, but open after 0.3 s, dark scraps last | Fireball burst: blending off and the torn end from the script on the existing pictures, next to the old one | small |
| **3** | **One shared hit** (chapter 5) in one function, with rank as its only setting | White shape, star, stop for the one hit, 8 pieces along the blow, dust in the ground's colour. Put it on Water Ball and Thunder Needle first | small, works for all 60 |

After that: a crest for Rising Tide, a torn top and side for Falling Curtain, dimming close to the camera.

### Careful with
- The owner turned down flat cartoon fire with hard bands before, and chose the glowing look. Later came "rather than more realism more anime like quality" and "or a bit of both". So aim for **row 3**, not row 2. Also his: "jutsus are too focused on realism rather than quality", "dont use too many seperate particles", "BASIC jutsu": one clear move each.
- Fireball and Thunderbolt are approved. Try changes beside them, never instead of them.

## 9. Dead ends, so nobody walks them again

What did work after a first dead end: single frames from [Sakugabooru](https://www.sakugabooru.com) (clips sorted by effect), official trailers on Steam at 60 frames a second, and player research instead of makers' words.

| Looked for | Tried | Nearest thing that works |
|---|---|---|
| Riot's style guide itself | official link and the PDF lead to the front page | preview at Yumpu [6], summary [7] |
| Makers of Storm on their method | English, Japanese | the studio's own training [1, 2, 3], Demon Slayer talk [25] |
| Guilty Gear slides, frame data on Dustloop and the SF6 wiki | pages refuse | 4Gamer interview [9], older values [20] |
| Genshin: makers on effects; clips of its water and wind | English, Chinese, Japanese; the fan wiki has short clips per element (Hydro, Anemo, Pyro, Geo, Electro Specter "Final Burst": **the same move in five elements**) but refuses our tools; the Chinese article on hit stop asks for a captcha | one store picture, player research [45], observations [38]. **Look at those five clips by hand once; best comparison there is** |
| Zelda | store: one useful picture, trailers cut to 2 s; articles only guess | the remake with two dissolving pictures and a swirl [39] |
| Hit stop online, told by a maker | six searches: For Honor, Dark Souls, Monster Hunter, 2XKO | nothing; 2XKO only says that effects were tested online first. Our rules in chapter 2 are own reasoning on top of [48, 49] |
| Seals from Naruto itself, frame by frame | the clip archive has no tag for seals | Okami and the ink double (chapter 5) |
| Wind Waker wind | page refuses | principle through a summary [35] |
| Running texture on a model; erosion by script | documentation, forum up to 2026 | decal strip in `InkFX.shell`; bake it |
| Whether strips above 1024 stay sharp | announcement, forum | no answer. Stay at 1024 |

## 10. Learning path

**Free, in this order**
1. [Artistic Principles of VFX](https://www.youtube.com/playlist?list=PLQD_sA-R5qVKVYw3EVuRT7fSJsVukLEhD), Jason Keyser (Riot): five short films on gameplay, shape, value, colour, timing. The best start.
2. [Riot's style guide, preview](https://www.yumpu.com/pt/document/view/64528768/vfx): one evening; look mostly at the pictures.
   And [Sparkball's style guide](https://realtimevfx.com/t/the-official-vfx-style-guide-of-sparkball/23716): 14 pages, anime look, ten minutes. **Closest to what we want.**
3. [Cygames, 125 slides on Granblue Relink](https://speakerdeck.com/cygames/cygames_202607_cedec2026_11) (July 2026): before and after pictures speak for themselves, also without Japanese.
4. [CyberConnect2's training](https://gamemakers.jp/article/2023_12_19_57404/) with moving pictures: explosion in layers, two tones. Their four exercises (campfire 7 days, lightning, ice, fire tornado 20 days each) are a ready-made course [1].
5. [Hashimoto on anime effects](https://gigazine.net/gsc_news/en/20111019_anime_effect_cedec2011): how a master thinks about outline and rhythm.
6. [Drawing stylised fire](https://www.vfxapprentice.com/blog/how-to-draw-stylized-fire-flames): S, C and hook.
7. [Getting started, Real Time VFX](https://realtimevfx.com/t/getting-started-in-real-time-vfx-start-here/3415): list of everything else; Sirhaian's League projects to take apart.
8. [1MAFX](https://forums.unrealengine.com/t/1mafx-vfx-breakdowns-and-tutorials/2590045), Gabriel Aguiar (YouTube): how to build stylised effects; engine differs, the thinking is the same.
9. Roblox: [particles](https://create.roblox.com/docs/effects/particle-emitters), [flipbook grids](https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128), [Stoic Bomb remake](https://devforum.roblox.com/t/stoic-bomb-vfx-recreation-and-personal-workflow-overview/3608056).

**Costs money (nothing was bought):** *Elemental Magic*, Joseph Gilland, two books, the standard work on drawn effects; courses by VFX Apprentice and [Gnomon](https://bmc.thegnomonworkshop.com/workshops/real-time-vfx-fundamentals-for-unreal-engine-5); Johannes Fast on drawn fire, smoke and lightning (Skillshare). EmberGen and Substance are not needed for us.

**A good exercise for one evening:** open [Sakugabooru](https://www.sakugabooru.com/post?tags=liquid), choose `liquid`, `wind`, `fire`, `lightning`, `smoke` or `impact_frames`, go through one clip picture by picture, and write down per drawing how long it stands, how large it is, how many tones it has.

Sources [1] to [54], [S], [D] and [L]: `stylised-vfx-sources.md`.
