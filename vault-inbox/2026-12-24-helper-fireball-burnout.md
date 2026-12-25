# Fireball v10: longer burn-out (KuraiFire10b), 24 December 2026

**Done, in main, saved as v1182. Waits for the owner's yes. Not in the package, not in Leaf, no test run.**
- **Changed:** `ReplicatedStorage.Kurai.InkFire`, `View.burst`: up to moment 25 of the hit (0.78 s) the same sheets and timing. From there a third 4x4 sheet, 16 slower moments (0.042 s each): the fire tears into ever smaller dark red shreds, its smoke thins out in the pictures themselves.
- **Lamp** (end of `View.Fly.Fire_Ember`): same curve, plus a last weak shine (14%) until 1.4 s. The halo and the separate smoke puff are unchanged.
- **Time:** before, faded as a whole from 0.85 to 0.92 s after the hit. Now red fire until about 1.3 s, all gone at 1.43 s: some 0.4 s longer.
- **New sheet:** 104369000034402 (tag g), made by `vfx-models/elemental-3d/fire_v10.py g burn` (shader before this change: `fire_v10.py.burn_2026-12-24.bak`; with burn = 0 it draws the same as before, checked on moment 25).
- **Undo:** `ServerStorage.KuraiCombatOld.InkFire_v10burn_2026-12-24`; on disk `jutsufx/ink/InkFire_v10burn_2026-12-24.luau.bak`. Disk copies `jutsufx/ink/InkFire.luau` and `v10/InkFire.luau` are the same as the installed one. `v10/make_InkFire.py` makes the old version.
- **Results:** `progress/jutsu/fireball-v10b.mp4` (19 s: three shots at real speed, then two hits 3x slower) and `progress/jutsu/fireball-v10b-30-moments.jpg`.
- **Tools:** `v10/strip.luau` can now do `_G.Strip(clock, wall, true)` = burn-out only; `v10/film.luau` loads all sheets first and films longer; `v10/cut10b.py` cuts the video and the picture; `v10/burn_look.py` shows the moments before uploading.

**Looked at:** the 16 rendered moments (3 rounds), the burn-out strip in Studio (2 rounds), flight and hit again after installing, the 30-moment picture, a strip across the whole video. Counted fire pixels in the filmed frames of each shot: no missing moment, no dip where the sheets change.
**Not looked at:** Scattering Sparks and a ball that hits nothing (same code, smaller), a real test run, other players' view.
**Open:** the reference clip ends about 0.93 s after its hit, so the last 13 moments in the picture have nothing above them ("clip has ended"); that part follows the owner's words, not the clip. The matching of the clip's moments to seconds is an estimate. In daylight the smoke around the fire looks darker than at night.
