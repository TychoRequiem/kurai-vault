# PvP moves, group A (helper, 25 December 2026)
Moves 8, 1, 3, 7 on the dummy in main's Studio editor. Films and strips in `progress/pvp-moves/`. How it works: [[2026-12-24-helper-pvp-moves]].

- **8 Stone Kick-up, new landing: done.** `08-stone-kick-up.mp4` (old one: `-old.mp4`). Whoever is thrown up turns upright on the way down, lands on the feet with one hand down, 0.35 s end lag, 0.20 s up into the stance. Shared for every launching move: `H.landing(W, x, o)` in `Harness.luau`. Hits in the film: still 20, sideways 20 and 14, away 10. Timing, reach and hit area not touched.

**Tools added:** `studio/look.py` (contact sheet of a test, with crop). Caster in the look `flak_dark`.- **1 Skipping Stone: done.** `01-skipping-stone.mp4`. Hits 10, 20, 30 studs still, sideways, away. Misses who reacts to the wind-up. The enemy no longer falls flat: catches itself on the hands. Stone bigger and lighter. Weak: small at 30 studs.
- **3 Wire Snap: done.** `03-wire-snap.mp4`. Hits 10, 20, 30 studs still, sideways, away. Misses who reacts to the wind-up. Wire thicker, lets go after the pull. Weak: at 5 studs the enemy stands half behind you on the screen.
- `studio/lock.ps1` takes the Studio lock; start a test only after it says MINE. (My test ran over the leaf42 lock once, 09:19:50 to 09:21:10; everything was put back and main was told.)
- **7 Thunder Step: done, blue.** `07-thunder-step.mp4`. Hits still 10, 18, 30, sideways 10, 18, 28, away 10, 18. Misses away 26, still 36. Beaten by a block on the second beat (0.08 s to spare) or an early dash (new rule: breaks beyond 22 studs). Lightning colours in one place: `H.BLUE` in `Harness.luau`, the same as the game's own ([[2026-12-25-helper-blue-lightning]]).
- Open: the film throws the view round after the flash; in the game nothing does that yet. Needle Rain must use `H.BLUE` and the blue ids.
- `Harness.luau` now also has: `react = "jump"` and `"block"`, `tell` (another first thing to react to), `H.turn`, `W.flick`, `H.crouch()`. Guard pose changed after the last test, not looked at yet (test dummy only).
- Nothing saved, uploaded or left in the place; no game scripts changed.
