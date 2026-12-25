# Class skill concepts, round 2b (Helper I, 2026-12-24)

**ON HOLD (Helper M, 2026-12-24).** Passed on by the main agent, owner's words: "idk if i like all of these skill ideas, i kinda only liked the idea of the taijutsu move". Second Heart, Shed Skin, Moth Lantern, Chalk Dog, Paper Crowd and Hanging Scroll b are not being made; do not go on without a new yes. Nothing was deleted on purpose except sheets that were replaced (below). No film, sheet or peak exists for any of the six, and no still was looked at.
- Second Heart: new sheets (`tex7.py`: cord, wisp, spread), exported (4,992 triangles, 27 parts, 7 at once, 4 emitters); its first test render was cancelled.
- Shed Skin: new sheets (`tex7.py`: husk, cut, wisp) and changed script; never exported.
- The old sheets of these two were overwritten or removed; `tex4.py second_heart` / `tex4.py shed_skin` makes them again. The scripts now expect the new ones.
- Moth Lantern, Chalk Dog, Paper Crowd: unchanged. Hanging Scroll b: not started.
- Also new: `go.ps1` (short commands); `r.ps1` now writes "Helper M" in the lock. The rest of this note is from before the stop.

**Status before the stop:** look test approved as the level by the main agent (`progress/class-skills/look-test-2b.jpg`); the owner still has to judge it. Building in this order: Paper Door, Second Heart, Shed Skin, Moth Lantern, Chalk Dog, Paper Crowd, Hanging Scroll b. Offline work, Studio not used.

**Rule from the owner:** references (round 1 too) only show how a skill works; the look must be the game's own (Earth Wall, Fireball, Leaf street).

**Stopped after Paper Door because the chat was nearly full (464k). The other six are NOT finished; a new helper goes on from here.**

| Skill | State |
|---|---|
| Paper Door (Fuinjutsu) | **done**: `fuinjutsu-genjutsu/paper-door` (.mp4, -sheet.jpg, -peak.jpg) and `roblox/paper_door/`. 26 parts, 21 at once, 4 emitters, 3,808 triangles. Import check: no problems. Not in Studio |
| Second Heart (Medical) | `second_heart.py` and sheets ready, never exported or rendered |
| Shed Skin (Medical) | `shed_skin.py` and sheets ready, never exported or rendered |
| Moth Lantern (Genjutsu) | `moth_lantern.py` (dusk) and sheets ready, never exported or rendered |
| Chalk Dog (Fuinjutsu) | `chalk_dog.py` and sheets ready, never exported or rendered; the dog's shape has not been seen yet |
| Paper Crowd (Genjutsu) | `paper_crowd.py`, `cutout.py`, `tex6.py` written, never run. Order: `r.ps1 cutout x`, `tex6.py paper_crowd`, export |
| Hanging Scroll b | not started; comes last, in this same look, stamp with an own abstract mark |
| `progress/class-skills/round-2b.jpg` | not made; `overview.py` here is still the old round 1 copy |

**Next step per skill:** `r.ps1 <skill> export`, `count.py <skill>` (at most about 20 parts at once, 4 emitters), stills `r.ps1 <skill> render name=a pct=60 spp=12 "frames=.."` with `sheet.py`, look and improve, then `film.ps1 <skill> <peak> <20 frames>` (Paper Door: 45 frames in 2.5 min plus stills), text in `buildmd.py`, `r.ps1 check check`, look at `out/strip.jpg` (taken from the mp4), own row in CLASS-SKILLS.md.

**Wishes of the main agent for the rest:** Second Heart and Shed Skin small and close to the body; Chalk Dog and Paper Crowd light and playful; Moth Lantern quiet; different rhythms. Violet only for Genjutsu.

**Paper Door, weak points:** the enemy hides part of the ink on the slam; the panels show the street behind while they burn, not an inside; the red roof is a bit cleaner than the village roofs.
## How it is made: `vfx-models/class-vfx/round2b-src/`
- `leafstreet.py`: copy of `world-art/src/street.py` as stage. `leafstage.py`: R6 characters in the game's clothes, hair and eyes (`Actor`, looks hero, foe, pal).
- `fxkit.py`: materials as a SurfaceAppearance shows them, boxes and cords with an atlas. Everything in studs. `rkit.py`, `kit2b.py`: meshes, timeline.
- `tex3.py` (ink, door), `tex4.py` (silk light, cord, husk, moth wing, lantern). Run through `tools\heavy.ps1 light`.
- `r.ps1 <skill> export | render name=a pct=60 spp=12 "frames=.."`: takes and gives back `tools/blender-render.lock`.
- `timeline.json` has one number more per moment than round 1: the emissive strength (last). Not tested in Studio whether a game script may change EmissiveStrength.

## Stage for other helpers (street, light, R6 characters)
Files: `vfx-models/class-vfx/round2b-src/leafstage.py` and `leafstreet.py` (copy them or put the folder on `sys.path`; read only, please). Studs, ground at z 0, x across the picture, camera looks along +y.
```python
import sys; sys.path.insert(0, r"C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2b-src")
from leafstage import street, Actor          # starts from an empty scene: call street() first
sc, cam = street("day", lens=30, pct=75, spp=16, rt=False)      # or "dusk"; pct of 1280 x 720
hero, foe = Actor("hero"), Actor("foe")      # looks: hero, foe, pal (LOOKS in leafstage.py)
hero.pose(dict(torso=(20,0,0), armR=(-90,0,0)), loc=(-4,0,0), yaw=1.5)     # degrees; arms and legs below 0 = forward; yaw 0 looks at the camera (-y)
```
Camera used for Paper Door: 20 studs back, 6 high, lens 30. Materials as in Roblox (SurfaceAppearance, ParticleEmitter): `fxkit.py`.