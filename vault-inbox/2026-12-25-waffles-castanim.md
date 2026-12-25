# Smooth cast animations for all jutsu (25 December 2026, for SmexyWaffles: "smooth all jutsu animations please"). IN MAIN, tested, approved by SmexyWaffles
Film `progress/jutsu/casts-smooth.mp4` (SmexyWaffles' PC): all 22 new jutsu one after the other.
- **Changed in main:** `ServerScriptService.Kurai.Abilities.Jutsu` (57,098 -> 57,272, only `playAnim`) and its `InkJutsu` (20,958 -> 22,318, tag KuraiSmoothCast, all ten Moves). Made by `jutsufx/ink/storm-new/SmoothCasts.luau` out of the live texts.
- **Undo, both together:** `ServerStorage.KuraiCombatOld.Jutsu_smoothcast_2026-12-25` and `InkJutsu_smoothcast_2026-12-25` (text only; the first one was saved without its children).
- **New jutsu (`strike` in InkJutsu):** the arm draws back, swings and is at the clip's release pose the moment the jutsu leaves the hand; holds as long as it lasts; fades out in 0.35 s; whoever is hit halfway sinks out of the pose. `RELEASE` says per clip where the swing lies. A new Move uses `strike(char, clip, wind-up)`, then `hold()`, `go()` or `stop()`, no longer `Core.playAnim`.
- **Older jutsu (`playAnim`):** their effect leaves at once, so no wind-up; blend in 0.05 -> 0.12 s, out 0.15 -> 0.32 s, and an earlier cast no longer cuts off a later one of the same clip.
- **Measured** (largest sudden change in how fast the right arm turns, degrees per 1/60 s): 19 new jutsu on average 54 -> 13, every one lower; four older ones 58 -> 17.
- **Tested** (dummies, old against new in the same run): the same damage for all 22 and five older ones (fire differs by burn ticks, Breaking Sky is random). In the last run Earth Wall stood in the way of the five casts after it; checked again without it: 15, 18, 15, 22, 14 with old and new script.
- **Not touched:** clips, waiting times, damage, range, handsigns, clan jutsu, class abilities.
- **Not checked:** real players, casting while running or jumping, being hit halfway, lag. Place not saved by hand, not published.
