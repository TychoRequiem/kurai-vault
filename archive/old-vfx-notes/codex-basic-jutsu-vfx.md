# Basic jutsu VFX v1 (Ball + Stream)

Built in **Kurai: The Return**. Unpublished.

## Changes
- `ServerScriptService.Kurai.Abilities.Jutsu` — visual hooks.
- `ServerScriptService.Kurai.Abilities.Jutsu.BasicVFX` — new effects module.
- `StarterPlayer.StarterPlayerScripts.BasicVFX` — client renderer.
- Backup `ServerStorage.KuraiCombatOld.Jutsu_preBasicVFX_2026-12-20`.

Existing assets reused. Gameplay calculations and projectile timing preserved.

## Ball
- **Fire** — molten orange core, ember trail, smoke and scorch.
- **Wind** — translucent sphere, curved air streaks and pale shockwave.
- **Lightning** — white-blue core, jagged arcs and flickering light.
- **Earth** — existing rock mesh, amber glow, dust and scattered rubble.
- **Water** — glassy blue shell, droplets, mist and splash.

## Stream
- **Fire** — flowing orange jet with embers and smoky impacts.
- **Wind** — translucent curved currents with sweeping streaks.
- **Lightning** — bright electrical beam with animated zigzag arcs.
- **Earth** — textured brown jet with rock particles and dust.
- **Water** — layered blue current with falling droplets and mist.

## Testing
- **10/10 handsign casts passed** in one playtest after fixes.
- Verified moving Ball visuals and continuous hand-to-target beams.
- All three saved scripts compile. Playtest stopped.
- No new VFX console errors after corrections.

## Known issues
- Hand charge overlaps release to preserve gameplay timing.
- One carrier remained from an early failed impact before fixes. None remained after stopping.
- Cold-start verification and behind-player artistic review remain outstanding.

## New-texture wishlist
- Seamless molten flame ribbon
- Crescent wind slash
- Branching lightning strip
- Fractured ground decal
- Water splash crown