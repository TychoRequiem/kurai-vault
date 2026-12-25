# Kurai JutsuFX | 2026-12-21

PICKS.jpg shows the seven Intelfy posters. Each PNG is an unchanged 1024 x 1024 RGBA sheet with 8 x 8 frames. No external runtime.

| Element | Intelfy ID and file | Ball | Stream | Wall |
|---|---|---|---|---|
| Fire | 122 Torch Flame / flame.png | flame envelope and wake | widening jet and contact fire | upward flame line |
| Fire | 2275 Burnt Pine Fireball Shock / blast.png | explosion and pressure wave | | |
| Fire, Wind, Earth | 896 Wildfire Smoke Rolling / smoke.png | dark wisps or dust | edge smoke or moving dust | collapse or base dust |
| Wind | 168 Wind Gust / gust.png | swirl and slash burst | gale with moving hoops and leaves | rising vortex |
| Lightning | 1630 Surge Lightning Fork / fork.png | secondary arcs and impact | contact sparks | fence flashes |
| Earth | 135 Boulder Burst / rock.png | charge and impact chips | procedural slate spikes + 896 | procedural slate slabs + 896 |
| Water | 126 Crown Splash / splash.png | spray and crown | jet and contact spray | curtain and collapse |

Each element charges with its main sheet. Native beams, parts and small default particles supply cores, branches, rings, debris and sparks. Lightning uses white over yellow with an amber stream accent.

## Client integration

Import JutsuFX.luau as ReplicatedStorage.Kurai.JutsuFX. Replace each entire IMG value with the uploaded texture URI before requiring. Preload runs once on require. Keep existing remotes and mechanics. Map payloads locally, since Studio hooks were outside this brief.

Call JutsuFX.play(element, form, phase, data) once per phase. Element accepts Fire/Wind/Lightning/Earth/Water or 1 through 5. Form accepts Ball/Stream/Wall or 1/2/5. Positions are world Vector3 values, distances in studs, duration in seconds. Each call returns a disposable Folder. Destroy it on cancellation.

- charge uses origin at the hands for 0.2 s.
- projectile uses origin, target and actual flight duration. Linear visual path only.
- stream uses origin, target and duration. Pass ground endpoints for Earth. Aim is sampled once.
- wall uses origin at base center, direction as facing normal, width, height and duration. Defaults are 16 by 9 for 3 s.
- impact uses position at contact and optional ground at floor level. Stream and Wall already include sustained contact or collapse, so their impact adds only flash and ring.

Use actual timings. Do not replay sustained phases per frame. Emitters per Ball are 1 charge + at most 3 flight + 3 impact, with charge expired before launch. Stream uses at most 5 and Wall at most 3 concurrently. Configured counts and rates target under 150 live particles. Runtime counts and visual alignment remain unmeasured.

Local checks passed for Luau compilation, seven IMG references, PNG integrity and restricted runtime strings. Inspected every sheet and the poster contact sheet. No Studio access, uploads or in-game verification.
