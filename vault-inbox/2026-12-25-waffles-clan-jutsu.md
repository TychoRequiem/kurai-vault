# Clan jutsu: what is there (25 December 2026, for SmexyWaffles, only read, nothing changed)
- **Players cannot learn them any more.** They were bought in the old skill tree (`StarterGui.SkillTree`, key M). That key now opens `KuraiPlayerMenu`, which switches the old tree off (attribute KuraiPlayerMenuActive). No teacher, book or menu of the new game offers a clan jutsu. Seen in the code, not tried in play.
- **Who has one from before keeps it:** `MiscHandler.updateSkills` still gives a tool for every name in the saved `Skills`. Eye tools come from the eyes (AppearanceHandler). Skill scrolls give other old jutsu, none of a clan.
- **The server side of the old tree still listens** (`PlayerInteraction.SkillTree`, a RemoteEvent per node; it checks clan and points itself).
- **22 clans can be rolled:** Legendary Senju, Uchiha, Uzumaki; Epic Chinoike, Hoshigaki, Hyuga, Jinton, Kaguya, Kazesuna; Rare Akafura, Funato, Hagane, Houki, Hozuki, Karatachi, Miyajima, Mu, Rai, Sarutobi, Shirogane, Terumi, Yotsuki.
- **About 50 castable clan jutsu** for those clans, plus eyes, weapons, puppets and passives. Each is a tool in `ServerStorage.JutsuTools` with a module in `ServerStorage.Jutsus` (700 to 15,000 characters). Half go through `CastingService.Cast`, half do everything themselves. No signs to press, no practice, not in `JutsuBook`, own damage code. Folders for clans nobody can roll (Yuki, Aburame, Fubuki, Kori, Nya and others) can wait or go.
- **Names** are partly those of the anime (Byakugan, Sharingan, 64 Palms): against the rule of own names.

| Clan | Old castable jutsu |
|---|---|
| Uchiha | Sharingan Genjutsu |
| Uzumaki | Clone Throw, Clone Kick, Chain Bind, Chain Pierce, Rejuvenate, Sensory Pulse |
| Senju | Helmet Splitter, Concentrated Burst |
| Hyuga | Vacuum Palm, Rotation, 64 Palms |
| Kazesuna | Sand Slash, Sand Armor, Sand Spikes, Sand Coffin |
| Chinoike | Ketsuryugan Genjutsu, Blood Spikes, Exploding Human Technique |
| Kaguya | Bone Shrapnel, Bone Guard |
| Hoshigaki | Dive, Water Regeneration |
| Jinton | Swift Strike, Swift Escape |
| Rai | Lightning Cloak, Lightning Stomp, Lariat |
| Sarutobi | Hidden Ash, Burning Ash, Flying Shallow |
| Akafura | Explosive Palm, Explosive Dash, Explosive Clone |
| Hozuki | Hydrification, Water Gun |
| Karatachi | Lava Geyser, Lava Floor |
| Terumi | Boil Rush, Boil Cloud |
| Funato | Water Shuriken, Water Whip |
| Mu | Particle Box, Particle Beam |
| Hagane | Impervious Armour, Steel Rod |
| Shirogane | Lizard Puppet, Puppet: Duelist |
| Yotsuki | Laser Circus |
| Miyajima | Crystal Release |
| Houki | only Wind Fan, a weapon |

- **Proposal:** no new paint on the old tools, nobody can reach them. Put clan jutsu into `JutsuBook` with a field `Clan`: signs, practice, teacher and the new look like all others, only for that clan, own names. First one clan to the end as the example: **Rai** (its look is almost all there: Thunder Skin, the ground discharge, a lightning charge), then the three Legendary clans, then the rest.

## RAI is in the book: the example (in main, tested, look waits for SmexyWaffles)
Film `progress/jutsu/clan-rai.mp4`.

| Jutsu | Rank (title needed) | Signs | What | Old one |
|---|---|---|---|---|
| Thunder Tread | D (Academy) | 2 5 3 | 15 to everyone within 12 studs, stun 0.9 s; 25 chakra, 12 s | Lightning Stomp |
| Lightning Cloak (was Stormblood until 26 December; id still `Rai_Blood`) | C (Genin) | 5 2 2 3 | 15 s: speed +5, fists x1.1, takes 10% less; 45 chakra, 30 s | Lightning Cloak |
| Storm Ram | B (Chunin) | 4 4 1 6 3 | through everybody for 40 studs, 35, stun 1.2 s; 45 chakra, 22 s | Lariat |

- **How a clan jutsu works:** rows in `CLANS` of `JutsuBook` (Book.ByClan, field Clan), numbers in MOVES with their own `cost` and `cool`. `JutsuService`: only that clan, one after the other, title as usual, **no class and no nature needed** (rank B is otherwise for Ninjutsu only). Any teacher offers it ("Blood of the Rai. Storm Ram."). In the book it stands under its nature.
- **Adding a clan:** rows in CLANS and MOVES, a move in `InkForms` if none fits (Tread, Ram and Mantle with speed, tai and guard are new), the look in `InkClans`.
- **Changed in main:** `InkView`, `InkBolts` (lends coat and creep), `JutsuBook`, `InkForms`, `Abilities.Jutsu` (one line: behindStone for the moves), `JutsuService`; new `ReplicatedStorage.Kurai.InkClans`. **Undo:** texts of `KuraiCombatOld.<Name>_clanrai_2026-12-25`, all together.
- **Tested:** Senju gets no offer and is refused; Rai gets Tread, after 3 good tries Stormblood once Genin, then Storm Ram once Chunin, too early is refused; the signs find the jutsu. Tread 15 within reach, 0 at 16 studs; Ram 35 through him, 0 beside the way, stops before a wall; Stormblood: a stone of 15 takes 13.5, all three gifts are gone afterwards. No errors.
- **Different from the old tools:** Tread and Ram no longer need the cloak first; Stormblood lasts 15 s instead of as long as there is chakra; Ram no longer throws people down (ragdoll).
- **Not checked:** a real player with the real signs at a real teacher (the rules were run on the server only), whether +5 speed fits with sprinting, slopes, fences and roofs with Storm Ram, sound by ear, a player's own screen while he is moved 40 studs.

## LIGHTNING CLOAK, 26 December 2026: new look, name and sound (in main, saved v1431, tested; SmexyWaffles still has to judge it)
Film with sound `progress/jutsu/lightning-cloak.mp4`, the start in stills `.jpg`.
- **SmexyWaffles:** "make it more like other naruto games like ni2", "name it lightning cloak", "a low hum is fine for keeping it activated but the sparks every once in a while were too video game like".
- **Look:** built on NI2's own cloak (`ServerStorage.Jutsus.SkillTree.Rai["Lightning Cloak"]`), with its three pictures: flame 347730682, haze 833874434, spark 286673503. Flames from the ground up, haze on every limb, bold sparks over him, a lit edge, blue light; flames stay behind while he runs; now and then a bolt into the ground. About 60 particles standing, 75 running (reckoned from the rates; NI2 about 365).
- **Sound:** NI2's hum 838152983, lower and quiet (0.35, speed 0.9). The sparks are 14 real snaps out of five recordings of a neon transformer (Pro Sound Effects), at their own pitch, never the same twice in a row. The clean-up of `ServerStorage.Jutsus` does not touch any of this: only the ids are used.
- **Changed:** `ReplicatedStorage.Kurai.InkClans`, `JutsuBook` (the name). **Undo:** texts of `KuraiCombatOld.InkClans_ni2cloak_2026-12-26` and `JutsuBook_ni2cloak_2026-12-26` (= the half-finished cloak that was in main before).
- **Tested** in a play session on a test body: speed +5, fists x1.1 and 10% less damage come and are gone after 15 s; nothing left behind; no new errors; day and night.
- **White slabs in a test?** Bolts are solid white until their picture has been drawn once. `InkView.keep` does that when a player's character spawns; test bodies without a spawned player do not get it, so draw every `FX.Sheet` picture once first.
- **Not checked:** a real player with real signs, clothes and hair under the flames, two or more cloaks close together, a slower PC. Not published, not in the villages (package `Kurai`).

## LIGHTNING CLOAK, our own design, 26 December 2026, evening: IN MAIN, saved v1433, not published
Film with sound `progress/jutsu/lightning-cloak-veins.mp4`. The NI2 look before it: v1431.
- **SmexyWaffles:** "lets make an original design", "the sound is perfect", "dont make it like a web connecting to the ground", "the part on the body should be less sparky and more aura like", "i like the veins idea", then "make it less like a cape but keep some strands going down into the ground", then "make the aura radiate off you upwards not just a little mist around you", "make the aura stop lagging so far behind", "this aura is bad its a flame" (a drawn flame), "a misty aura but less choppy and follows the player cleanly", "sparky as in moving fast", "clean it up make it nice".
- **What it is:** an aura of smooth soft light that races up off him and dissolves over his head in streaks. It is welded to his root and its puffs are locked to it: measured over 70 studs of running, never off its place. Still pictures that grow and fade, no flipbook, so nothing steps; never one pointed tip (a flame). Under it veins of light from the heart down every limb (a Lichtenberg figure, what a real strike leaves on skin); three loose strands that take turns, each time from another place on him down into the ground close by, never in a row and never linked; when he runs they hold their place, drag behind and break up. Now and then a bolt leaps into the air (with the sound). Only when it lights up there is one flash over the ground, half a second.
- **Sound unchanged:** compared line by line with main, also the timing.
- **In main:** `ReplicatedStorage.Kurai.InkClans` = `jutsufx/ink/InkClans.luau`. **Undo:** text of `KuraiCombatOld.InkClans_veins_2026-12-26` (the NI2 look). Uploaded to group 10611047, approved: limb 119815717204961, heart 76645315434548 (source `vfx-textures/lightning-cloak/`).
- **Tested** in a play session, cast through the server: speed +5, fists x1.1 and 10% less damage come and are gone after 15 s; standing, running, front, back; nothing left behind, no new errors. Earlier versions of the same evening: night, over trousers and sleeves. **Eight cloaks at once: 60 frames a second, the same as without** (on SmexyWaffles' PC, empty floor).
- **Not checked:** a real player with real signs, dyed outfits, long coats and hair, a slower PC, a full village. On white cloth the veins are weak. Particles about 90 at once (reckoned), more than in main now, and larger. Slopes and stairs.
- **Pictures:** `vfx-models/elemental-3d/real-lightning/fern.py` (needs only numpy; Blender's own Python has it). **Rules and the plan for all other lightning:** [[lightning-rules]].

## THUNDER TREAD in the style of the cloak, 26 December 2026, night: IN MAIN, saved v1436, not published (look waits for SmexyWaffles)
Film with sound `progress/jutsu/thunder-tread.mp4`. SmexyWaffles: "Start with another base clan move".
- **Look:** the veins wake in his leg; the stamp drives a fern of lightning over the ground, its arms end exactly where it stops hitting (12 studs); dark for a blink, a second stroke along the same paths, then beads. A bolt leaps out of the ground into everybody it struck. The ring of bolts, the stars and the jumping crackle are gone. An aura on him was tried and taken out: from far it looked like a flame.
- **Sound:** hit and thunder as before; the wind-up and the hits have the real arcs of the cloak.
- **Changed:** `InkClans` (look), `InkForms` Moves.Tread (first who is struck, sent along as `ends`; damage and rules the same), `InkView` (see below). **Undo, all together:** `KuraiCombatOld.InkClans_tread_`, `InkForms_tread_`, `InkView_tread_2026-12-26`.
- **Pictures:** `vfx-models/elemental-3d/real-lightning/tread.py`; uploaded to group 10611047: hot 76077929555281, ember 78333293153235 (still in review when uploaded, they load).
- **Tested** through the server, three stamps: 15 to the one at 8 and the one at 11 studs, 0 to the one at 15 studs and the one 14 studs up; by day and night; no errors, nothing left behind. Lightning Cloak and Storm Ram (35) still work.
- **Found and fixed for all:** a picture on a surface (Decal) loads apart from the same picture in an emitter. At the first cast the beads were missing, and the veins of the cloak load the same way. `InkView.keep` now also keeps every name in `View.Decals` inside the own body: **a module that shows a picture as a Decal adds its name there.** Tested with the game's own route (the test body as the player's character).
- **Not checked:** slopes and stairs (the fern is one flat plate, tilted with the ground under his foot), a real player with real signs, a cast in the first seconds after joining, before the pictures are fetched.
