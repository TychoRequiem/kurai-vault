---
tags: [classes]
date: 2026-12-20
---
# Class kit draft: Ninjutsu + how jutsu turn into handsigns (2026-12-20, for owner review)

Controls recap: **Z** shows your sequence (centre of the screen, caster only, no animation). **1–6** are handsigns (each plays its sign animation). **M1 releases** a jutsu at the mouse. **G/V/C after Z** fire class abilities on the key press. Everything costs chakra.

## How a jutsu is built and signed
A jutsu is **Nature + Form + Modifiers**, always in that order. Its signs are each part's signs in order.
- **Slot 1: Nature, 1 sign.** Only natures you've revealed (chakra paper test).
- **Slot 2: Form, 1 or 2 signs.** What shape it takes.
- **Slots 3+: Modifiers, 1 or 2 signs.** Normally up to 1 (Ninjutsu class: 2; talents: more).
- Each slot's codes are **prefix-free** (a 2-sign code always starts with 6, and 6 alone is never a code), so every sequence reads one way only.
- A **Nature alone (1 sign)** is a quick, cheap elemental flick: the single-sign jutsu.
- Typical lengths: 1–3 signs basic, 4–5 complex, 6+ with talents. **7–8-sign fixed jutsu** (emergency/hidden) are separate.
- **Chakra cost** = sum of parts. **Damage** = Form base × Ninjutsu stat bonus × modifiers. **Cast time** = signs × Handsign Speed delay.

### Natures (slot 1)
| Sign | Nature | Character |
|---|---|---|
| 1 | Fire | Burn damage over time, big AoE |
| 2 | Wind | Long range, high posture damage, cuts |
| 3 | Lightning | Fastest, short stun, pierces blocks a little |
| 4 | Earth | Slow, heavy stagger, best walls |
| 5 | Water | Knockback and slow, flexible shapes |
| 6x | *(none; 6 starts 2-sign Forms and Modifiers only)* | |
- **Advantage cycle:** Fire > Wind > Lightning > Earth > Water > Fire. When jutsu clash, the stronger nature wins and the weaker one is cancelled.
- **Kekkei genkai natures** (Ice, Lava, Wood...) are clan-given **variants** that replace a nature on its sign (e.g. a Yuki player's Water sign can cast Ice).

### Forms (slot 2)
| Sign | Form | | Sign | Form |
|---|---|---|---|---|
| 1 | Ball: projectile | | 61 | Dome: covers you (defence) |
| 2 | Stream: breath/beam | | 62 | Clone: an elemental clone that fights briefly |
| 3 | Wave: wide frontal wave | | 63 | Armour: coats you, adds nature to M1s |
| 4 | Spear: fast piercing line | | 64 | Barrage: rains on an area |
| 5 | Wall: a barrier at the mouse | | 65 | Trap: a ground mine |
| | | | 66 | *Subclass form* |
- **Everyone** can use Natures + Ball, Stream and Wall (their revealed natures). **The Ninjutsu class unlocks every Form** (by rank and stats).

### Modifiers (slots 3+)
| Sign | Modifier | | Sign | Modifier |
|---|---|---|---|---|
| 1 | Large: bigger, slower | | 61 | Lingering: leaves a damaging zone |
| 2 | Fast: quicker, less damage | | 62 | Delayed: goes off after 1.5 s |
| 3 | Multiple: ×3, each weaker | | 63 | Piercing: passes through targets |
| 4 | Homing: follows the target | | 64 | Explosive: bursts on impact |
| 5 | Charged: hold M1 longer for more power | | 65 | Split: breaks into 3 on impact |
| | | | 66 | *Subclass modifier* |
- Loot gives **variants** (e.g. "Homing: Serpent", turns sharper) that you choose to put on that sign.

### Example jutsu
| Jutsu | Parts | Signs |
|---|---|---|
| Fire flick | Fire | 1 |
| Fireball | Fire + Ball | 1·1 |
| Great fireball | Fire + Ball + Large | 1·1·1 |
| Lightning lance | Lightning + Spear + Fast | 3·4·2 |
| Earth wall | Earth + Wall | 4·5 |
| Water dome | Water + Dome | 5·61 |
| Homing wind rain | Wind + Barrage + Homing | 2·64·4 |
| Ice mines (Yuki) | Ice + Trap + Multiple | 5·65·3 |

## Class: Ninjutsu
- **Main stats:** Chakra, Ninjutsu, Handsign Speed. Full rank cap, 25% faster training.
- **Qualify:** the academy ninjutsu lesson + Ninjutsu 10.
- **Passive: Chakra Control.** Jutsu cost 15% less chakra, jutsu take **2 Modifiers** (others 1), and the **first sign of every jutsu has no delay**.
- **Exclusive:** all Forms beyond Ball/Stream/Wall, and training a **third nature** later (revealed through a special training).

### Class abilities (G/V/C), built from parts like Taijutsu
| Actions | | Modifiers | |
|---|---|---|---|
| Body Flicker | a short chakra teleport | Quick | faster, shorter |
| Chakra Pulse | a burst around you that pushes | Heavy | stronger, slower |
| Chakra Shield | a brief front barrier that absorbs a jutsu | Infused | adds your main nature |
| Shadow Step | a clone stays behind as you move away | Wide | bigger area |

### Subclasses (picked at Chunin): each adds a Form (66) and a Modifier (66), plus a passive
| Subclass | Passive | Form 66 | Modifier 66 |
|---|---|---|---|
| **Elementalist** | +25% damage with your natures; your natures win clashes of equal power | **Dragon**: a big homing beast of your nature | **Overcharge**: +50% damage, double chakra |
| **Battle Ninja** | 20% shorter sign delay; jutsu do +30% within 10 studs | **Clone Assault**: 3 elemental clones rush the target | **Point-blank**: huge damage, very short range |
| **Professor** | Can learn **every nature** (non-own natures at 75% power); +1 Modifier slot | **Array**: places 3 seals that fire the jutsu after 1 s | **Echo**: the jutsu repeats once after 1 s |

## Utility (owner): no Scout. **Chakra-related events are boosted**
Ninjutsu's utility is passive: anything chakra-related goes better. Draft list: faster chakra regen out of combat, faster chakra/Ninjutsu/handsign training, better results from nature training and chakra paper events, cheaper chakra-costing activities (water walking, tree climbing), and bigger rewards from chakra-themed events.
- **Shadow Step: dropped.** Ninjutsu has 3 Actions: Body Flicker, Chakra Pulse, Chakra Shield.

## Owner decisions (2026-12-20)
- **The sign scheme is approved:** Nature → Form → Modifier, and 6 starts every 2-sign code.
- **Every class casts basic jutsu:** Ball, Stream and Wall of their own natures, with 1 Modifier. Ninjutsu gets everything else.
- **Advantage cycle + clashing:** Fire > Wind > Lightning > Earth > Water > Fire. The advantaged nature wins a clash and does bonus damage to jutsu-made defences of the weaker nature.
- **Still open:** the parts list, the numbers and the subclass kits (owner hasn't objected).

## Open for the owner
1. Is the order Nature → Form → Modifier, with 6 as the "two-sign" prefix, OK?
2. Can every class use basic jutsu (Ball, Stream, Wall of their natures), or only Ninjutsu?
3. Do you want the nature advantage cycle and clashing?
4. How do utility actions (Scout's transform/clone, later Sensor, Field Medic) get keys?
5. Parts, numbers, subclass kits.

Related: [[next-overhaul-character-stats-jutsu]] · [[class-build-spec]] · other classes: [[class-taijutsu-draft|taijutsu]] · [[class-kenjutsu-draft|kenjutsu]] · [[class-medical-draft|medical]] · [[class-fuinjutsu-draft|fuinjutsu]] · [[class-genjutsu-draft|genjutsu]]
