---
tags: [classes]
date: 2026-12-20
---
# Class kit draft: Medical (2026-12-20, for owner review)

Same rules as the other classes: class abilities are **built from parts** (1 Action + up to 2 Modifiers, 3–4 with talents), **3 equipped on G/V/C**, cast with **Z → key** (fires on the key press). Everything costs chakra.
Note from the asset library: the old game has **almost no medical VFX** (only animations and sounds), so Medical needs new effects.

## Class: Medical
- **Main stats:** Chakra and Ninjutsu (healing scales off Ninjutsu). Combat Medic adds Strength.
- **Qualify:** the academy medical lesson + Chakra 10.
- **Passive: Medical Knowledge.** +25% natural HP regen, +10% healing received, and you can see **squadmates'** health (only people you know).
- **Healing rule (all classes):** healing done in combat is halved, so fights don't stall. Battle Healer ignores this for self-healing.

### Actions
| Action | On its own | Unlock |
|---|---|---|
| Mystic Palm | Channel a heal on yourself or an ally you touch (hold the key) | Class |
| Chakra Scalpel | Chakra blades on the hands: cuts that ignore block chip reduction | Class |
| Purify | Removes poison, burn, bleed and slow from a target | Genin |
| Revive | Raises a knocked ally faster, with more HP | Genin |
| Chakra Transfer | Gives some of your chakra to an ally | Chunin |
| Diagnose | Shows a target's HP % and statuses for 10 s (if you know them) | Chunin |
| *Subclass action* | see the subclasses | Subclass |

### Modifiers
| Modifier | Effect | Unlock |
|---|---|---|
| Area | Affects all allies (or enemies) around you | Genin |
| Quick | Faster, weaker | Dexterity 30 |
| Potent | Stronger, costs more chakra | Ninjutsu 40 |
| Lingering | Becomes an effect over time | Class |
| Reach | Works at range (up to 15 studs) | Chunin |
| Numbing | Hits slow the target for 3 s | Genin |
| *Subclass modifier* | see the subclasses | Subclass |
Loot gives variants (e.g. "Lingering: Regrowth").

### Subclasses (picked at Chunin): each adds an Action and a Modifier, plus a passive
| Subclass | Passive | Action | Modifier |
|---|---|---|---|
| **Combat Medic** (Str) | Scalpel hits slow the target's posture regen | **Chakra Fist**: a huge chakra-loaded punch (Str) | **Severing**: hits cut muscles: slower and weaker M1s for 4 s |
| **Poison Master** | Poisons stack up to 3 times; you resist weak poisons | **Poison Mist**: a lingering poison cloud | **Toxic**: adds poison to any ability |
| **Battle Healer** | Self-healing isn't halved in combat | **Rebirth**: burst-heal yourself and push enemies away (long cooldown) | **Drain**: heals you for 30% of the damage the ability deals |

### Example abilities
| Ability | Parts |
|---|---|
| Field heal | Mystic Palm + Area + Lingering |
| Scalpel flurry | Chakra Scalpel + Quick + Numbing |
| Emergency revive | Revive + Potent |
| Crippler (Combat Medic) | Chakra Scalpel + Severing + Numbing |
| Plague (Poison Master) | Poison Mist + Area + Lingering |
| Leech (Battle Healer) | Chakra Scalpel + Drain + Quick |

## Utility: medical events boosted
Draft: reviving and treating players out of combat is faster, hospital/medical NPC work pays more, herb gathering yields more, and only Medical can **craft medicine** (healing pills, antidotes, soldier pills that restore chakra) from herbs and loot.

## Owner decisions (2026-12-20)
- **The direction is approved.**
- **Full healing in combat:** no halving. The "healing rule" above and Battle Healer's "not halved" passive are void; Battle Healer needs a new passive (see below).
- **Passive healing (owner, existing system):** once you get away and lose the combat tag, your hunger bar passively restores HP and chakra. So in-combat healing only comes from medics and medicine. Medical Knowledge's +25% regen boosts this out-of-combat regen.
- Battle Healer passive (**approved**): **passive regen keeps working while combat-tagged** (at half rate), and self-heals +25%.
- **Medicine crafting: basic for everyone**; Medical crafts the strong medicine.
- **The passive no longer shows squadmates' health** (hidden information). Medical Knowledge is now: +25% natural HP regen and +10% healing received. Diagnose is the way to read a target.
- Still open: the exact parts and numbers (fine-tune while building).

Related: [[next-overhaul-character-stats-jutsu]] · [[class-build-spec]] · other classes: [[class-taijutsu-draft|taijutsu]] · [[class-ninjutsu-draft|ninjutsu]] · [[class-kenjutsu-draft|kenjutsu]] · [[class-fuinjutsu-draft|fuinjutsu]] · [[class-genjutsu-draft|genjutsu]]
