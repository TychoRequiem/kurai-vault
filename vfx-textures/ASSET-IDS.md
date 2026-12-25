# Uploaded VFX textures (2026-12-20)

All sheets are greyscale with alpha, 1024 px, `FlipbookLayout = Grid4x4` (16 frames). Tint them per element with the emitter's `Color`.

| Sheet | Asset id | Mode | Look |
|---|---|---|---|
| flame_burst | rbxassetid://109355954779176 | Loop | Rising flame tongues with a white-hot core and embers |
| energy_orb | rbxassetid://96751514756574 | Loop | Swirling energy shell around a bright core |
| impact_burst | rbxassetid://74930058927775 | OneShot | Radial spiky burst that fades |
| shockwave_ring | rbxassetid://95114319688442 | OneShot | Expanding ring with a thin inner ring |
| stream_flow | rbxassetid://74021439034799 | Loop (atlas) | Flowing horizontal streaks. For Beams, use a strip or tile it. |
| smoke_puff | rbxassetid://116479006303783 | OneShot | Billowing smoke or dust that grows and fades |

Source: `vfx-textures/src/render.py` (Blender 5.3 headless).

## v2: cel style, following the video pipeline (`v2/`, `src/render_v2.py`)

All sheets are Grid4x4 except jet_strip. Suggested Lifetime is about 0.67 s (16 frames at 24 fps).

| Sheet | Asset id | Mode |
|---|---|---|
| fire_tongues | rbxassetid://131391921637712 | Loop |
| energy_core | rbxassetid://120562615840818 | Loop |
| impact_star | rbxassetid://106447772753398 | OneShot |
| shock_ring | rbxassetid://113646685371421 | OneShot |
| jet_strip (1024x256, Beam) | rbxassetid://119204576696191 | Wrap |
| smoke_cel | rbxassetid://85302075080359 | OneShot. Tint it dark, LightEmission 0. |
| lightning_bolt | rbxassetid://133142114750987 | Loop. Lifetime 0.3–0.5 s. |
| ground_spikes | rbxassetid://77651767776657 | OneShot. The base sits on the bottom edge. |
| wind_slash | rbxassetid://111269305463101 | OneShot |
| water_splash | rbxassetid://132047298894365 | OneShot. The base sits on the bottom edge. |

## Intelfy
- 126 Crown Splash rbxassetid://124476219639599
- 1614-Flare-Lightning-Starburst rbxassetid://98536818915515
- 135-Boulder-Burst rbxassetid://81007002575913
- 1726-Fog-Vortex-Funnel rbxassetid://118894242210937
- 129-Geyser rbxassetid://121091900362354
- 2271-Burnt-Pine-Fireball-Bloom rbxassetid://126839057934510
- 123-Fire-Wall rbxassetid://110071724965193

## JutsuFX 2026-12-21
- Intelfy 145 Flamethrower 8x8 - 77664407486875

## JutsuFX 2026-12-21 (Intelfy 8x8 flipbooks, jutsufx/)
flame 121790304013388 · blast 130820497648267 · smoke 81061447493808 · gust 124067292400686 · fork 96093158755894 · rock 81007002575913 · splash 124476219639599


## JutsuFX v2
fire 90274591299431 | wind 127675455953687 | bolt 93746346907271 | smoke 127970532184515 | water 89628884077837 | blast 128259036060802

## JutsuFX v3
Edit PreloadAsync callbacks, raw IDs and configured ParticleEmitters, 2026-12-21
- fire 85694879039927 Grid4x4 Success
- bolt 124585657502296 Grid4x4 Success
- water 97385612876957 Grid4x4 Success
- blast 79419301578208 Grid4x4 Success
- fork 98338719545498 Grid4x4 Success
- gust 137151554592807 Grid4x4 Success
- splash 127056762872987 Grid4x4 Success
- rock 92977677076170 Grid4x4 Success
- wind 127675455953687 Grid8x8 Success
- smoke 127970532184515 Grid8x8 Success

## rvfx (R button: chakra dash, substitution), 2026-12-23, module KuraiCombatFX.KuraiRVfx
- smoke_burst 120453137530035 Grid4x4
- wisp 137996832049832 Grid4x4
- leaf 76718527525236 Grid4x4
- splinter 119608564251448 Grid4x4
- ribbon 79208038021201 (128x1024, trail runs along the height: top = body, bottom = tail; file ribbon_v.png). Not used any more: 132272046432292, 124603042211285, 83355429810407
- ring 134820122403523
- log model 110087343809177 (mesh 140653826039320), colour 78241318332378, normal 96405016402881
