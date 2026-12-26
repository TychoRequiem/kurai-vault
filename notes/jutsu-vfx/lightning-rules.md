# Lightning: our rules, and the plan for every lightning jutsu (26 December 2026, for SmexyWaffles)
SmexyWaffles: "lets make an original design in terms of stylized vfx real life lightning research how to make the best lightning", then "think about updating all the lightning vfx once we figure out the cloaks perfect one".
General rules for all elements: [[stylised-vfx-guide]]. This page is only lightning.

## What real lightning does, and what we make of it
| In nature | In our effects |
|---|---|
| A dim leader feels its way down in steps, with many branches; from its first light to the strike takes about 1/133 to 1/50 s [1] | Before a strike: a faint broken line gropes along the way, never a bolt out of nothing |
| Then one very bright stroke runs back up that same channel [1] | One white picture with branches, the brightest moment of the whole move |
| Later strokes use the same path and mostly have **no** branches [2] | It flickers: branched (`rbolt`), then bare (`rcore`) **with the same number**, so along the same path. Never a new path inside one strike |
| While it cools the channel breaks up into glowing beads [3] | It ends in `rember` of that number: beads, no fading |
| Before anything strikes, points and edges of a charged thing glow softly, blue [4] | A body that is charged **glows, it does not spark** |
| Streamers of a Tesla coil end in the air [5] | Bolts that leap off a person end in the air. A few loose strands may run into the ground, each from another place |
| On skin and other surfaces it leaves a fern, the Lichtenberg figure; branches of one charge push each other away and never cross. Bolts branch little (fractal dimension about 1.2), these figures densely (about 1.8) [6, 7] | The veins (`fern.py`). Our own mark: use it where lightning lives **in** something: a body, a trap, a seal |

## SmexyWaffles' verdicts
- "i like the veins idea". "the sound is perfect" (cloak: low hum, real arc snaps at their own pitch, never one clip at random pitches).
- "dont make it like a web connecting to the ground", then "make it less like a cape but keep some strands going down into the ground": two or three strands at a time, from different places, never in a row, never linked, no sheet between them.
- "the part on the body should be less sparky and more aura like", then "make the aura radiate off you upwards not just a little mist around you": it streams up. Then, in this order: no lag behind a runner (weld it to the body, lock the puffs), no flame ("this aura is bad its a flame": no tongues, no pointed tip), misty but not choppy (still pictures that grow and fade, no flipbook), fast ("sparky as in moving fast"), one clean shape in one run of blue without a white core.
- Earlier: "less sparkly and more realistic of lightning"; hits "boomier and loud"; charging "sparkier and longer".

## Short list to check a lightning effect against
1. Is there a dim moment before the white one? 2. Same path while it flickers? 3. Beads at the end, not a fade? 4. Body: glow and veins, no crackle? 5. Strands to the ground: few, loose, not in a row, not linked? 6. A picture shown as a Decal: is its name in `View.Decals`, else it is missing at the first cast. 7. Four blues only: `#1648f6`, `#469eff`, `#b0e4ff`, white, and white in one place. 8. Snaps from real recordings, natural pitch, none twice in a row?

## Plan for the other lightning (nothing changed yet; starts after the yes on the cloak)
Checked against the notes and code, not looked at again on film.

| Round | Jutsu | What changes | Work |
|---|---|---|---|
| 1. Same family as the cloak | **Thunder Skin** | arcs all over the body become glow and veins (tools of the cloak); an arc only when it leaps to somebody | small |
| | **Thunder Tread** (Rai) | **DONE, 26 December, main v1435** (look waits for SmexyWaffles): fern over the ground as far as it hits | |
| | **Storm Ram** (Rai) | veins light up in the arm while charging, instead of threads from the ground | small |
| | **Thunder Twins** | the copies: veins and glow instead of the crackling coat | small |
| 2. The strike itself | **Thunderbolt** (approved, stays the bar), **Breaking Sky**, **Seal of Five Storms** | only a dim leader before the strike, if it is missing; check that the flicker keeps one path | small, beside the old one |
| | **Forked Bolt, Live Wire** | flicker on one path; ends in beads | small |
| 3. Things that lie or fly | **Sleeping Thunder** | the trap becomes a fern in the ground that breathes, flares when a foot wakes it. Best use of the veins after the cloak | middle |
| | **Storm Pearl, Thunder Needle, Storm Lance** | glow round the body of it, short streamers that end in the air behind | middle |
| | **Storm Dragon** | veins over the scales | middle |
| 4. Sound, all of them | | the jumping pitch of `boltSnap`, `boltZap` and `FX.crackle` replaced by the real arcs of the cloak (`ARCS`); thunder stays | small |

First step when it starts: move veins, halo and arc snaps out of `InkClans` into `InkBolts` (`View.Bolt`), so all moves share one copy. One round at a time, each shown before the next.

## Sources
Read through search summaries, not page by page: [1] [weather.gov, slow motion](https://www.weather.gov/safety/lightning-science-slow-motion-flashes), [2] [weather.gov, dart leaders](https://www.weather.gov/safety/lightning-science-dart-leaders), [3] [list of lightning phenomena](https://en.wikipedia.org/wiki/List_of_lightning_phenomena), [4] [corona discharge](https://en.wikipedia.org/wiki/Corona_discharge), [5] [streamer discharge](https://en.wikipedia.org/wiki/Streamer_discharge), [6] [Lichtenberg figure](https://en.wikipedia.org/wiki/Lichtenberg_figure), [7] [creeping discharge, arXiv 1004.1021](https://arxiv.org/pdf/1004.1021). "Never cross" and "end in the air" are how we draw it, not measurements.
