OWNER ADDITIONS (override anything below):
1. NO Parts for anything except Earth rocks. Fire, Wind, Lightning, Water must be pure VFX: ParticleEmitters with Intelfy flipbooks, Beams, Trails. Invisible 0.05-stud anchor parts for attachments are fine; visible Neon parts/balls/blocks are not. Only exception: an Intelfy native3d model that is genuinely high-detail.
2. The game effects must look like the Intelfy previews. Use the flipbooks big and prominent (they ARE the effect), not as small accents.
3. YOU also import it into Studio when the code is done (this replaces the "NO Studio" line, but still no playtests/recording; Claude records). Studio MCP instance 1d39abe8-f9a3-4889-a210-57a94bc277b5 only.
   - Upload PNGs with the Studio upload_image tool: serve jutsufx\v2 with python -m http.server 8765 --bind 127.0.0.1 --directory <dir> in the background, upload, then stop the server. Fill the IMG ids in jutsufx\v2\JutsuFX.luau. Add ids to vfx-textures\ASSET-IDS.md under "JutsuFX v2".
   - Insert the module: HttpService can't reach localhost, so write the module (and any .rbxmx models) into Studio's content folder: <RobloxStudioBeta.exe dir>\content\kurai\ (wrap the module as an .rbxmx ModuleScript with the source in a CDATA ProtectedString), then in execute_luau (Edit): game:GetObjects("rbxasset://kurai/<file>.rbxmx"), loadstring-check the source, and set ReplicatedStorage.Kurai.JutsuFX's Source via ScriptEditorService:UpdateSourceAsync (back up the current one first to ServerStorage.KuraiCombatOld.JutsuFX_v1_2026-12-21). Models go into ReplicatedStorage.Kurai.JutsuFXAssets.
   - Do NOT wire it into the jutsu scripts; Claude does that after the owner approves.
REDO COMPLETELY: jutsu VFX module for Kurai: The Return. The owner rejected v1 (jutsufx\JutsuFX.luau): too small, weak, blocky. Start a NEW file jutsufx\v2\JutsuFX.luau. Don't reuse v1 code or picks. NO Studio (no playtests, uploads, edits): Claude imports and records it.
Goal: BETTER QUALITY, not more dramatic. Clean, readable, polished, layered, well-timed, like a top Roblox anime game. Be decisive: at most 2 Intelfy searches per effect, take the best and move on. Aim for ~15-20 minutes.

Intelfy: `python -I C:\Users\matvo\.claude\skills\intelfy-vfx\scripts\vfx.py search|info|fetch` (env INTELFY_VFX_SEARCH_CONTEXT=0, 10 req/min, cache C:\Users\matvo\.cache\intelfy\<id>\). Flipbooks (8x8 1024 PNGs) and native3d .rbxmx models are both allowed; grep any .rbxmx/runtime for HttpService, require(<number>), loadstring, getfenv and skip it if found. Put the files you use in jutsufx\v2\.

API (same as v1): JutsuFX.play(element, form, phase, data) -> Folder. element Fire/Wind/Lightning/Earth/Water or 1-5; form Ball/Stream/Wall or 1/2/5; phase charge|projectile|impact|stream|wall. data: origin (hands, or caster root for caster-centred wall variants), target, position, ground, direction, duration, width, height. Client-only, Debris cleanup, preload once. IMG table with 'rbxassetid://PENDING_<file>' (Claude fills ids). For .rbxmx models reference them as ReplicatedStorage.Kurai.JutsuFXAssets.<Name> (Claude imports them there).

EFFECTS (mechanics unchanged; visuals only):
- Ball (all): 0.2 s charge at the hands, a solid readable projectile with a trail, impact = flash, main burst, ground ring, debris/smoke.
- Stream (all): continuous core with motion, edge particles, contact splash/sparks at the target.
- Wall variants (owner picked):
  Fire = flame wall: tall flames erupting along a line, embers, collapses into smoke.
  Water = water wall: rising curtain/wave with foam lip and droplets, collapses in a splash.
  Earth = stone wall: rock wall bursting up with debris + dust ring, crumbles.
  Lightning = LIGHTNING ARMOUR: the caster's body flares with yellow arcs and sparks (white core, yellow, amber rim) for the duration, with a burst when it starts and ends. Centred on data.origin (caster root).
  Wind = VACUUM DOME: compressed air bubble around the caster with spinning slash streaks and dust at the base; pops at the end. Centred on data.origin.
- EARTH: never blocky, never grey by default. Sample the ground under data.origin with one downward raycast (exclude player characters): use its colour and material (terrain: Terrain:GetMaterialColor; grass/leafy grass -> soil Ground with a brown lerp). Rocks must look like natural irregular rocks: clusters of rotated Wedge/CornerWedge parts of varied size, or an Intelfy native3d rock model tinted to the ground colour. No plain box slabs.
- Lightning is YELLOW (white core -> yellow -> amber rim).
BUDGET per cast: <=6 emitters, <=150 particles alive. Sizes readable at 25-30 studs.

CHECK before finishing: luau syntax sanity (balanced blocks), every IMG key used exists, no `--` comment inside a call/table. Make jutsufx\v2\PICKS.jpg of the posters and look at it. Write jutsufx\v2\MANIFEST.md (<=25 lines). Final message <=6 lines.
