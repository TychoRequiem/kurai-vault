---
tags: [classes]
date: 2026-12-20
---
# Class kit draft v2: Taijutsu as parts (2026-12-20, for owner review)

Built on the combat patch: M1 string (5 hits, the 5th is a finisher), M2 heavy (can't be parried), E push, F block/parry, posture, Q dash, R substitution, T throw.
**Casting:** Z enters casting mode. Class moves are sequences of **G/V/C**, jutsu are sequences of **1–6**, and **M1 releases** the move. No ability UI; only cooldowns show (bottom left). Everything costs chakra.

## OWNER CORRECTION (supersedes the code/sequence rules below for class abilities)
- **Class abilities are built from parts in a builder, and each finished ability sits on ONE key (G, V or C).** No key sequences for class abilities; the part "codes" below are dropped.
- **Jutsu use handsigns (1–6) that follow from how the jutsu is built:** each jutsu part has its own signs, and the jutsu's sequence is its parts' signs in order (the Fire + Ball + Large example).
- **Confirmed:** cast with **Z, then G/V/C**; the move fires on the key press. **Pressing Z plays no animation**; it only shows **the sequence you're entering in the middle of the screen** (caster only). No list of available abilities is ever shown.
- **Animations (owner):** each **handsign key (1–6) plays its handsign animation**. A **class move fires as soon as you press its key (G/V/C) after Z**: no M1 release. M1 release is for jutsu only.
- **3 class abilities equipped** (one each on G, V, C), set in the loadout.
- **Building:** keep the parts list: 1 Action + up to 2 Modifiers (3–4 with talents), unlocked by class, rank, stats, subclass and loot.
- So the single-sign moves and the 9 + 9 code slots in v2 are dropped. All owned parts can be used when building.

## How parts make a move (v2, partly superseded)
- A move is **1–3 parts** (4–5 later with talents). Its sequence is the parts' codes in order.
- **Slot 1 is always an Action** (what the move is). **Slots 2–3 are Modifiers** (how it's done). Because the role comes from the position, Action and Modifier codes can reuse the same keys.
- **Every part code is 2 keys** (GG, GV, GC, VG, VV, VC, CG, CV, CC), so a move is 2, 4 or 6 keys long. That gives 9 Actions and 9 Modifiers per player: 8 class parts plus 1 subclass part each.
- **Loot doesn't add new codes; it adds variants.** A loot part (e.g. "Heavy: Earthshaker") can be put on the code of the part it varies. You own many parts but have 9 + 9 equipped, set in the loadout menu.
- **Chakra cost** = the sum of the parts. **Cooldown** comes from the Action part, plus a little per Modifier. **Cast time** = number of keys × your Handsign Speed delay.
- **Incompatible parts** (e.g. Spin + Diving) just reset the sequence, the same as a wrong sign.

## Class: Taijutsu
- **Main stats:** Health plus Strength or Dexterity (set by the taijutsu style in the loadout). They reach the full rank cap and train 25% faster.
- **Qualify:** academy taijutsu lesson + Strength or Dexterity 10.
- **Passive: Conditioned Body.** Unarmed hits deal +15% posture damage, you take 10% less posture damage, and you can dash-cancel after hit 3.
- **Exclusive: air combat** (NI2's, reactivated; see the bottom section). Only Taijutsu can launch into air strings and air-counter.

### Single-sign moves (owner: "there can be single handsign moves")
A sequence of exactly **one key** is its own whole move. All parts are 2 keys, so moves are 1, 2, 4 or 6 keys long, and a 1-key sequence can never be mistaken for parts. That gives 3 fast reaction moves per class:
| Key | Move | Effect |
|---|---|---|
| G | Burst Step | A chakra dash with a short dodge window |
| V | Brace | A brief guard that can't be posture-broken for 0.4 s |
| C | Recover | Get up instantly from a knockdown, or break out of an air combo (long cooldown) |

### Action parts (slot 1)
| Code | Part | On its own | Unlock |
|---|---|---|---|
| GG | Strike | A stepping punch | Class |
| GV | Kick | A longer-reach kick | Class |
| GC | Charge | A closing rush; hits once on arrival | Class |
| VG | Launch | Knocks the target up and **opens an air combo** | Class |
| VV | Sweep | A low arc that knocks down | Genin |
| VC | Grab | Catch and throw | Genin |
| CG | Counter | A 0.6 s stance that auto-counters a hit | Chunin |
| CV | Air Strike | Only in the air: extends an air combo | Class (air) |
| CC | *Subclass action* | see the subclasses | Subclass |

### Modifier parts (slots 2–3)
| Code | Part | Effect | Unlock |
|---|---|---|---|
| GG | Heavy | +damage and +posture damage, slower startup | Strength 40 |
| GV | Quick | Faster startup, less damage | Dexterity 40 |
| GC | Rising | Adds upward lift (launches when it hits) | Class |
| VG | Diving | Drives down; in the air it spikes the target to the ground | Class |
| VV | Spin | Hits all around you | Genin |
| VC | Flurry | Becomes a multi-hit | Genin |
| CG | Chakra Burst | Adds a short shockwave (range); costs more chakra | Ninjutsu 20 or loot |
| CV | Wall-splat | Strong knockback; bonus stun on hitting a wall | Chunin |
| CC | *Subclass modifier* | see the subclasses | Subclass |

### Subclasses (picked at Chunin): each adds an Action (CC) and a Modifier (CC), plus a passive
| Subclass | Passive | Action CC | Modifier CC |
|---|---|---|---|
| Strong Fist (Str) | Finisher and M2 +25% posture damage | **Quake**: a ground slam that staggers in an area | **Crush**: can't be blocked, only parried or dodged |
| Swift Fist (Dex) | 6-hit strings, dash-cancel after any hit | **Blink**: appear behind the target | **Afterimage**: leaves a decoy that takes the next hit |
| Steadfast (tank/counter) | Parry window +50%, 20% less HP damage while blocking | **Anchor**: pull an enemy in and tether them for 3 s | **Absorb**: soak hits during startup, then add them to the release |

### Example moves (players make their own)
| Move | Parts | Sequence |
|---|---|---|
| Rising kick | Launch | Z · VG · M1 |
| Shoulder charge | Charge + Heavy | Z · GC GG · M1 |
| Hundred strikes | Strike + Flurry + Quick | Z · GG VC GV · M1 |
| Falling star (air) | Air Strike + Flurry + Diving | Z · CV VC VG · M1 |
| Iron hammer (Strong Fist) | Strike + Heavy + Crush | Z · GG GG CC · M1 |
| Ghost step (Swift Fist) | Blink + Quick + Afterimage | Z · CC GV CC · M1 |
| Hold the line (Steadfast) | Counter + Spin + Absorb | Z · CG VV CC · M1 |

## Utility: Athlete (after graduating, unlocked by doing it)
Wall-run, faster climbing and tree jumping, a longer sprint, carrying allies faster, and less hunger used while running. These are passive: no parts, no keys.

## Air combat: where NI2's is (found 2026-12-20)
- It's still live in the **legacy weapon code**: every `SSS.Services.CombatFunctions.<weapon>.Light` (e.g. `Taekwondo Style.Light` L50–240) plus `DamageService` (`AirComboVel` around L566–626 and L2210).
- A launch puts the `AirCombo` effect on both fighters. An in-air M1 plays the `DefaultAnims.Air0`–`Air4` string (5 hits; the last ends it), with `NoDash`/`NoAir` locks and `AirComboVel` holding both in the air. There's an **air counter** (`DefaultAnims.Aircounter`, 2 s cooldown `AirCDL`). `ForceAir`/`RisingWind` feed into it.
- **Owner (2026-12-20): don't build or port air combat.** The original combat already has it, so Taijutsu just gets access to that existing system: the legacy air combo is limited to Taijutsu-class players (switch on), and Taijutsu's Launch / Air Strike / Diving parts put fighters into that existing air state.

## Open for the owner
1. Single-sign moves are added (above). Still open: 4–5-part talent moves would be 8–10 keys, which overlaps the 7–8 emergency moves. Should emergency moves use the 1–6 signs instead, or should talent moves?
2. Do the 9 + 9 equipped parts and the loot-variant idea feel right?
3. Do the parts, numbers, unlock points and subclass parts fit?

Related: [[next-overhaul-character-stats-jutsu]] · [[class-build-spec]] · other classes: [[class-ninjutsu-draft|ninjutsu]] · [[class-kenjutsu-draft|kenjutsu]] · [[class-medical-draft|medical]] · [[class-fuinjutsu-draft|fuinjutsu]] · [[class-genjutsu-draft|genjutsu]]
