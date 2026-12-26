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
