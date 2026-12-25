# R button: chakra dash and substitution, new look (2026-12-23)

Main only, saved as v1036, nothing published. Look and sound only; timing, cost, cooldown, stun and positions are unchanged.

- **Dash:** thin ground ring, dust (ground) or pale wisps (air, water), three thin blue ribbons from shoulder, hip and foot that thin out backwards, faint afterimage.
- **Substitution:** smoke cloud, modelled log (632 triangles) that drops, bounces, rolls and fades, leaves and splinters; only a wisp and a few leaves at the new spot.
- **R press:** faint ring, only for yourself.

**Studio paths:** new `ReplicatedStorage.KuraiCombatFX.KuraiRVfx` (+ `SubLog`). Small hooks in KuraiClient.KuraiCombatFXClient, StarterCharacterScripts.Input, Input.Dash.Script, StarterPack."Combat V2", Services.DamageService (tag `KuraiRVfx 2026-12-23`).
**Packages changed:** KuraiCombatFX, KuraiClient, Input, Combat V2, Services.
**Backups:** `ServerStorage.KuraiCombatOld.*_rvfx_2026-12-23` (5). The old log `ServerStorage.Assets.Log` stays until the owner approves.
**Cost:** dash about 19-23 particles + 3 trails, substitution 37 + the log, R press 8. Pooled, no loops per frame, not drawn beyond about 250 studs.

**Tested with real keys:** dash on ground and in air, R then Q; substitution against a punch and a fire hit (health unchanged). Water and night judged by eye. Fight without push: E does nothing, M1, M2, block and guard break work, no Push on the controls page.
**Posture bar (not my script), hits from a dummy through DamageService:** size follows Posture, red while broken, hidden about 1.3 s after 0, Status goes back. Picture `world-art/posture-bar-2026-12-23.jpg`.
**Not tested:** two real players, real weapon hits, frame time, E talking to townspeople (none in main).

Clip and sheet: `world-art/r-visuals-2026-12-23.mp4`, `.jpg`. The clip was filmed with a slowed copy of the module (since removed) and sped up again for the real-speed part. Source: `world-art/r-visuals/`.