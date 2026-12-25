# Lightning: real sounds for the four moves. Proposal, NOT installed (25 December 2026)
**Listen to:** `progress/jutsu/lightning-sound.mp4` (14 s, real speed, each move by day and by night). Settings: `sfx/lightning/sounds.json`; sources: `sfx/lightning/README.md`.
**Measured, not listened to.** All Pro Sound Effects from the Creator Store, free; all seven load in main as `Sound`.

| Move | Sounds | Loudest 0.1 s against Fireball's hit | Sound after the picture |
|---|---|---|---|
| Thunderbolt | Tesla coil swells in the hand; dry crack + thunder at the strike, thunder gone after 1.4 s; faint coil for the arcs | -0.8 dB | 0.007 s |
| Forked Bolt | coil; zap that strikes twice, 0.13 s apart, like the second shape in the film; small thump on the body | -2.4 dB | 0.002 s (night 0.022) |
| Thunder Needle | faint coil; one snap of 0.1 s at the throw, nothing at the hit | -4.6 dB | 0.003 s |
| Storm Pearl | buzzing coil in hand and flight; short burst with a little thunder under it | -3.2 dB | 0.005 s |

Highest sample 0.71, no clipping; no gaps while something is on screen, except the last faint arcs and sparks of the three small moves.

**Install, after the owner's yes** (if the family update goes in first, use its InkLightning; the calls are the same ones)
1. Back up `ReplicatedStorage.Kurai.InkFX` and `InkLightning` to `ServerStorage.KuraiCombatOld.<Name>_thundersound_<date>`.
2. `InkFX`: add the ids to `SOUND` (replace `boltIn` and `boltHit`; only InkLightning uses them). Give `FX.sound` an eighth, optional argument `rise`: start at Volume 0 and `FX.Tween(s, rise, { Volume = volume }, Linear)`. Old callers stay the same.
3. `InkLightning`: replace the eight `FX.sound` calls with the lines of `sounds.json`. `at` counts from the start of the cast, `strike` is the strike, throw or impact. Hand: rise and hold follow `d.time`.
4. Storm Pearl's hum: a looped `Sound` on the flying `host`, like the Fireball's roar, start at 0.5 s; it goes with the host on impact.
5. loadstring check, `UpdateSourceAsync`, copy to `jutsufx/ink/`, play test with sound.

Sound objects per cast: 4, 3, 2, 4 (now 2, 2, 3, 3). Each is gone 0.1 s after its fade.

**Open**
- Not heard by anyone, not tested in game or at a distance (film level = within 18 studs). `FX.sound` varies pitch by up to 5 % per cast.
- Needle has no sound at the hit (now it has one). If that is missed: the same snap at volume 0.6.
- **6670282148 is not in the lightning**, nor in any script: it is the wind loop in Lighting (WORKBOARD). The lightning's present sounds, 4086010159 and 3929458420, both load.
- Studio plays no sound while another window is in front ("Only Play Audio from Window in Focus"); setting left alone.

**Studio:** test folder removed, no script changed, not saved, lock free.
