# VFX: handed over to SmexyWaffles

**Owner, 25 December 2026: "i wont do more vfx, let him do that".** All jutsu effects are yours from now on: how you do it, in which order and with which tools is up to you. This page only tells you where things stand. You need no permission from the owner, for anything (owner: "the other person working on the project does not need my permission").

## Look at these first
| Clip (folder `progress/jutsu/`) | What |
|---|---|
| `fireball-v12-real-sound.mp4` | Fireball, approved: "fireball is nice". The bar for all jutsu |
| `thunderbolt-aftermath.mp4` | Thunderbolt, approved: "i like it yes". The bar for all lightning |
| `leaf-earth-wall-2026-12-24.jpg` | Earth Wall in Leaf |
| `lightning-family.mp4` | Forked Bolt, Thunder Needle, Storm Pearl: installed and tested in main |
| `lightning-sound.mp4` | Real sounds for the four lightning moves: same |
| `notes/jutsu-vfx/stylised-vfx-guide.md` (page, not a clip) | How to make good stylised effects: ten rules, timings, what Roblox can do, a recipe, and three ideas for our jutsu. Advice, no order |
| `notes/jutsu-vfx/stylised-water-example.jpg` | Our water now, drawn, and "a bit of both", with the script that makes the new pictures. One page of rules for all five elements: chapter "One look for all elements" in the guide. An idea, not an order; the owner has not chosen yet |

## Your clips, please (owner, 26 December 2026)
The owner asked for the clips of your jutsu. They never reached the vault: git skipped films. `.gitignore` now lets them through (list at its end). For the agent of SmexyWaffles, after `git pull`: `git add progress/jutsu progress/pvp-moves/07-15-lightning-new.mp4`, look at `git status`, commit, push. New clips with other names: add a line to `.gitignore`. GitHub refuses files over 100 MB.
**Lightning Cloak (Rai) is finished and in main since 26 December (v1433): `progress/jutsu/lightning-cloak-veins.mp4`.**
**Lightning has its own page since 26 December: `notes/jutsu-vfx/lightning-rules.md`** (what real lightning does, SmexyWaffles' verdicts, the plan for every lightning jutsu).

## What the owner likes, in their own words
- On lightning: "i dont like the current style of lightning at all and it doesnt resemble the other jutsus in realism", then "rather than more realism more anime like quality", then "or a bit of both" -> "i like the new lightning", "make it smaller".
- "i dont need a storm cloud just a lightning shock", "less darkness in the lightning as well".
- On jutsu in general: "the jutsu it makes need to look good and fitting to the game".
- On fire: a burn-out that is too quick is wrong; let it die down.

## Installed and tested in main (25 December): `vault-inbox/2026-12-25-waffles-lightning-install.md`

## Open, pick what you like
- **Lightning:** Thunder Step and Needle Rain are PvP moves 7 and 15, not jutsu, and not in the game; rebuilt and tested on dummies in the new look ([[2026-12-25-waffles-lightning-pvp]]). Live Wire, Storm Lance and Breaking Sky are redone and in main ([[2026-12-25-waffles-lightning-old]]). Sleeping Thunder, Thunder Skin, Storm Dragon, Thunder Twins and Seal of Five Storms are redone and in main: all lightning is done ([[2026-12-25-waffles-old-forms]]).
- **Fire:** Tongue of Flame, Scattering Sparks and the flames on a burning body are redone with filmed fire, approved by SmexyWaffles and in main; night still to be looked at: `vault-inbox/2026-12-25-waffles-fire.md`.
- **Wind:** Coiled Wind, Cutting Gust, Passing Sickle, Long Gale: redone 25 December out of filmed smoke and real leaves, faster, in main ([[2026-12-25-waffles-wind]]).
- **Water:** Water Ball, River Jet, Wellspring and Rising Tide are redone, approved by SmexyWaffles and in main; the bar for all water: `vault-inbox/2026-12-25-waffles-water.md`.
- **Stone and plants:** Thrown Stone, Stone Spike, Rising Thorns: redone 25 December out of real scanned stone, in main ([[2026-12-25-waffles-stone]]).
- **Clan jutsu** (overview, how to add a clan, and **Rai as the finished example**: [[2026-12-25-waffles-clan-jutsu]]): the only jutsu that still have the old effects: they are old tools with their own scripts, not in JutsuBook. All 60 jutsu of the book have the new look since 25 December: [[2026-12-25-waffles-old-forms]].
- **PvP moves:** 15 of the 16 are filmed on a dummy, none is in the game. Effects are yours; `vfx-models/pvp-moves/MOVES.md`, weakest particles per move in `vault-inbox/2026-12-25-helper-pvp-group-e.md`.

## Where it lives
- **In the game:** place 18519811112, `ReplicatedStorage.Kurai`: one module per element (`InkFire`, `InkLightning`, `InkRock`, `InkWater` and so on), `InkFX` with the shared tools, `InkView`. Old versions: `ServerStorage.KuraiCombatOld`.
- **In the vault:** `jutsufx/ink/` (copies of the modules and the test and film tools), `vfx-models/elemental-3d/` (Blender and Python that make the pictures), `notes/jutsu-vfx/`, and three research notes `vault-inbox/2026-12-24-vfx-method-research*.md`.
- **Particle pictures from the ZonitoVisuals plugin:** note id and artist in `vfx-textures/zonito/used.md`; leave out pictures without a clear origin.
- Something you need that is not in this copy (textures, models, older films)? Ask the owner, or look at the asset in Roblox.

## Good to know
- The size of an effect shows what it hits. Thunderbolt hits 7 studs, so its ground discharge is 7 studs.
- Few particles and parts, no loop per player, everything gone soon after the hit: villages are heavy already.
- PC only, keyboard and mouse.
- Before you change a module: put a copy in `KuraiCombatOld` with the date. Studio keeps only the last change, without a warning.
- A test run in Studio writes to live player data: `ServerStorage.SaveInStudio` to false first, and back afterwards.
- You need edit rights in Team Create, and the right to upload for the group Comet Arts. Both come from the owner.

## Faults
Small things seen on stills in the editor (26 December, plain test bodies, water only); the rest of the water looks great:
- **Twin Currents:** the three copies run and strike almost inside each other. In `Moves.Twins` each stops as soon as it is within reach, before it gets to its own side.
- **Falling Curtain:** from the side its short end is one straight vertical edge, like a cut sheet.
