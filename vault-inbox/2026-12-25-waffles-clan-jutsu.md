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
| Stormblood | C (Genin) | 5 2 2 3 | 15 s: speed +5, fists x1.1, takes 10% less; 45 chakra, 30 s | Lightning Cloak |
| Storm Ram | B (Chunin) | 4 4 1 6 3 | through everybody for 40 studs, 35, stun 1.2 s; 45 chakra, 22 s | Lariat |

- **How a clan jutsu works:** rows in `CLANS` of `JutsuBook` (Book.ByClan, field Clan), numbers in MOVES with their own `cost` and `cool`. `JutsuService`: only that clan, one after the other, title as usual, **no class and no nature needed** (rank B is otherwise for Ninjutsu only). Any teacher offers it ("Blood of the Rai. Storm Ram."). In the book it stands under its nature.
- **Adding a clan:** rows in CLANS and MOVES, a move in `InkForms` if none fits (Tread, Ram and Mantle with speed, tai and guard are new), the look in `InkClans`.
- **Changed in main:** `InkView`, `InkBolts` (lends coat and creep), `JutsuBook`, `InkForms`, `Abilities.Jutsu` (one line: behindStone for the moves), `JutsuService`; new `ReplicatedStorage.Kurai.InkClans`. **Undo:** texts of `KuraiCombatOld.<Name>_clanrai_2026-12-25`, all together.
- **Tested:** Senju gets no offer and is refused; Rai gets Tread, after 3 good tries Stormblood once Genin, then Storm Ram once Chunin, too early is refused; the signs find the jutsu. Tread 15 within reach, 0 at 16 studs; Ram 35 through him, 0 beside the way, stops before a wall; Stormblood: a stone of 15 takes 13.5, all three gifts are gone afterwards. No errors.
- **Different from the old tools:** Tread and Ram no longer need the cloak first; Stormblood lasts 15 s instead of as long as there is chakra; Ram no longer throws people down (ragdoll).
- **Not checked:** a real player with the real signs at a real teacher (the rules were run on the server only), whether +5 speed fits with sprinting, slopes, fences and roofs with Storm Ram, sound by ear, a player's own screen while he is moved 40 studs.
