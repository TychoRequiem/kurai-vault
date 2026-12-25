# Immersive animations (2026-12-22, Claude subagent)

![[immersive-2026-12-22.jpg]]
Picture: `animations-r6/check/immersive-2026-12-22.jpg`. Sources: `animations-r6/anims/basics.py`, `seamless.py`. Ids: `animations-r6/ids.json`.

## Fixed
- **Idle lean:** it was drawn into the idle clip (2.7-7.4 deg). The combat stance (12-15 deg) made it worse, and a leftover speed of 0.01 kept the leaning walk playing while standing. Now, in game: idle -0.6 to 1.5, stance 2.0-3.7, katana hold 0.8-2.2 deg.
- **Walk legs clipping:** torso twist, toe-out and high foot lift pushed the leg boxes together. Leg overlap: 0.18 (last night's walk) and 0.21 (first version today) -> 0.017 studs in game. Check a clip with `python animations-r6/legs.py NAME`.
- **Swim:** the engine already lays the body flat, so the pitched clip turned it head-down. New `SwimWater` clip for normal water; the bubble mode keeps the pitched `Swim2`.

## Changed
- Basics: idle, combat stance, walk, back, strafe, sprint, jump, fall, landing, swim, tread, climb, seat.
- Combat: hit and block reactions, guard break, parry, hand signs, casts, class abilities, staff and heavy-blade sets; one full-body action at a time with short blends.
- Scripts: CombatCore, Moves, WeaponStats, DamageService, both CastingServices, Jutsu, six class modules, Input, Animate.R6 (tag `KuraiSeamless 2026-12-22`).

## Undo
- Old and new ids: `ServerStorage.KuraiCombatOld["Animations_immersive_2026-12-22"]`. Changed Animations also have an `OldId` attribute.
- Script backups: `ServerStorage.KuraiCombatOld.<Name>_anim_2026-12-22`.

## Open
- Not seen in game: `SwimWater` (checked on a rig only), swim bubble, Air Strike, staff and heavy-blade heavies, parry, Medical/Genjutsu/Fuinjutsu moves beyond one or two each, legacy weapons.
- Legs still overlap in the punch and katana clips (0.33-0.81 studs at the lunge). Not part of the walk fix.
- Playtests ran at about 9 fps, so smoothness at 60 fps is not confirmed by eye.
