# PvP moves, group F (helper, 25 December 2026): 14 Clone Technique and 16 Breaker Palm, both filmed
How it works: [[2026-12-24-helper-pvp-moves]]. Studio clean, lock free, nothing saved or uploaded, no game scripts changed.
- **14 Clone Technique: done**, `progress/pvp-moves/14-clone-technique.mp4` (with the enemy's view). Module `studio/CloneTechnique.luau`, `roblox/clone_technique/build.md`. The straw film is in `progress/pvp-moves/old/`, `StrawDouble.luau` untouched.
- 14, times on the dummy. "Free" = their own punch is over; "sees you" = 0.35 s smoke + 0.25 s reaction:

| Test | They hit the clone | Your punch lands | before free | before they see you |
|---|---|---|---|---|
| runs at you, 12 studs | 0.21 s | 0.56 s | 0.07 s | 0.25 s |
| runs at you, 20 | 0.32 | 0.63 | 0.09 | 0.28 |
| runs at you, 30 | 0.43 | 0.75 | 0.09 | 0.28 |
| stone at 15 / 25 / 30 | 0.23 / 0.31 / 0.42 | 0.62 / 0.84 / 0.97 | - | 0.21 before / 0.28 and 0.30 AFTER |
| chased at 6 / 9 / 12 | goes up at 1.10 | - | - | they are 35 / 34 / 11 studs away |
| blocks | clone goes up on them at 0.44 | on the guard | - | - |

- 14, no hidden stun needed: without the stuck fist the punch still lands in time, but with only 0.06 to 0.15 s to spare.
- 14, weak: whoever blocks blindly after their own punch can still stop you when there is lag; against a stone from 25 studs it only buys time; a throw that starts late hits you; the small puff gives the trick away; the fading smoke has a slightly dark edge. Smoke time 0.35 s is my choice, read from the enemy's view (covered from about 0.5 to 0.9 s).
- **16 Breaker Palm: done**, `progress/pvp-moves/16-breaker-palm.mp4`. Same rules and numbers as in group E; all eight shots gave the expected result. Dust of stamp, flight and skid is now torn dust from the library. The first version hid the blow, so the stamp dust was made smaller and all shots filmed again.
- 16, weak: two punches break the held palm only 0.13 s before it lands (lag); stamp dust still covers the caster's legs for a moment.
- **`Harness.luau` has a new function `H.filmClock`** (backup `Harness_before-group-f_2026-12-25.luau.bak`): keeps particles at the right age on film at any frame rate, so no `AGE` trick. Only 14 and 16 use it. The older films were made with `AGE = .5` for 9 pictures a second; Studio now runs at about 15, so filmed again their dust would fade too early.
- Pictures used: `vfx-textures/zonito/used.md`.
- **Not checked:** real playtest, two players, lag, slopes, walls, whether both pictures load in the villages.
- **Next step:** owner looks at both films; then 15 Needle Rain. The torn dust fits 6 Heel Drop (`f.ring`, `f.puff`) too.