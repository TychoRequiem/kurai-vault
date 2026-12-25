---
tags: [vfx, jutsu]
status: installed in main, not saved, not published
updated: 2026-12-25
---
# Better small particles for the new jutsu (ZonitoVisuals)
Pictures (NOW on top, NEW below): `progress/jutsu/zonito-dust.jpg`, `zonito-dust-night.jpg`, `zonito-crumbs.jpg`, `zonito-drops.jpg`. Ids and uploaders: `vfx-textures/zonito/used.md`.

**Changed** (tag KuraiZonito; emitters and counts are the same as before)
- `InkFX`: `SHEET` puffA 15483343964, puffB and billow 11866794293, curlA 16867399811; new `stones` 14305019062 and `drops` 16866015361; curlB and curlC gone (one picture does all curls). Table `LOOK`: size, fade, half as orange. Table `GRAIN`: `kind = "crumb"` or `"drop"` for `FX.flecks`.
- `InkView`: Earth Wall (up, hit, down) uses these curls and crumbs. `InkRock`: crumbs behind the thrown stone. `InkWater`: all loose drops.

**Kept, and why**
- `rockDust` (Stone Spike, thrown stone, Rising Thorns): three rounds, new ones were too dark, too pale or sooty; the old soft dust is better.
- `dustA/B` (used by Sliding): already good. Wind's flecks: thin cuts fit wind. Tongue of Flame embers: hidden in the fire, no difference to see. Lightning: not touched.
- `fpuff`, `fcurl`, `wspray`, `wcrash`, `wpuff`, `wcurl`: no script uses them any more, yet they are loaded and kept on every player. Taking them out saves memory; not done.

**Undo:** `ServerStorage.KuraiCombatOld.InkFX / InkView / InkRock / InkWater _zonito_2026-12-25`, put back all four together. Local: `jutsufx/ink/*_zonito_2026-12-25.luau.bak`. The local InkView had missed main's `d.sink`; it equals main again.
**Test:** `jutsufx/ink/zonito/dust_test.luau` (needs `preview.luau`), pictures with `sheet.py`. After the install all ten jutsu ran in the slow preview without errors; wall also on sand.
**Weak points:** dust is still cut off straight where it meets the ground (as before); a dark rim shows at its very end; drops are small, seen only from nearby. The wall's hit was only looked at with an earlier round.
**Not checked:** play test, speed, whether the pictures load in Leaf, Sand and Mist, picture sizes (plugin sheets, could not read them), River Jet's drops (ran, not looked at), water ball and thrown stone at night.