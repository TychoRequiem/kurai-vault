---
tags: [jutsu-vfx]
date: 2026-12-20
---
# Basic jutsu VFX v3 (Fable) — Ball, Stream, Wall

**Root cause "Fireball no visual":** not a render bug. v2 rendered; the test lowered `Config.ball.speed` through `require()` in execute_luau, which returns a separate module copy (no effect, plus a duplicate BasicVFX clone), so the ball (85 studs/s) was ~100 studs away by capture time.
**"[Fireball] geometry fallback / EditableImage":** no match in any place script (grep `[Fireball]`, `EditableImage`, `geometry fallback`) — nothing to remove; not from the game's code. Not seen again.
**Textures:** all 6 sheets + 5 reused ids report `IsLoaded=true`. Console "No asset content representation" for 74930058927775 / 96751514756574 is a transient first-fetch failure. Final session: 0 VFX/Jutsu errors.
**Stream:** verified hand -> aim (30 studs, aligned), thick banded beam, not a thin upward line.

## Changed (Studio)
- `ServerScriptService.Kurai.Abilities.Jutsu.BasicVFX` — visual rewrite (redesign, client-rendered, server API unchanged + new `V.wall`). Backup `ServerStorage.KuraiCombatOld.BasicVFX_v2_2026-12-20`.
  - Texture ids in one `TEX` table at the top; `styles` table per element (main / hot / mid / dark rim); `IMPACT` layer table (Flash, Core, Sparks, Smoke, Shockwave, Debris) shared by all elements; `life3` colour-over-life (hot -> element -> near-black) on bursts.
  - Cel look: dark LE-0 rim shell/beam behind saturated mid + white-hot centre; dark 2-tone smoke behind energy; flipbooks 24 fps.
- `ServerScriptService.Kurai.Abilities.Jutsu` — backup `KuraiCombatOld.Jutsu_preShowcaseExec_2026-12-20` (covers both edits):
  - `Jutsu.execute`: bypass for players with attr `KuraiDevAllNatures`, tagged `-- TESTING (showcase)`.
  - `Forms.Wall` (`-- wall polish v3`): Back-eased staggered rise, cel rim Highlight, flame-flipbook crown on wall top (replaces legacy Fire), dust + ground ring on rise and on crumble, highlight fades out. Blocking/duration unchanged.
- Gameplay untouched (damage, speed, range, hitboxes, costs). `StarterPlayerScripts.BasicVFX` unchanged.

## Per jutsu (real casts, screenshots `progress/jutsu/old/jutsu-v3-<element>-<ball|stream>.jpg`)
- Fire: red-rim/orange/white swirl ball with flame tongues; flame-wrapped banded stream with burning head.
- Wind: teal spinning vortex ball; mint beam wrapped in swirl rings.
- Lightning: violet orb with pulsing white bolts (recoloured to separate it from Water); bolt-wrapped beam.
- Earth: rock mesh in brown dust swirl; tan beam carrying rock chunks.
- Water: navy/blue/white orb with droplets; blue jet with spray head.
- Wall: `jutsu-v3-fire-wall.jpg`, `jutsu-v3-earth-wall.jpg`.

## Wall / Dome test (non-Ninjutsu, `KuraiDevAllNatures`)
- Fire Wall ("1","5"): spawns (`workspace.KuraiJutsu.KuraiWall`), no warn.
- Fire Dome: sign "61" is rejected by `Sign` (false); "1","6","1" is accepted and Release returns true, but no dome model was seen in `workspace.KuraiJutsu` 1.5 s later — not confirmed, needs a look at where Dome parents.

## Open
- Particle budget estimated (ball ~35, stream ~45, hit ~50), not counted. Empty `Multi` models stay in `workspace.Projectiles` (server side, not from this work).
- Stream still reads slightly "plank" at the first frames; beams have no soft-edge texture.
- Earth wall has little colour contrast with the sand map (rim only).
- New greyscale sheets that would help most: soft-edged beam strip (scrolling, tileable), cel-banded flame tongue, crescent-claw impact star, thick jagged bolt with white core, chunky 2-tone smoke puff, brush-stroke shock ring, angular debris shard.
