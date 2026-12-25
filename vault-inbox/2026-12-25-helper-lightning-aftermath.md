# Thunderbolt smaller (65%) + aftermath: test version, NOT installed (25 December 2026)
**Look at:** `progress/jutsu/thunderbolt-size.jpg` (now / 65%), `progress/jutsu/thunderbolt-aftermath.mp4` (day, night; real speed twice, then 5x slower), `progress/jutsu/thunderbolt-aftermath.jpg` (12 moments each).
Owner: "make it smaller" (no number given; 65% is the coordinator's reading) and the video "for lightning".

**Changed**
- `BIG = 0.65`: height 64 -> 41.6 studs, core and branches, crown, foot flash, lamp range, splinters. Top 30% fades out. The ground discharge keeps its width (7 stud hit area), but is lighter. Same pictures, colours, number of flashes and strike times. Hand glow unchanged.
- Added: 10 arcs from 0.2 to 1.16 s, ever smaller (two of them slower), half of them with a small tuft; 4 small stones (InkParts chip/rubble, in the ground's rock) with a thin blue trail.
- Smoke: replaces the old pale puff, does not come on top of it. Darker, lower, about 40% of its size, still 3 particles, 1.4 s instead of 1.8.

**Files** (`jutsufx/ink/real-lightning/`): `thunder.aftermath.part.luau` (change only this); `python build.py <n> aftermath` = local test, `python build.py ids aftermath` = `InkLightning.aftermath.luau`, ready to install (25,526 characters). Without `aftermath` build.py gives the same file as before. `tofilm.py` got END and CROP (optional).

**Install, after the owner's yes:** 1) check that `ReplicatedStorage.Kurai.InkLightning` still has 19,613 characters; 2) back it up to `ServerStorage.KuraiCombatOld.InkLightning_aftermath_2026-12-25`; 3) loadstring check, then write `InkLightning.aftermath.luau` with UpdateSourceAsync; 4) copy it over `jutsufx/ink/InkLightning.luau`; 5) play test. No new pictures or meshes to upload.

**Per cast** (hand glow apart; objects counted during the film, particles read from the code): 9 beams (was 6), 7 emitters (was 6), 2 lamps (was 1), 4 stones + 4 trails (new), 8 unseen parts. From the strike on 30 particles (was 25). One extra entry in the shared effects loop for 1.35 s, 4 rays for where the stones land. Nothing visible after 1.52 s, last unseen part gone at 1.63 s.

**Open**
- From far away (85 studs) the top of the bolt is visible in the sky: it thins out, but it does end there.
- By night the smoke and the stones are hardly visible, only the trails; by day the smoke is faint.
- Not checked: play test, real-time smoothness and frame rate (slow motion in Edit, sped up), slopes, roofs, buildings, sound, other radii than 7. The film has no sound and no camera shake.
- Film camera: eye 5,9,6 to 0,9,-25, worked back from the old film; matches it to about 12 pixels.
