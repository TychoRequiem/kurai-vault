---
tags: [classes]
date: 2026-12-20
---
# Kurai asset library (old jutsu/weapon tools) - 2026-12-20

Read-only scan of the Kurai Studio place (nothing modified). **Caveat: I cannot see visuals.** "Richness" is a count-based score (emitters + 2x beams/trails + unique texture/mesh/anim/sound ids + working animations), not a quality judgement. Themes are guessed from names plus Stats.Element, so some are wrong (e.g. "Flashing Strikes" and "Thunder Toss" landed under fire). Review visually before reuse.

## How the old tools are laid out
- `ServerStorage/JutsuTools/<name>` (887 Tools) hold only a Script, Stats folder (Element, JutsuType, Chakra, Signs...) and a few Animation/Sound instances. The real FX live elsewhere, matched by name:
  - `ServerStorage/Jutsus/<name>` (157 ModuleScripts/folders, ~54k descendants, mostly `Specs` and `Tailed Beast Cloak`)
  - `ReplicatedStorage/JutsuFXFolder/<name>` (23 FX folders)
  - `ReplicatedStorage/Assets`, `ReplicatedStorage/GripzFX` (sand/spear/tornado meshes), `ServerStorage/Assets` (incl. `NewJutsuFXFolder`, `neweffects`, `TailedBeasts`, `Puppets`)
  - `ReplicatedStorage/DefaultAnims` (537 Animation instances: the standalone animation bank), `ServerStorage/Sounds`
- Entries below merge same-named tool + module + FX folder into one row. Columns: e=ParticleEmitters, b=Beams, t=Trails, m=Mesh(Part/Special), a=working Animations, s=Sounds, uq=asset ids unique to that entry.

## Totals (1689 merged entries scanned)
| Item | Count |
|---|---|
| ParticleEmitters | 4945 |
| Beams / Trails | 687 / 409 |
| Meshes (MeshPart + SpecialMesh) | 4173 |
| Sounds (instances) | 3932 |
| Working Animations / broken (507766388 or BrokenAssetId) | 1262 / 67 |
| KeyframeSequences | 125 |
| Unique asset ids (texture/mesh/anim/sound) | ~3014 owned by one entry; 1321 ids reused across 2+ entries |

Broken animations are concentrated in `ServerStorage/Assets/TailedBeasts` (54 of 67).

## Surprises / big shared pools
- `ServerStorage/Jutsus/Specs`: e1695 b431 t119 m1166 a175 s1080 - by far the biggest pool (old specs/kits). `SkillTree` (e727 s595 a43) and `Jutsus/Temp` and `Jin Specs` are next.
- `ServerStorage/Assets/NewJutsuFXFolder`: e603 b24 m111 - the largest clean pure-VFX folder. `neweffects` (RS and SS copies): e230 b20 m58 s55.
- `ServerStorage/Assets/Stored Assets1`: 333 sounds. `Throw`: 65 sounds.
- Sound ids repeat heavily (many "Explode"/"Charge"/"Slash1-3" instances share ids), so the true unique sound count is far below 3932.

## Theme ranking (sum of richness score, highest first)
misc/shared pools 11015 > summoning/sage 1012 > fire 774 > slash/weapon 587 > wind 439 > taijutsu/impact 422 > lightning 416 > earth 390 > puppet 324 > water 250 > dojutsu/clan 256 > sealing 183 > genjutsu 34 (almost no VFX, anims+sounds only) > medical 38.
Genjutsu and medical are poor: reuse only handsign/heal anims; build new VFX.

## Top entries per theme
### Misc / shared pools (not theme-specific; best raw material)
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| SS/Jutsus/Specs | 1695/431/119/1166/175/1080 | Giant old kit pool, mine for emitters/meshes |
| SS/Jutsus/SkillTree | 727/46/86/225/43/595 | |
| SS/Assets/NewJutsuFXFolder | 603/24/6/111/1/27 | Cleanest standalone VFX set |
| RS+SS/Assets/neweffects | 230/20/0/58/0/55 | |
| SS/Jutsus/Temp | 50/4/11/124/12/111 | 6 broken anims |
| SS/Jutsus/Jin Specs | 35/0/4/45/13/57 | |
| SS/Assets/Stored Assets1 | 48/0/0/0/0/333 | Sound dump |
| SS/Tools/Equippables | 0/0/0/46/18/0 | weapon models + anims |

### Fire
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| RS/JutsuFXFolder/Flashing Strikes | 248/0/0/0/0/0 | Huge emitter count (likely mis-themed taijutsu/flash) |
| RS/JutsuFXFolder/Amatarasu MouseAim | 24/0/0/0/0/0 | 10 unique ids; black-flame candidate |
| SS/Assets/FlameAmplification | 23/0/0/18/0/4 | |
| Thunder Toss, Raijin Flash, Water Rush, Shoche | 6-15 emitters each | mis-themed by name |
| Summoning: Triple Rashomon | 3/12/0/15/1/5 | 11 unique ids |

### Water / ice
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| Snowflake Toss | 24/0/5/3/1/6 | best ice |
| Water Surf | 6/0/2/0/2/2 | |
| Winter's Fury (JutsuFXFolder) | 6/0/0/4/0/0 | |
| Water Cero, Snowflakes, Snowflake Chakrams, Water Lance, Snowstorm M1 | 2-5 emitters | small |

### Lightning
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| SS/Assets/StormVegitto2 | 18/0/6/9/0/0 | 16 unique ids |
| Chidori Cable | 7/6/1/0/3/4 | beams |
| SS/Assets/chidorispearstuff | 14/2/1/3/0/4 | |
| Chidori | 17/0/0/1/1/0 | |
| Lightning Judgement | 14/0/2/2/2/8 | |
| Lightning Tackle V2 | 7/1/2/13/3/7 | |
| Rising Thunder, Thunder Strikes, Lightning Rumble | 8-9 emitters | |

### Wind
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| RS/Assets/GunbaiTornado | 25/0/0/9/0/0 | best wind |
| SS/Assets/WindFans | 0/0/0/8/0/0 | 13 unique ids |
| Wind Vortex (JutsuFX) | 4/0/1/1/1/5 | |
| Air Palm | 2/0/0/6/0/3 | 2 broken anims |
| Violent Whirlwind, Gale Palm, Vacuum Barrage | small | |

### Earth / sand / crystal
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| RS/GripzFX/SandSpears | 27/0/0/9/0/0 | |
| Sand Hands / Bloody Sand Hands | 2/0/0/22/6/2 | meshes + 6 anims |
| SS/Assets/irondiamondcrushstuff | 8/0/4/13/0/6 | |
| SS/Assets/CrystalDragon | 0/0/0/15/4/0 | |
| Iron Maiden | 0/0/0/26/3/8 | |
| Chain Spike | 1/9/0/0/1/7 | |
| RS/GripzFX: Sand Tornado, Bloody Sand Tornado, SandColumn, SandSpikes, SablesTwist | meshes | reusable tornado/spike meshes |

### Taijutsu / impact
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| Wolf Fang Fist (JutsuFX) | 33/0/0/0/0/0 | |
| Kunai Strike | 15/0/3/1/3/14 | |
| Dragon Fist | 17/0/1/0/0/0 | |
| Expanding Fist | 9/0/0/2/1/5 | |
| Dissevering Strikes | 6/0/2/2/1/17 | 17 sounds |
| Spiraling Strike | 5/0/3/0/0/3 | |
| Kick Barrage | 1/0/1/0/1/1 | |
| SS/Sounds/SpecialPunches | 6 sounds | |

### Slash / weapon
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| SS/Assets/Throw | 18/0/6/8/0/65 | |
| Garian Blade | 9/0/1/4/0/14 | |
| World Blade | 1/0/1/11/0/2 | |
| SS/Assets/VillageKunais, Katana Camos | meshes | |
| Gunbai Hurricane, Chakra Longswords, Mortal Blades | 4/0/2/.. | |
| Scythe Teleport / Scream / Dash | 11 anims each | scythe anim set |

### Summoning / sage / tailed beast
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| SS/Assets/TailedBeasts | 18/0/0/297/30/19 | 54 broken anims, only 30 work |
| Tailed Beast Cloak | 62/0/0/151/6/2 | + 6 keyframe sequences |
| RS/Assets/CageBeasts | 0/0/0/240/7/0 | |
| Shukaku Tailed Beast Cloak | 27/0/0/76/5/2 | |
| Snake Clone | 1/0/0/2/10/6 | 10 anims |
| Man Beast | 2/0/2/1/10/12 | |
| Summoning: Giant Plane / Manda | 4/0/0/16/0/18; 1/0/0/23/3/2 | |
| Snake Bind, Snake Fusion | beams | |

### Puppet
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| SS/Assets/Puppets | 5/0/2/127/0/11 | 104 unique ids |
| Poison Puppet | 5/0/0/1/5/3 | 13 keyframe sequences |
| Puppet: Crow / Duelist, Crow Puppet, Young Puppet | beams (strings) | |
| RS/DefaultAnims: PuppetIdle, DualPuppetsIdle, 1000PuppetsIdle | idle anims | |

### Dojutsu / clan
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| Bone Manipulation (JutsuFX) | 0/0/0/92/1/4 | bone meshes |
| Dojutsu | 12/0/2/0/2/16 | |
| Ribcage / Skeletal Susanoo | 2/0/0/4-11/3-5/2-3 | |
| Uchiha Sword, Bone Sword | | |
| DefaultAnims: Gentle0-4, BoneModeActivate | anims | Hyuga gentle fist set |

### Sealing / fuinjutsu
| Path | e/b/t/m/a/s | Notes |
|---|---|---|
| Chain Bind | 1/12/0/0/1/2 | beam chains |
| Chain GRAB | 1/9/0/0/2/9 | |
| Chain Pierce | 1/9/0/0/1/2 | |
| Chain Prison | 0/0/1/2/1/2 | |
| Skill Scrolls (Common..Mythic) | 4-6 emitters, 2-3 meshes | scroll open/glow FX |
| Tree Binding | 3/0/0/1/0/5 | |

### Genjutsu / medical
Genjutsu: Tsukuyomi (RS/Assets/Tsukuyomi, ItachiTsukuyomi, ChinoikeGenjutsu + Skybox, KetsuryuganGen) are models/skyboxes; tools have 1 anim + 2 sounds each. Medical: only DefaultAnims Heal/SelfHeal/OrochimaruHeal/ExplosivePalm and RS/Assets/HealParticle.

## Best standalone animations (RS/DefaultAnims and tool Animation instances; ids rbxassetid)
- **Punch/kick/taijutsu**: Punch1=18522403715, Punch2=18522305234, Punch=18522382641, PunchGround=18522377694, Kick0..Kick4=18522387897/18522370375/18522387655/18522387651/18522387606, GutKick=18522305186, Head Kick=18522388296, AxeKick=18522309970, EarthKick=18522310343, EarthPunch=18522352421, KickBarrage=18522310297, Barrage=18522375047, SlamCombo=18522397302, SpearCombo=18522305285, KickIdle=18522387493
- **Lotus set**: LotusKick=18522352410, LotusKick2=18522310178, NewLotusKick=18522305113, ReverseLotusKick=18522391522, ReverseLotusPunch=18522396912, LotusSpin=18522398027, LotusSpinning=18522310210, LotusFlip=18522356142, LotusJump=18522398148, NewLotusStun=18522395576
- **Special strikes**: SoaringDragonStrike=18522305091, SoaringDragonStrike2=18522395737, CleaverStrike=18522352757, JashinStrike=18522387929, ExplosionBarrage=18522305235
- **Handsigns/casting**: HandSign=18522305220/18522372251/18522400765, Signs=18522310011/18522310021/18522310077/18522310081 (many more "Signs" variants, one per jutsu), Cast=18522310162, FourSymbolsSeal=18522305077, SealingTrap=18522396197, ChargeDisc=18522305137, Chdiroi Charge=18522354471, LaserArmCharge=18522362643, SageMeditate=18522310076, ExplosivePalm=18522310080
- **Weapons**: Katana0-4 (e.g. 18522310097, 18522310018, 18522386714, 18522398359, 18522382326), KatanaAir0-4 (18522310264...), DemonicSlash=18522310292, ChakraSlash=18522310096, HammerSwing=18522370530, BigSwordIdle=18522389654, BigSwordRun=18522369021
- **Idle/block**: Block=18522305238/18522356924/18522359682, 1Tail..9TailIdle (18522363950...), BeeIdle=18522310146, PuppetIdle variants. 103 idle/block/dash anims exist; list them from RS/DefaultAnims.
- Many ids share the 18522xxxxxx range (re-uploaded under the game's group), so they should be usable by the place only; check ownership if exporting to another experience.

## Impact / hit sounds (id = SoundId)
BlockPunch1-4=4306994267/4306994664/4306994923/4306995205, FleshHit=3364614826, BloodHit=4678745096, PunchSFX=6968100828, GroundHit=3731906567, Impact=627720228, DrawImpact=165970390, FinalHit=998266354, Hit1/2=8012806853, HitSFX=6608780872, HitSound=138081308, IceHit=260433557, Metal Hit 1=7512928742, Slash1-3=2017482557, Slash Critical=7095818141, KnifeSlash=3790155855, Slice=6076017609, SlashSFX=7131798141, Swing=28166555, Swing2=6022470317, HeavySwing=652663134, BigSwing=654973574, SwingBlood3/4=7208989978/7209034548, BOOM=3408600813, BigBoom=4418405082, DramaticBoom=1842491361, Explode1=130794614, Fire Blast=134057288, ChakraCharge=4504656336, ChargeBurst=130780020. Full lists: `SS/Sounds` (57 folders), `SS/Assets/Stored Assets1`, `SS/Assets/Throw`, `SS/Jutsus/Specs`.

## Next steps
- Visually preview the top entries in Studio before committing; ranking is count-based only.
- Skip: `SS/Assets/TailedBeasts` animations (mostly broken), `KageCloaks`, cosmetics, map/UI folders (not scanned).
- Scan scope: ServerStorage JutsuTools, NewJutsuTools, Scroll, Tools, Jutsus, Assets, Sounds, Throwables, Kagunes, ServerFX; ReplicatedStorage JutsuFXFolder, Assets, GripzFX, KuraiCombatFX, LocalEffects, CameraEffects, DefaultAnims.
