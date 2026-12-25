---
tags: [next-week]
date: 2026-12-21
---
# Jutsu VFX — data collection (read-only pass, 2026-12-21)
Sources skimmed: v4 brief, v3 MANIFEST, v4 log (NS_V4_ names), owner-clips list, CREATIVE-QUEUE rule. Element grouping of NS_V4 names is INFERRED from names/order in the log; verify in KuraiVFX\Content\VFX.

## 1. State
- v1-v3: Lua particle kits, ReplicatedStorage.Kurai.JutsuFX (play(element, form, phase, data)); v2/v3 manifests in jutsufx\v2, jutsufx\v3; textures + ids in vfx-textures\ASSET-IDS.md.
- v4: Unreal 5.9 Niagara in C:\Users\matvo\Documents\KuraiVFX (Scripts\v4convert.py, build_fx.py); ~17 NS_V4_* systems authored; some baked/pushed to Studio (progress\jutsu\old\logs\v4_*.log/.push; e.g. v4_solarbloom pushed to Roblox content\n2r).
- Converter: C:\Users\matvo\Documents\n2r-download\...\niagara-to-roblox\scripts\n2r.py (look -> bake -> build -> push). Work dir ~\.n2r\work\v4_<name>.
- Earth rocks: vfx-models\sculta\rocks.sculta/.glb/.png (+earth.*); Rockfall's DebrisRock = 68-tri mesh.
- Reference: vfx-textures\reference\owner-clips\ (11 mp4 + REF-SHEET.jpg: earth spikes, fire explosion/slashes/flame set, 3 lightning, tornado, impacts).

## 2. Lessons
- v2/v3 were too small, too few layers, some flipbooks rendered as WHITE SQUARES (fix: PreloadAsync every id + match FlipbookLayout to grid).
- Hand-written particle stacks with Intelfy sheets looked washed out/generic vs clips; layering depth + scale were the gap, not code.
- v3 manifest: "visual timing/counts await Claude capture" — never visually verified; always capture 1 frame first (AGENTS rule).
- v4 converter limits: no ribbons, lights, distortion, post FX; mesh layers can be dropped ("Stone: its mesh can't be read" -> Faultline baked with only SmokeDark; ReadShape fails on that mesh).
- Mesh/sprite only: design with sprite+mesh emitters; cap <=8 emitters, <=200 particles per jutsu.
- film/grab/compare change Lighting: allowed since 2026-12-22, but back it up first and put it back after. `look` contact sheets are cheaper.
- Headless Unreal ~25 s/run; fine, but editor locking assets blocks it.
- Log shows many build/push loops per jutsu; batching all 11+ at once hid failures. Do one first.

## 3. Proposed 15 (build first, owner approves the result via CREATIVE-QUEUE)
Fire: Fireball [NS_V4_SolarBloom/Sunburst] ball, explosive AoE | Flamethrower [NS_V4_CinderRush?] stream cone | Flame Wall [NS_V4_FurnaceGate] wall
Lightning (yellow, white core, amber rim): Bolt Strike [NS_V4_SkyFang] sky bolt on target | Chain Lightning [NS_V4_ArcWheel] arcs between targets | Lightning Armour [NS_V4_StormMantle] caster aura
Wind: Vacuum Blade [NS_V4_GaleScythe] crescent slash | Tornado [NS_V4_Cyclone] moving funnel | Vacuum Dome [NS_V4_StillEye] dome around caster
Water: Water Ball/Dragon [NS_V4_TidePearl] projectile | Pressure Jet [NS_V4_Riptide] stream | Water Wall [NS_V4_ReefBreak] wall
Earth (rocks tinted to ground, irregular): Rock Spikes path [NS_V4_Rockfall/Faultline?] ground line | Boulder [NS_V4_Avalanche?] rolling/thrown | Stone Wall [NS_V4_Rampart] wall
Unmapped extra: Fire has 4 candidates (Sunburst, SolarBloom, CinderRush, FurnaceGate); Earth has 4 (Avalanche, Rampart, Rockfall, Faultline). Mapping of Avalanche/Rockfall/Faultline to spikes vs boulder is a guess.
Sign slots map 1/2/5 = ball/stream-type, second, wall-type.

## 4. Build prompts (next week)
### P1 — Verify v4 inventory (cheap, no build)
Read C:\Users\matvo\Documents\KuraiVFX\Content\VFX and ~\.n2r\work\v4_*\ (bake/take.json, progress\jutsu\old\logs\v4_*.log, *.push). Output vault-inbox\2026-12-2x-v4-inventory.md <=20 lines: per NS_V4_* element, baked? built? pushed? Studio path under ReplicatedStorage.Kurai.JutsuFXv4? Layers dropped? Do NOT rebuild. Limit: 15 tool calls, no image reads except 1 look sheet.
### P2 — Fire pilot end to end
Take NS_V4_SolarBloom (Fire Ball). Run `n2r.py look v4_solarbloom`, read the sheet ONCE, compare to clips alisor/SourceFedd. If undersized, scale up emitter sizes in Scripts\build_fx.py (not Lighting), rebake, build, push to Studio 1d39abe8-f9a3-4889-a210-57a94bc277b5 (Edit mode) under ReplicatedStorage.Kurai.JutsuFXv4.Fire_Ball. Accept: <=8 emitters, <=200 particles, ONE ContentProvider:PreloadAsync check all ids Success, no white squares, 1 frame checked by Claude. Never call shared.N2R.Publish. Write 5-line note only.
### P3 — Earth Faultline mesh fix + rocks
Fix "Stone: its mesh can't be read" (plugin ReadShape in ~\.n2r\plugin-5.9\Source) or swap in rocks.glb from vfx-models\sculta (irregular, <=100 tris); rebake v4_faultline; verify bake/take.json lists mesh layer + SmokeDark; tint to ground colour in Roblox via Color of the part under caster (one raycast per play). Accept: rocks visible in one look sheet; no Part-based debris other than rocks; Debris cleanup. Limit: touch only Earth files.

## 5. Open questions (owner)
1. Approve the 15-name list (esp. Earth spikes/boulder and Fire flamethrower)?
2. Is the Fire "SolarBloom/Sunburst" ball one jutsu or two (and which is dropped)?
3. Keep v4 (Unreal/n2r) path, or fall back to improved Lua particles if conversion keeps dropping meshes?
4. Target scale vs clips ("not dramatic, better quality"): how big is a Fireball relative to the player (e.g. 2x torso)?
5. Which owner clip is the top-priority reference per element?
