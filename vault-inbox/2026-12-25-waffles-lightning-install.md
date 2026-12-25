# Lightning family + sounds INSTALLED and play tested in main (25 December 2026, for SmexyWaffles)
Look and listen: `progress/jutsu/lightning-installed.mp4`, picture `lightning-installed.jpg` (on SmexyWaffles' PC only).
- **Changed:** `ReplicatedStorage.Kurai.InkLightning` (25,526 -> 33,290 characters: Forked Bolt, Thunder Needle, Storm Pearl, slope fix, sounds) and `InkFX` (16,668 -> 18,569: sound ids, `rise` and `low` in `FX.sound`, new `FX.crackle`). Equal to `jutsufx/ink/`.
- **Undo, always both scripts together** (`ServerStorage.KuraiCombatOld`): `*_family_2026-12-25` = before everything; `*_boom_2026-12-25` = first real sounds; `*_sparks2_2026-12-25` = boomier hits, old charge-up.
- **Pictures** (group 10611047, approved): rpearl 121595515131306, rneedle 107076269355221, rfork 77486470023454.
- **Sounds, SmexyWaffles' words:** "the sfx should be more boomier and loud": deeper, longer thunder with extra bass, a very low layer under Thunderbolt, a thump where the Needle lands. "the activation sound effect should be sparkier and longer": one jumping crackle over the coil, on for 0.5 to 0.6 s after the release. `sfx/lightning/sounds.json` holds the older proposal, the code is right.
- **Measured from film:** Thunderbolt's strike about 20 dB louder than the first real sounds and about 2 s long; charge-up about 10 to 15 dB louder. Very short clipping at the loudest peaks.

**Play tests** (dummy on dummy): Thunderbolt 18, the other three 14, every cast; Thunderbolt hits at 5 studs beside the aim point, not at 10. No errors from these scripts, no effects left behind. First casts are complete once a character has spawned.

**Open:** slopes, walls, several targets, other players, sound at a distance and in a fight with many casts not tested. Place not saved by hand, not published, not in the villages.
**For the next test:** without a character the pictures are not preloaded (white blocks). The menu kick after 180 s that ended test runs has since been removed from main.
Settings are back: SaveInStudio true, TravelServer on, PlaceRole Menu.
