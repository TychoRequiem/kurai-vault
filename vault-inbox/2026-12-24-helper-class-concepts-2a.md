# Class skill concepts, round 2a (Helper H, 2026-12-24)

**Status:** handed over, chat was full (464k). Bell Body is the only skill whose look was approved ("GO"). The other five have scripts and sheets only. Offline work, Studio not used.

| Skill | State |
|---|---|
| Bell Body (Taijutsu) | reworked after the GO on the shared stage; see "Bell" below |
| Stair of Air (Taijutsu) | script and sheets; poses and timing never looked at |
| Leaning Blade (Kenjutsu) | script and sheets; never looked at |
| Scabbard Home (Kenjutsu) | script and sheets; never looked at |
| Trade with the Bolt (Ninjutsu, `trade_bolt`) | script and sheets; never looked at |
| Breath Out (Ninjutsu) | script and sheets; never looked at |
| Hanging Cut b (Kenjutsu) | not started; last in line, in the new look |

## Asked by the main agent (GO message)
- Same stage as 2b. No drawn rings. Dust: few, large, soft, low rolls. Swords: the blade and the body do the work, not big glowing shapes. At most 4 emitters, about 20 parts visible.
- Bell: see-through at the blow, solid before and after; hit, stillness, tone, flung back; breaks in thick bronze pieces.
- Film 960 x 540, 15 fps at real speed, no ray tracing, stills at full size. Over 15 minutes: only a sheet of 20 moments and a peak.

## How it is made: `vfx-models/class-vfx/round2a-src/`
- `<skill>.py`: meshes, timeline, poses, camera. Metres; `rkit.py` turns them into studs.
- `leafstage.py` (stage and `R6`), `leafstreet.py`, `actors.py`: copied from round 2b by `setup2.py`. `setup.py`, `leafvillage.py`, `dress.py`, `looktest.py` belong to the first stage and are no longer needed.
- `c2b.py`: dust (`roll`, `dust`, `plume`), blows, bits, R6 poses. `blade.py`: the player's sword and scabbard, film only.
- Sheets: `python tex.py <skill>` (`paint.py`, `paint2.py`, `paint3.py`).
- `look.ps1 <skill> "frames" -cols 3 -w 620 -pct 55`: export, stills, `out/x_<skill>.jpg`. `batch1.ps1` does this for all five.
- `full.ps1 <skill> <file-name> <peak frame>`: export, film, peak, sheet, and `out/strip.jpg` taken from the finished mp4.
- `r.ps1` takes and gives back `tools/blender-render.lock`.

## Pitfalls
- Arms: `armL` z below 0 and `armR` z above 0 turn inwards.
- R6 is one mesh per limb, so arms easily stick out of things: check every pose.
- See-through parts are sorted by the middle of their box (as in Roblox): split big round shapes in a front and a back half.
- `timeline.json` samples 30 moments a second; the film shows every second one.
- Emitters named `dust_1`, `dust_2` are meant as one emitter that fires more often; the counts from `buildmd.py` and the export line count them apart. Not all share the same settings yet: check per skill.

## Still to do
1. Look at `out/x_<skill>.jpg` for the five, fix, then `full.ps1`.
2. `buildmd.py` still holds the texts of round 1: write the texts of these skills, run it.
3. `check.py` (import into an empty scene) reads all skill folders; not run for 2a.
4. Hanging Cut b. Overview `progress/class-skills/round-2a.jpg` (`overview.py` still holds round 1). Own rows in `CLASS-SKILLS.md`.
