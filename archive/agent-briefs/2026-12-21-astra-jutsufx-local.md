OVERRIDE (owner): NO Studio at all - no playtests, no recording, no uploads, no Studio edits. Only MAKE the VFX locally; Claude imports it.
Deliver in C:\Users\matvo\Documents\Claude Game\jutsufx\ : fetched Intelfy assets per effect (flipbook PNGs and/or native .rbxmx models), plus ONE Luau ModuleScript source JutsuFX.luau that plays every element x form from the descriptions below (API: JutsuFX.play(element, form, phase, data) with phase charge|projectile|impact|stream|wall; textures referenced via a table IMG = { name = 'rbxassetid://PENDING_<file>' } so Claude fills ids after upload), and MANIFEST.md (effect -> Intelfy id -> files -> how it's used). Then make one contact sheet jutsufx\PICKS.jpg of the chosen posters and look at it. Keep it within ~15 minutes.

REMAKE FROM SCRATCH: basic elemental jutsu VFX in Kurai: The Return. Owner did not like the previous result. Do NOT reuse or look at the old visuals (old TEX table, old V.* effect code, vfx-textures v1/v2 sheets, owner-picks, earlier Intelfy picks). Inputs are ONLY the descriptions below + the Intelfy VFX database. Mechanics (damage, timing, hitboxes, range, cooldowns, costs, signals) stay exactly as they are.
Bar: front-page Roblox anime battlegrounds quality, good enough for a Twitter promo clip.
Be DECISIVE and FAST: at most 2 searches per effect, take the best match, move on. Don't scour the library.

Studio: instance 1d39abe8-f9a3-4889-a210-57a94bc277b5 (Kurai). No other instance. Read AGENTS.md first (edit rules, backups, verify-your-output, no Lighting, no publish, cleanup).
Intelfy: `python -I C:\Users\matvo\.claude\skills\intelfy-vfx\scripts\vfx.py` (search/info/fetch/install), env INTELFY_VFX_SEARCH_CONTEXT=0, cache C:\Users\matvo\.cache\intelfy\<id>\, 10 req/min. Grep any runtime module for HttpService/require(<number>)/loadstring/getfenv before inserting; skip if found.

STATE: a previous run may have partly wired Intelfy effects into ServerScriptService.Kurai.Abilities.Jutsu.BasicVFX / ReplicatedStorage.Kurai.BasicVFX. Backups exist in ServerStorage.KuraiCombatOld (BasicVFX_preIntelfy_2026-12-21). Keep the hook points (how the server tells clients to play an effect and with what data); replace ALL visual code with a new, clean visuals module (e.g. ReplicatedStorage.Kurai.JutsuFX) built only from the descriptions below. Back up current versions first as *_preRemake_2026-12-21. Tag `-- KuraiJutsuFX 2026-12-21`.

DESCRIPTIONS (each cast: 0.2 s charge-up at the hands -> main effect -> impact/finish; bold silhouettes, bright cores, high contrast, anime timing with a 1-2 frame flash on impact):
- Fire Ball: dense roaring fireball, white-yellow core, orange-red flames licking backward, ember trail and dark smoke wisps; impact = big bright explosion, shockwave ring on the ground, flying embers, rolling dark smoke.
- Fire Stream: thick flamethrower jet widening from the hands, turbulent flame body, embers, heat-smoke at the edges; scorch flashes where it hits.
- Fire Wall: wall of tall flames erupting from a ground line with a burst of embers, flickering, collapsing into smoke.
- Wind Ball: compressed spinning air sphere with white slash streaks and swirl rings; impact = radial burst of wind slashes + dust ring.
- Wind Stream: horizontal tornado/gale tunnel of white streaks and swirling dust, leaves/debris.
- Wind Wall: rising cyclone curtain of streaks, dust kicked up at the base.
- Lightning Ball (YELLOW: white core -> yellow -> amber rim): crackling electric orb with arcs jumping off; impact = bright yellow flash, forked bolts radiating, sparks, scorch.
- Lightning Stream: continuous jagged yellow bolt beam with branching arcs and sparks.
- Lightning Wall: fence of vertical yellow bolts striking the ground line, sparks and flashes.
- Earth Ball: hurled rough boulder trailing dust and pebbles; impact = rock burst with chunks flying, dust cloud, ground crack.
- Earth Stream: line of rock spikes erupting along the ground toward the target with dust.
- Earth Wall: thick stone wall bursting up from the ground with debris and a dust ring, crumbling into rubble at the end.
- Water Ball: swirling water sphere with spray; impact = big splash crown, droplets, foam ring.
- Water Stream: high-pressure water jet with spray and mist, splash on hit.
- Water Wall: rising curtain/wave of water with foam on top and droplets, collapsing in a splash.

BUDGET per cast: <=6 emitters, <=150 particles alive, Debris cleanup, preload once, client-side.
UPLOADS: Studio upload_image via local http.server 127.0.0.1:8765 (stop after). Ids -> vfx-textures\ASSET-IDS.md, one "JutsuFX 2026-12-21" section.
VERIFY: playtest; cast via ReplicatedStorage.Kurai.Remotes (CastMode:FireServer(true); Sign:InvokeServer(elem); Sign:InvokeServer(form); Release:InvokeServer(aimPos,0); elements 1 Fire 2 Wind 3 Lightning 4 Earth 5 Water; forms 1 Ball 2 Stream 5 Wall; attribute KuraiDevAllNatures=true). Build and verify FIRE first (all 3 forms): screen-capture, then record progress\clips\jutsufx-fire.mp4 (cinematic 3/4 side angle, caster + impact in frame, HUD hidden, Scriptable camera) and check a frame with ffmpeg. Then the other elements, one clip each (jutsufx-<element>.mp4), spot-checking. Reset after (attribute off, class Taijutsu, dummies removed, playtest stopped). No console errors.
NOTE: vault-inbox\2026-12-21-astra-jutsufx.md (<=20 lines) + one index line. Final message <=8 lines.

