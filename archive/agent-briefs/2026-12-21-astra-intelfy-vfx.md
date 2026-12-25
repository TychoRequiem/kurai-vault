Remake the VFX of the basic elemental jutsu in Kurai: The Return using the Intelfy VFX library. The owner asked for a BUILT version: build it fully; the owner approves by watching the clips. Mechanics (damage, timing, hitboxes, range, cooldowns, costs) stay exactly as they are; only visuals change. Be token-lean; updates are visual.

READ FIRST (narrow): AGENTS.md (backups, edit method, verify-your-output, no Lighting, no publish, playtest cleanup).
Skill: C:\Users\matvo\.claude\skills\intelfy-vfx\SKILL.md, references\api.md, references\roblox.md. Run `python -I C:\Users\matvo\.claude\skills\intelfy-vfx\scripts\vfx.py ...` with env INTELFY_VFX_SEARCH_CONTEXT=0. Rate limit 10 requests/min: batch, use --limit, cache in C:\Users\matvo\.cache\intelfy\<id>\. Skip the update check. Send only short effect descriptions to the API.
Style: vfx-textures\reference\owner-picks\NOTES.md (anime/cel; Lightning is YELLOW: white core, yellow, amber rim).

SCOPE: Fire, Wind, Lightning, Earth, Water x Ball (projectile + impact), Stream, Wall.
Studio MCP: instance 0859ca10-133b-411b-92dc-e46b3725b57c (Kurai, Team Create). NEVER use instance 34e55d10 (TOG reference file).
Current VFX: server ServerScriptService.Kurai.Abilities.Jutsu.BasicVFX (TEX table + V.* per form); client StarterPlayer.StarterPlayerScripts.BasicVFX -> ReplicatedStorage.Kurai.BasicVFX.listen(). Read with grep + line ranges.

STEPS
1. Pick the best Intelfy effect per element+form (flipbook for impacts/flashes/smoke; native3d for walls/ground where it fits; prefer tintable). Make ONE contact sheet of the picks' posters -> progress\jutsu\old\intelfy-picks.jpg; look at it before building.
2. Before inserting any Intelfy runtime module (FieldFX/ReliefFX...), grep it for HttpService, require(<number>), loadstring, getfenv. If found, don't use it; report.
3. Upload needed flipbook PNGs with Studio upload_image (serve the folder via `python -m http.server 8765 --bind 127.0.0.1 --directory <dir>`, stop it after). Add ids to vfx-textures\ASSET-IDS.md under one "Intelfy" section.
4. Wire into BasicVFX. Back up first: ServerStorage.KuraiCombatOld.BasicVFX_preIntelfy_2026-12-21 (+ client module likewise). Tag edits `-- KuraiIntelfy 2026-12-21`. Client-side playback, preload once, Debris cleanup, modest particle counts. Keep old visuals as fallback if an asset fails.
5. Verify: playtest; cast each element x form via ReplicatedStorage.Kurai.Remotes (CastMode:FireServer(true); Sign:InvokeServer(elem); Sign:InvokeServer(form); Release:InvokeServer(aimPos,0); elements 1 Fire 2 Wind 3 Lightning 4 Earth 5 Water; forms 1 Ball 2 Stream 5 Wall; showcase attribute KuraiDevAllNatures=true on the player). Screen-capture the FIRST cast before doing the rest; spot-check every ~5. Record one short clip per element (video_capture Client) -> progress\clips\intelfy-<element>.mp4, framing caster and target; verify one frame with ffmpeg. Reset everything after (attribute, class Taijutsu, dummies removed, playtest stopped). No console errors from your code.
6. One note: vault-inbox\2026-12-21-astra-intelfy-vfx.md (<=20 lines: picks with Intelfy ids, Studio paths, backups, asset ids, open issues) + one index line in vault-inbox\_inbox-index.md.
Final message <=8 lines.
