---
tags: [classes]
date: 2026-12-20
---
# Class kit draft: Genjutsu (2026-12-20, for owner review)

Same rules as the other classes: class abilities are **built from parts** (1 Action + up to 2 Modifiers, 3–4 with talents), **3 equipped on G/V/C**, cast with **Z → key** (fires on the key press). Everything costs chakra.
Note from the asset library: the old game has **almost no genjutsu VFX**, but most genjutsu are victim-screen effects, which are built as client UI/post-processing, not world VFX.

## How genjutsu works (owner answers)
- **Two strengths:**
  - **Light genjutsu = screen effects** on the victim only: fake enemies, distorted or flipped controls, darkness, the caster shown in the wrong place. Others see the victim acting strangely.
  - **Strong genjutsu = hard control:** the victim is frozen while it lasts. A strong genjutsu usually needs the target already caught in a light one (a combo).
- **Breaking out:**
  - **Chakra disruption key** (draft: **X**, as Q/R/T/E/F/Z/G/V/C are taken). It costs chakra. Stronger genjutsu need more presses.
  - **Taking damage breaks light genjutsu** (not strong ones).
- **Dojutsu ties (all three apply):**
  - **Eyes resist / see through:** Sharingan users have shorter genjutsu durations on them. Byakugan users see the real caster and real positions through light genjutsu.
  - **Eye genjutsu:** Sharingan-type eyes can cast genjutsu through eye contact, stronger if the user is Genjutsu class.
  - **Class boosts eyes:** a Genjutsu-class dojutsu user gets extra eye abilities and cheaper eye costs. Exact list per clan: to design with the dojutsu pass.

## Class: Genjutsu
- **Main stats:** Chakra, Ninjutsu (genjutsu strength) and Handsign Speed.
- **Qualify:** the academy genjutsu lesson + Chakra 10.
- **Passive: Mind's Eye.** Your genjutsu last 20% longer. Genjutsu cast on you are 30% shorter. You can tell when someone near you is in a genjutsu.

### Actions
| Action | On its own (light unless marked) | Unlock |
|---|---|---|
| Glare | Eye contact (target is looking at you, within 30 studs): blurred screen + flipped controls for 2 s | Class |
| False Image | An illusory you that only enemies see; it copies your attacks | Class |
| Hallucination | The target sees fake attackers and fake jutsu around them | Genin |
| Blackout | The target's screen goes dark except a small circle | Genin |
| Mirage | The target sees you a few studs away from where you really are | Chunin |
| Bind (**strong**) | Freezes a target who's already in one of your light genjutsu for 2 s | Chunin |
| *Subclass action* | see the subclasses | Subclass |

### Modifiers
| Modifier | Effect | Unlock |
|---|---|---|
| Lingering | Lasts longer | Class |
| Area | Affects everyone in a radius (no eye contact needed, weaker) | Genin |
| Subtle | The victim isn't shown they're in a genjutsu until it breaks | Chunin |
| Deep | Needs more disruption presses to break; costs more chakra | Ninjutsu 40 |
| Quick | Faster, shorter | Dexterity 30 |
| Layered | When it breaks, a weaker second layer starts | Chunin |
| *Subclass modifier* | see the subclasses | Subclass |
Loot gives variants (e.g. "Hallucination: Crows").

### Subclasses (picked at Chunin): each adds an Action and a Modifier, plus a passive
| Subclass | Passive | Action | Modifier |
|---|---|---|---|
| **Illusionist** (single target) | Single-target genjutsu last 30% longer | **Puppet Mind**: the victim's movement drifts in random directions | **Mind Lock**: the victim can't use the disruption key for the first 1 s |
| **Sound Weaver** (area) | Sound genjutsu don't need eye contact; area radius +50% | **Haunting Melody**: everyone within 15 studs gets a distorted screen and is slowed | **Resonance**: allies deal +15% damage to your victims |
| **Tormentor** (drain) | Your victims slowly lose chakra | **Torment** (**strong**): a 2 s freeze with damage over time | **Drain**: you take the HP/chakra the victim loses |

### Example abilities
| Ability | Parts |
|---|---|
| Lost in the dark | Blackout + Lingering + Subtle |
| Crowd panic | Hallucination + Area |
| Hidden blade | Mirage + Quick |
| Nightmare loop (Illusionist) | Puppet Mind + Layered + Mind Lock |
| Requiem (Sound Weaver) | Haunting Melody + Lingering + Resonance |
| Soul feast (Tormentor) | Torment + Drain + Deep |

## Utility: Phantom (ties into the hidden-identity system)
- **False introductions:** introduce yourself with a **false name/title**. People who "know" you see the false one.
- **Disguise:** look like a generic villager to strangers.
- Genjutsu-related events and activities give more rewards.

## Open for the owner
1. Is X OK as the disruption (Kai) key?
2. Are false introductions OK? They let Genjutsu users lie about identity, which affects information scrolls and reputation.
3. Should strong genjutsu (Bind, Torment) need a light genjutsu first (combo), or work alone with a long cooldown?
4. The per-clan eye abilities for Genjutsu-class dojutsu users: design with the dojutsu pass later?
5. Parts, numbers and subclass kits.

Related: [[next-overhaul-character-stats-jutsu]] · [[class-build-spec]] · other classes: [[class-taijutsu-draft|taijutsu]] · [[class-ninjutsu-draft|ninjutsu]] · [[class-kenjutsu-draft|kenjutsu]] · [[class-medical-draft|medical]] · [[class-fuinjutsu-draft|fuinjutsu]]
