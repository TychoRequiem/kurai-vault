# Live Wire, Storm Lance and Breaking Sky in the new lightning look (25 December 2026, for SmexyWaffles). BUILT, NOT INSTALLED, NOT RUN
Waits for a playtest slot agreed with Tycho.
- **They are in the game now** with the old effects: teachers offer them after the basic four (`JutsuService.allowed` only looks at rank and class; TASK-QUEUE 10 says otherwise). Breaking Sky only for Ninjutsu.
- **Changes three live scripts** (all in `jutsufx/ink/storm-new/`, `build_old.py`): `InkLightning` + `OldThree.luau` (look, 33,290 -> 45,256), `JutsuBook` + three rows (13,391 -> 13,929), `InkJutsu` + `OldMoves.luau` before `function Ink.run` (live text; the copy in `jutsufx/ink/` is older than the live one).
- **Numbers kept from the old forms:** Live Wire 8 x 1.5 over 0.72 s, 45 studs (now holds on to one enemy near the aim instead of a straight stream, starts 0.2 s later). Storm Lance 32.4 after 1.2 s of gathering, 140 studs, goes through people. Breaking Sky nine strikes of 8 within 16 studs, at most 3 on one person; each spot now crackles 0.3 s first. Chakra and cooldown not touched.
- No new pictures or sounds, nothing uploaded.
