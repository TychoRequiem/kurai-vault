# Rain with depth on the main menu (2026-12-23, agent menu-rain)

![[menu-rain-2026-12-23.jpg]]
Clip: `world-art/menu-rain-2026-12-23.mp4` (recorded 5x slower and sped up: Studio ran at 9 fps in the background, so embers, lanterns and rain run at real speed, 30 fps).

- **Script:** `ServerScriptService.KuraiPlayers.LoadMenu.Load.Rain3D` (new) + 3 small edits in `Gritty` (old flat rain and rings out, module in, stop at `Destroying`). Tag `KuraiRain3D 2026-12-23`. Copy of the source: `ui-v3/menu3d/Rain3D.luau`.
- **How:** 182 drops + 82 rings/splashes/bouncing drops as 3D pieces in two ViewportFrames with the camera of `menu_scene.py`: one behind the character, one in front. Tweens move them, no per-frame script. Not in the world: Lighting's blur (size 1), saturation 0.21 and bloom would change the picture.
- **Tuning:** `LAYERS` (count, distance, clear), `SOUND` 0.11, wind in `fall`. `GROUND` = where the picture has water or stone: redo it if the picture changes.
- **Textures:** `vfx-textures/menu_rain.py` -> streak 73527322491250, soft 85042570171538, ring 129182754937279, splash 125962736144351, mist 110212735107608 (unused first ring 86294112451866).
- **Backup:** `ServerStorage.KuraiCombatOld.Load_rain3d_2026-12-23`.
- **Tested:** play mode 1425x764 and the menu in a 4:3 frame; menu removed by the server + LoadCharacter: no menu, no sound, camera normal; a fake SpawnFade pauses rain and sound. Picture before/after identical (median difference 0).
- **Cost (Studio, CPU):** old rain +0.15 ms per frame; new +0.45 ms plus about 25 us per ms of time for new drops = about 0.9 ms per frame at 60 fps (calculated from 9 fps measurements).
- **Open:** real fps/GPU cost and hearing the sound (no sound played in Studio in the background, not even a built-in one); AutoPlay in a village; ultrawide.
- **Saved:** main v1022 (by the fixes agent, together with the wipe and Sell Ore changes). Package KuraiPlayers not published.
