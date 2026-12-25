---
tags: [jutsu-vfx]
date: 2026-12-20
---
# Handsign jutsu audit • Kurai: The Return • 2026-12-20

Place 18519811112, Studio Edit snapshot. Read scripts and inspected asset instances. No Studio edits, backups, 
playtest or publish. Visual ranking is source-based.
- J = `ServerScriptService.Kurai.Abilities.Jutsu` 1–1365
- C = `ServerScriptService.Kurai.CastingService` (separate from Services.CastingService)
- D = `ReplicatedStorage.Kurai.ClassData`
- Client = `StarterPlayer.StarterPlayerScripts.KuraiCasting` 22–28, 99–181

## Signs → cast
Z toggles casting. Keys 1–6 send Sign. M1 up sends Release(aim, holdTime). G/V/C use the separate Ability path. 
C574–576 binds remotes.
C255–363 reads ClassService.data().Jutsu (testKit().jutsu fallback), checks mode, server sign delay (StatsService, .35 
fallback, Ninjutsu first free), reparses each prefix.
First digit = revealed nature. Release alone → Forms.Flick J830–834 (6 damage, 10 chakra, 1.5s CD, small ball). 
Otherwise read one form then distinct modifiers.
After nature, 6 consumes one more digit. A trailing 6 is pending and cannot release. Examples: `4 5 1` Earth Wall 
Large, `1 6 1` Fire Dome, `2 4 6 4` Wind Spear Explosive.
D348–351 and C287–292 allow 1 mod, Ninjutsu 2. KuraiDevAllNatures bypasses reveal/class checks in C and raises cap to 
8. J1308–1312 still rejects restricted forms outside Ninjutsu after payment.
C391–487 revalidates, resolves Abilities.Jutsu, checks shared .4s gap and `Jutsu_` + sanitized identity 
(nature|resolved form|sorted resolved mod IDs). C153–162 clamps aim to 500 studs.
Cost starts with positive formPart.chakra or base.chakra. In input order multiply by each mod's mult.chakra, add its 
part chakra, apply part chakraMult/fallback. Apply jutsuCostMult, round, debit.
CD = max(form cooldown, part cooldown) + sum of max(mod cooldownAdd, part cooldownAdd). Start both CDs before 
execution.
C builds ctx.jutsu {identity, codes, nature, form, formPart, mods, modParts, advantage}, supplies ctx.value and 
ctx.modsHave, calls executor.execute(ctx) under pcall.
J749–806 buildCast resolves formPart.id → form.id → Flick. J1304–1338 checks class, looks up FORM_BY_ID, waits Delayed 
(except Trap) then Charged, runs form and optional Echo with new castId.

## Data and tuning
D309–346 Jutsu.Natures[code] = id/name/effect/values. Advantage cycle follows this list and wraps to Fire.
1 Fire area ×1.25, Burn 4s (burnDps 3 declared, J passes burntime). 2 Wind range/posture ×1.4. 3 Lightning speed ×1.4, 
stun .5s, block pierce 25%.
4 Earth speed ×.8, stagger 1s, barrier HP ×1.5. 5 Water knockback ×1.4, slow .3 for 2s.
Forms[code] = id/name/everyone/cooldown/base. Only Ball, Stream and Wall have everyone=true. Others require Ninjutsu.

|Code|Form|Base damage / chakra / cast s|CD s|Extra base fields|
|---|---|---|---|---|
|1|Ball|14 / 20 / 0|4| |
|2|Stream|12 / 25 / .4|6| |
|3|Wave|20 / 35 / .3|7| |
|4|Spear|18 / 28 / 0|5| |
|5|Wall|0 / 30 / 0|8|hp 100, duration 10|
|61|Dome|0 / 40 / .2|12|hp 140, duration 8|
|62|Clone|10 / 40 / .2|14|duration 6|
|63|Armour|6 / 35 / .2|16|duration 10|
|64|Barrage|24 / 45 / .5|12|radius 16|
|65|Trap|22 / 30 / .1|10|duration 30|
|66|SubclassForm|0 / 0 / 0|18|owned part overrides|

D331–344 `Modifiers` (called mods in ctx) use id/name/mult/cooldownAdd. Entries below give damage × / chakra × / added 
seconds.
- 1 Large 1.4/1.3/+2 size ×1.6 speed ×.8. 2 Fast .8/1/+0 speed ×1.5 cast ×.7. 3 Multiple .5/1.8/+2 count 3.
- 4 Homing .9/1.2/+1. 5 Charged 1/1.4/+1 auto ×1.8 damage, ×1.25 size. 61 Lingering .8/1.3/+2 zone 3 DPS for 4s.
- 62 Delayed 1.2/1.1/+1 waits 1.5s. 63 Piercing .9/1.2/+1. 64 Explosive 1.3/1.4/+2 radius 8. 65 Split .5/1.5/+2 count 
3 plus three impact children.
- 66 SubclassModifier 1/1/+2 plus part rules. C272–279 requires `bySubclass[subclassId]` and ownsPart for either 66 
slot.
D83–88, 280–285, 328–343 map Elementalist → Nin_Dragon/Nin_Overcharge, BattleNinja → Nin_CloneAssault/Nin_PointBlank, 
Professor → Nin_Array/Nin_Echo.
J1235–1276, 1135–1139 implement homing beast, seal array and clone assault. J778–789 handles subclass modifiers and 
passives.
J18–42 Config holds geometry, speed, range, counts, timing, defence and subclass constants. J45–76 NATURES and 
FORM_ANIM hold art, hit types and DefaultAnims names. Some numbers remain inline per form.
C477–486 ctx.value(key, fallback) reads part.values → form.base → fallback, multiplies numeric mod.mult[key] then 
part.values[key.."Mult"]. J798–801 damageOf also multiplies cast.dmgScale including jutsuDamageMult.
Watch double scaling. Overcharge and PointBlank damageMult enter both ctx.value and buildCast. Echo's .8 affects 
ctx.value before the repeat also scales dmgScale. Count uses max, not multiplication.
J doesn't consume base.cast, Fast.cast, ctx.holdTime or Professor ctx.powerMult. Charged uses Config.chargeTime 1.2s 
despite D declaring 2s. Mod acceptance doesn't guarantee a form uses the field.

## Shared art and combat
Asset paths below are relative to `ServerStorage.Jutsus.SkillTree`. J88–105 asset(path) also tries flat Jutsus 
children matching path component 2 and caches misses.
J119–205 makeVisual clones N[key] → N.ball → new Part. Strips scripts, movers and most constraints, stops sounds, 
anchors and disables touch/shadows. Collision/query default off.
Part.Shape applies only to Part. MeshParts retain their mesh. fit preserves proportions, size resizes, Models ScaleTo. 
Tint or missing prototype applies N.color/material. Otherwise source material survives.
Emitter size, beam width and light range scale with longest dimension / ref (2.5), clamped .4–3. Tiny untinted 
carriers can be hidden. Fire uses bodyTransparency .6.
Verified ball prototypes and tint materials (J45–71)
- Fire.Fireball.Fireball — Neon Part, attachments, trail, point light. Orange Neon tint.
- Wind.Vacuum Sphere.Ball — ForceField Part, beams and attachments. Pale ForceField tint.
- Lightning.Lightning Stream.Ball — ForceField Part, attachments and trail. Blue Neon tint.
- Earth.Rock Gun.Rock — Slate MeshPart, emitter and sounds. Brown Slate tint.
- Water.Water Dart.Waterball — Neon Part, attachments, trail and light. Blue Glass tint.
J246–279 impactFx clones disabled ball emitters plus N.impact descendants (Fire.Fire Burst.Emitter), emits 8–40 each, 
plays hit sound, removes holder after 3s. Earth sets impactSound to Earth.Mud Wall.
J312–459 applyHit routes through ctx.damage.damage with blockable packet, castId, stun and knockback. Parry exits, 
frontal block permits Wind extra posture or Lightning chip, Water slows on hit. BattleNinja ×1.3 within 10 studs.
P below = spawnProjectile J654–671 in workspace.Projectiles, shared step J558–650. Non-ground rays stop at world. 
Check enemy defences, sweep characters (radius + 1.5, once per projectile per target), world impact, enemy projectile 
clashes, range.
Piercing directly hits and continues. J702–725 impact does direct damage plus splash excluding hits (60% on direct 
contact, otherwise full), optional Lingering zone and Split children. Range expiry only impacts with explodeAtEnd.
J510–532 clashes use nature advantage first. Otherwise compare power (defaults to damage, Elementalist ×1.001 for 
comparison). Difference <.01 kills both, winner retains max(20%, 1−loser/winner) power and damage.
Dfn below = addDefence J673–680 in registry. J477–508, 534–540 check oriented box or spherical shell against enemy P. 
Optional onProjectile intercepts first. HP loss max(power,5) ×2 advantaged or ×.5 disadvantaged.
An advantaged killing shot continues. Otherwise projectile impacts with splash capped at 3. Break/expiry crumbles or 
fades. Class barriers join via J.classDefence J1349 onward.

## Forms in J
- **Forms.Ball 836–841** via ballLike 812–828. N.ball sphere request, nature animation. P size 2.4, speed 85, range 
120, splash 3.5. Spread/count, homing, piercing and explosive end supported.
- **Forms.Stream 843–861** BreathAnimHand. Eight growing jittered N.ball puffs .09s apart from hand, interrupted by 
stun. P speed 95, range 45, piercing, damage/8, power twice per-puff damage, optional homing. No continuous beam.
- **Forms.Wave 863–879** TornadoThrow. N.wave Wind.Whirlwind.Tornado ForceField MeshPart or Water.Water Wave.Wave 
Glass MeshPart with trail/emitter. Others request tinted 14×5×2.5 ball-derived block, transparency .35. Earth keeps 
rock mesh. Ground P speed 55, range 60, radius width/2, pierces, knockback 30, spread 25°. Skips forward world ray.
- **Forms.Spear 881–893** ThunderThrow. N.spear Wind.Vacuum Bullets.Bullet ForceField Part/SpecialMesh/trail or 
Lightning.Lightning Rod.Spike Neon MeshPart/trail/light/emitter. Others stretch untinted ball to .8×.8×6. P speed 170, 
range 140, piercing, 6° spread, knockback 14. Splash only with Explosive.
- **Forms.Wall 931–1034** ExplosiveSlamDown. See J907–929 WALL_STYLE and Mud Wall recipe below. Ground placement ≤45, 
width 24 × size, count side by side. Solid, queryable segment model. Box Dfn from extents/top, HP 100 × wallHpMult × 
size, 10s. No contact hit.
- **Forms.Dome 1036–1053** LightningStomp. N.dome Earth.Earth Rampart.Rampart Slate Part or Water.Water Prison.Prison 
textured Glass Part with emitter, else N.ball. Tinted .55 transparent sphere grows from .5 to diameter 18 in .3s at 
caster ground. Queryable, noncolliding shell Dfn, radius 9 × size, HP 140 × wallHpMult × size, 8s.
- **Forms.Clone 1131–1133**, makeClone 1056–1088, runClones 1090–1129. Stripped caster copy, nature material/color, 
≥.3 transparency, enabled ball emitters on torso, impact bursts. PivotTo chase, speed 38, acquisition 45. Direct 
applyHit every .9s within 4.5 for 6s, optional final explosive splash. No P/Dfn.
- **Forms.Armour 1143–1175** LightningStomp. Only enabled N.ball emitters copied at half scale to torso/arms/hands. No 
shell or fallback. Sets character KuraiJutsuArmour, KuraiJutsuArmourDmg and KuraiJutsuArmourId, token-guarded cleanup 
after 10s. No P/Dfn or direct hit. Studio grep found no external ArmourDmg reader.
- **Forms.Barrage 1177–1202** Summoning. 9 falling size-2 N.ball visuals (18 if count >1) over 1.4s, random disc 
radius 16 from height 45. P speed 110, splash 4.5 × area, homing optional, explode at end. Shared target counter caps 
at 3 drops, damage/3 each.
- **Forms.Trap 1204–1233** ExplosiveSlamDown. Tinted N.ball cylinder request .3×3×3, transparency .7, laid flat in 
workspace.KuraiJutsu. Range 40, count spaced 6. Arms after .6s + delay, polls AttackService.HitBox every .1s for 30s 
within 5 × size. One splash radius (Explosive or 7) × size × area, optional zone. No P/Dfn.

## Extension recipes for future edits
Coordinate script ownership first. Back up each changed script to ServerStorage.KuraiCombatOld.<Name>_<tag>_<date>. 
Tag changes, assert unique anchors, compile via loadstring before ScriptEditorService:UpdateSourceAsync. Existing 
assets only.
1. **Name an existing recipe.** No named-jutsu registry exists. For a design alias record signs and canonical 
identity, e.g. `1 1 6 4` → `Fire|Ball|Explosive`. Already playable. For a distinct label add a map keyed by 
ctx.jutsu.identity and select cast.label at J761. No new UI.
2. **Give that recipe unique behavior.** Resolve the same identity in J1313–1317 before FORM_BY_ID fallback. Define a 
local handler before execute. Retain the common charge, delayed and Echo path. The exact combination now routes to 
that handler. For different costs/CD resolve overrides in C430–454 before payment. J-only edits cannot change payment.
3. **Add an independently selectable form.** All tokens 1–5 and 61–66 are taken. A new D key alone is unreachable. One 
compatible option is an unused first digit 6 as an escape for an extended sequence, e.g. `6 <nature 1–5> <new form 
1–5> [mods]`. Keep existing nature-first sequences intact.
4. For that option update C295–337 to return valid pending prefixes for `6` and `6 nature`, validate revealed nature 
at digit 2, look up the third digit in a new D.Jutsu.ExtendedForms table, run formAllowed/resolveSubclassPart, 
populate the same info fields and resume modifier parsing at digit 4. Check every token consumer and client feedback. 
Client already sends individual 1–6 keys.
5. Define unique id/name/everyone/cooldown/base in D. For a subclass replacement instead use D83–88 A(...) with SUB 
gate, jutsu/form tags, values.jutsuSlot="Form", jutsuCode="66", subclass action and Forms["66"].bySubclass mapping. 
Verify grant/ownership. Each subclass already has one 66 form, so this replaces its route.
6. In J add Config geometry and timing, NATURES asset keys, FORM_ANIM if needed, then define Forms.New(cast) before 
J1278. Register `New = Forms.New` in FORM_BY_ID using the exact resolved id (e.g. Nin_Dragon maps to Forms.Dragon). 
Exporting Forms alone doesn't dispatch.
7. Use damageOf, ctx.value and range. Explicitly honor relevant count/size/speed/area and mod flags. Use ballLike or 
spawnProjectile for clashes, addDefence for barriers, applyHit/splashHit for direct attacks. Clean up visuals on 
interruption, expiry and break. Verify all five natures, prefix rejection, payment, cooldown permutations, guard, 
clashes and cleanup.

## Restyle without changing combat
- For one form add a dedicated per-nature key (e.g. `stream`) to J45–71 pointing to an existing Part/MeshPart/Model. 
At J857 request that key through makeVisual with fit or size. Missing key falls back to ball. Changing N.ball affects 
many forms, charge, impact, clone and armour.
- Inspect prototype class, pivot, mesh axis, emitters and transparency first. Preserve P.radius, path and Dfn 
geometry. J208 setCF handles Models, but Dome/Trap/charge directly use Part properties. Adapt those callers before 
supplying Models. Tint doesn't recolor Model descendants.
- Wall precedent J907–1034 bypasses N.wall. mudWallAsset tries ServerStorage.Jutsus["Mud Wall"] then 
SkillTree.Earth["Mud Wall"]. Verified `ServerStorage.Jutsus.SkillTree.Earth.Mud Wall.Wall` is the segment Model. Clone 
Wall, ScaleTo by width/ext.X, pivot 180°, fallback Model with one Part.
- Raycast under each anchored segment, start underground, tween upward. WALL_STYLE Earth samples ground color/material 
with Slate fallback for grass/water. Water Glass .35, Fire CrackedLava + Fire/light, Lightning Neon .35 + light, Wind 
ForceField .2. Clone Rock emitter, tint debris, emit 25, play Sound.
- Register one box per model. D.crumble halves and unanchors chunks, disables query, spins them, plays Crumble, fades 
2.5s and removes at 3s. Reuse this separation of visual parts and defence record for complex barriers.

## Visual upgrade order
1. Armour — can be invisible without enabled emitters. Give each nature a readable coating and fallback.
2. Trap — generic faint disc or flattened rock. Use an existing seal with subtle elemental detail.
3. Wave — Fire, Lightning and Earth lack bespoke silhouettes across a large hit area.
4. Spear — Fire, Earth and Water stretch projectile bodies. Prefer directional meshes/trails.
5. Stream — discrete ball puffs. Connect them visually while retaining the eight hit samples.
6. Dome — tinted sphere dominates most variants. Preserve shell readability, add surface detail.
7. Barrage — repeated balls need distinct descent trails and landing bursts.
8. Clone — recognizable body, rigid movement. Improve motion and strike cues.
9. Ball — five dedicated prototypes already exist. Check scale and tiny carriers first.
10. Wall — strongest reference for terrain fit, elemental styling, emergence and destruction.
