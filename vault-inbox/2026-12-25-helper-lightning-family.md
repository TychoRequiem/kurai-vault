# Lightning family: Forked Bolt, Thunder Needle, Storm Pearl in the look of Thunderbolt + slope fix. Test version, NOT installed (25 December 2026)
**Look at:** `progress/jutsu/lightning-family.mp4` (39 s: each move day and night, real speed twice, then 5x slower) and `progress/jutsu/lightning-family.jpg` (Thunderbolt in the first row; last row: slope before and after).

**What it is**
- **Forked Bolt:** thin bolt from the hand, splits at 42% of the way; three shapes in 0.2 s, thin core, embers to 0.52 s. White core about 0.2 stud, with blue about 0.45 (hits 1.6 wide). Branches thinner than the bolt; loose ends run to a point. On each body: small tuft, 5 sparks, two arcs.
- **Thunder Needle:** straight needle, 9 studs long, tiny barbs, two shapes in turn; about 0.6 wide with barbs (hits 1.2). A 2.4 stud needle grows in the fist. Lands with a star of 2.7 studs, 5 sparks, one arc.
- **Storm Pearl:** ball of 2.3 studs (hits 2.6), sixteen shapes, fine arcs sticking out, two torn arcs behind it. Lands with a star of 6.3 studs, 10 sparks, three ever smaller arcs. The star is wider than what it hits (one target, no splash); the old burst was 11.
- **Thunderbolt on slopes:** discharge, arcs and smoke lie along the ground, stones look for their landing place from 6 studs up and stay short of a wall or step.

**Files** (`jutsufx/ink/real-lightning/`): `family.part.luau` (the three moves), `thunder.slope.part.luau` (aftermath part + slope fix), `family.film.luau`, `family_film.py`, `family.check.luau` (numbers without filming). `python build.py <n> family` = local test (last: v109); older options give the same files as before (compared). Pictures: `vfx-models/elemental-3d/real-lightning/family.py`.

**Still to upload (3)**, from `vfx-models/elemental-3d/real-lightning/family/`: `pearl.png` 1024x1024 -> `rpearl`, `needle.png` 256x1024 -> `rneedle`, `fork.png` 256x1023 -> `rfork`.

**Install, after the owner's yes:** 1) upload the three, put the ids in `ids.json`; 2) `python build.py ids family` -> `InkLightning.family.luau` (stops if an id is missing); 3) check that `ReplicatedStorage.Kurai.InkLightning` still has 25,526 characters, back it up to `ServerStorage.KuraiCombatOld.InkLightning_family_2026-12-25`; 4) loadstring check, `UpdateSourceAsync`, copy it over `jutsufx/ink/InkLightning.luau`; 5) play test. The 11 old bolt pictures are then no longer loaded (no other Ink file on disk uses them).

**Per cast, without the hand** (run through on a clock of its own, two targets for the fork; before -> after)
| Move | Beams | Emitters | Particles | Unseen parts | Lamps | Last beam / last part gone after the hit |
|---|---|---|---|---|---|---|
| Forked Bolt | 3 -> 5 | 3 -> 4 | 3 -> 16 | 3 -> 3 | 1 -> 1 | 0.52 / 1.08 s |
| Thunder Needle | 2 -> 2 | 1 -> 2 | 1 -> 6 | 2 -> 2 | 0 -> 0 | 0.32 / 1.15 s |
| Storm Pearl | 0 -> 3 | 4 -> 5 | 4 -> 14 | 2 -> 3 | 2 -> 2 | 0.60 / 1.09 s |

No loop of its own; everything runs in the shared effects loop. Nothing left behind.

**Thunderbolt on level ground:** old and new run with the same dice, 8 casts, every 1/60 s: 37,304 lines of place, size and light, 0 different. Slope 35 degrees, 24 stones: height over the ground was -1.1 to 1.4, now 0.1 to 0.2; lowest arc end was 3.2 under the ground, now on it.

**Open**
- Not checked: play test, real-time smoothness and frame rate, sound (not changed), the uploaded pictures, real terrain, walls and steps with the new stone rule, three targets, a miss.
- The film is slow motion in Edit, sped up again; no sound, no camera shake.
- Weak: the Needle's last arc and the sparks are hardly visible at real speed; close by and from the side the fork pinches a little where it splits; a wide loose needle in the raised fist can stick out behind the caster.
