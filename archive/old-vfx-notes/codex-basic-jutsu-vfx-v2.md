# Basic jutsu VFX v2

Built in Studio, unpublished. Gameplay unchanged.

**Ball** — 6.84-stud base diameter, Large scaling, layered energy cores, release flash, trails, impact bursts, ground rings and lingering smoke.
**Stream** — thick layered beams, animated flow textures and corrected hand-to-aim direction.

| Element | Ball | Stream |
|---|---|---|
| Fire | White-hot core, orange flames | Roaring flame jet |
| Wind | Pale cyan swirling shell | Layered air currents |
| Lightning | White-blue core, jagged arcs | Electrical jet with animated arcs |
| Earth | Rock core, dust and debris | Brown jet with falling rubble |
| Water | Deep blue shell, droplets | Blue-white flowing current |

**Playtest**
- 10/10 casts successful.
- All five Streams aligned with aim, direction dot product ≈ 1.
- All six textures loaded successfully on retry after initial failures.
- Zero residual carriers or flipbook emitters.
- No VFX Luau errors. Playtest stopped.

**Remaining issues**
- Removed invalid Water release audio and added preload retries after testing. Final scripts compile.
- Particle budget estimated within 120 per cast.
- Behind-player visual approval still pending.

Both v1 backups saved under `ServerStorage.KuraiCombatOld.BasicVFX_v1_2026-12-20`. Vault note and index updated.