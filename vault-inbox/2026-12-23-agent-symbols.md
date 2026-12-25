---
tags: [symbols, villages]
---
# Village symbols: one picture per village (2026-12-23)

**Change a symbol:** 1) ReplicatedStorage > KuraiSymbols > click the village, paste the new picture in Texture (white on transparent, square). 2) Paste `tools\symbols_apply.luau` in the command bar. 3) Save and publish. Do it in main and in each village, or publish the KuraiSymbols package from main and update it in the villages.

**How it works:** Decals Leaf, Sand, Mist, Cloud, Stone, Whirlpool in `KuraiSymbols`; every place that shows one has the tag `VillageSymbol` and the attribute `Village` ("Home" = this village). Client script `Start` sets the picture on events, nothing per frame.
**Follows it:** gates, hall, tower crest, shop headbands (Mist), worn headbands old and new, NPC headbands, wardrobe preview, load menu figure, HUD crest, ink mark, bounty book, map markers, health bar, loading mark, stolen headband.
**In:** main v990, Leaf v170, Mist v106 (saved, not published). Sand: not yet, waits for its publish; `tools\symbols_install.luau` with PLACE = 98054327347819, DRY = false.
**Backups:** `ServerStorage.KuraiCombatOld.*_symbols_2026-12-23`. Without backup, old default images: BountyTemplate Symbol 4907008229; Crest.VillageIcon and TOGHud.VillageIcon 84372812080359.
**Checked in Edit:** swap to a kettle and back in Mist (gate, hall, shop, NPC band, crest, ink mark); symbols on plates told apart at 10 studs after making them larger. Sheet: `world-art\symbols-2026-12-23.jpg`.
**Leaf playtest (fix agent):** loading leaf, headband front and three-quarter and after respawn, live swap (12 of 12 tagged items, read by value) ok; no symbol errors in the log. **HUD crest is not on screen in game:** the old KuraiHud and its Handler are switched off, the ink HUD has no crest. **Not checked:** bounty book, record mark, map markers, load menu figure, wardrobe band off/on, rogue scratch on a live player; main, Mist and Sand not played.
**Stays as it was:** Waterfall, Snow, Sound have no drawn symbol (old HUD icons); wave stripes on Mist cloths, sign posts, plain banners; loading screen has no Mist line (K logo).
**Watch out:** packages Main, KuraiPlayers and AppearanceHandler need `KuraiSymbols` in the place first.