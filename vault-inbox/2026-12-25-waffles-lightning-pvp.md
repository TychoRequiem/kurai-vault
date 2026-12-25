# PvP moves Thunder Step and Needle Rain in the new lightning look (25 December 2026, for SmexyWaffles). BUILT, NOT RUN YET, NOT IN THE GAME
Waits for a playtest slot agreed with Tycho.
- **Look:** `jutsufx/ink/storm-new/InkStorm.luau` (client, same shape as the other Ink modules; own copies of the few InkLightning tools it needs; only pictures and sounds that Thunderbolt and its family already use, nothing uploaded).
- **Rules:** `jutsufx/ink/storm-new/Moves.luau` (`Moves.Flash`, `Moves.Rain` for InkJutsu), numbers from `vfx-models/pvp-moves/MOVES.md` 7 and 15. Thunder Step: 30 studs, strikes 0.34 s after passing, 10 damage, breaks beyond 22 studs. Needle Rain: 5 needles, 0.22 s apart, each spot crackles 0.45 s ahead, radius 3.5, 7 damage each.
- **Test:** only inside a playtest, with a patched copy of the jutsu script; no live script is changed. The old yard (`vfx-models/pvp-moves/studio/Harness.luau`) changes the shared place, so not used.
- **To make them real moves** somebody has to add: the two functions in InkJutsu, two rows and a way to cast them, `InkStorm` in InkView's list. Not decided; the other PvP moves are not in the game either.
