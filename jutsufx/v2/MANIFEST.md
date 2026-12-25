# JutsuFX v2 | 2026-12-21
Client ModuleScript in ReplicatedStorage.Kurai.JutsuFX. Call play(element, form, phase, data) once per phase. Destroy returned Folder to cancel.
Fire/Wind/Lightning/Earth/Water = 1..5. Ball/Stream/Wall = 1/2/5.
charge at origin for .2s. projectile and stream use origin, target and duration. impact uses position and optional ground.
wall uses ground or origin at base, direction, width, height, duration. Armour and dome use a snapshot of root origin.
Intelfy 8x8 RGBA 1024 sheets in PICKS order
550 Furnace Fire Whirl (fire), 211 Water Column (water), 1727 Fog Vortex Side Spin (wind)
1627 Surge Lightning Cage (bolt), 2265 Cement Fireball Shock (blast), 856 Dust Bank Rolling (smoke)
IDs in vfx-textures/ASSET-IDS.md under JutsuFX v2. No native runtimes.
Ball 1+2+up to 3 emitters, Stream 3, Wall up to 6. Configured below 150 particles. No runtime measurements.
Inspected all six posters and frames 6, 14, 24, 39 per sheet. Studio Edit compile and source comparison passed.
Pending Claude integration and recording. Check brightness, ground alignment and timing in game.
