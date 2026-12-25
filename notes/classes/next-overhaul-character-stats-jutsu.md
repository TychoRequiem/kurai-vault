---
tags: [classes]
date: 2026-12-20
---
# Next overhaul: character creation, stats and jutsu casting (2026-12-20, planning)

The owner picked the next systems to rework once the combat patch was locked: **character creation** and **how player statistics work**. They added a firm decision on **jutsu casting**.

## Owner decision: handsign casting (firm)
"i want to rework how jutsus are casted entirely, no longer tools acting as skills in the toolbar but a button that activates handsign casting and a 1-6 key press to do said handsigns with handsignspeed associated to that"
- Jutsu are **no longer Tools in the hotbar/toolbar**.
- **One button enters handsign casting mode.**
- In that mode, **keys 1–6 are handsigns**. A jutsu is cast by entering its handsign sequence.
- A **handsign speed** stat governs how fast signs can be made.

## Owner answers: handsigns (2026-12-20)
- **Fire:** enter the signs, then **click (M1) to release** at the mouse, so a ready jutsu can be held briefly.
- **Wrong sign:** the sequence **just resets**, with no cost and no delay.
- **While signing:** **full movement**. Attacks and blocks are locked, and getting hit cancels the signs.
- **Visibility:** others see the **handsign animation only**. The sign sequence UI shows only to the caster.

## Owner answers: creation, stats, signs (2026-12-20, round 2)
- **Names:** the first name is **chosen from a list of options** (not free text). A clan roll of **common** = no clan: you **pick your own last name from a list of options** too.
- **Clan roll:** **rare and above** = one of the existing clans in the world. You then **choose a variant of that clan's look**. The variants are canon Naruto colourings of the clan, based on how the clans are coloured in the game now (visual appearance is tied to clans today).
- **Stats:** **separate trained stats**, each raised by its own training or use (replaces the single XP-driven HP/chakra/tai formulas).
- **Handsign mode key:** a **toggle key (e.g. Q)**. Press to enter, 1–6 sign, M1 fires. Press again (or fire) to leave.
- **Handsign speed:** a **delay per sign**. Higher speed means a shorter delay and faster casts. It does not gate sequence length.

## Owner answers: round 3 (2026-12-20)
- **Stat list:** **Health, Chakra, Strength** (Taijutsu is renamed Strength), **Dexterity, Ninjutsu, Handsign Speed**.
- **Melee scaling:** every form of melee scales off **either Strength or Dexterity**. That splits builds into **speed-based (Dex)** and **strength-based (Str)**.
- **Village:** **rolled first, then the clan** from that village's clans (as now).
- **Training:** **training plus use**. Each stat has its own training, plus small gains from using it in real fights.
- **Elements:** stay **rolled**, but **hidden**: players don't see their elements up front.
- **Academy = prologue:** the academy student stage becomes a prologue where characters **choose their path**. There are **classes, but not predetermined ones**. The path emerges from what the player does or picks during the academy.

## Owner answers: round 4 (2026-12-20)
- **Classes:** the academy unlocks the classes you **qualified for**. At **graduation you pick one** of them.
- **Element reveal:** a canon **chakra paper test** in the academy reveals your element(s).
- **Str vs Dex:** **per fighting style**. Taijutsu styles and weapon types each set Strength or Dexterity, and **none scale off both**.
- **Academy:** a **full stage** (hours) with lessons, exams and a graduation exam to become Genin.

## Owner answers: classes (2026-12-20)
"i want primary classes which put you in a specific specialisation, whether its taijutsu (physical attacks), kenjutsu (weapon attacks), ninjutsu (elemental and non elemental attacks), genjutsu (visual attacks), dojutsu, and medical + others in the game. i want it to be 5-6 primary classes and some of the things that could branch off of other things or be special scenario abilities that arent visible or obtainable regularly to be included as well as subclasses or special abilities"
- **5–6 primary classes**, each a specialisation: Taijutsu (physical), Kenjutsu (weapons), Ninjutsu (elemental and non-elemental), Genjutsu (visual), Dojutsu, Medical, plus others already in the game.
- **Subclasses / branches** that grow out of a primary class.
- **Hidden special abilities**: special-scenario abilities that aren't visible or obtainable the regular way (secret unlocks).

### Classes: round 2
- **Six primary classes:** Taijutsu, Kenjutsu, Ninjutsu, Genjutsu, Medical, **Fuinjutsu (sealing)**.
- **Dojutsu is not a class.** It stays a clan feature (Sharingan, Byakugan etc. come from the clan).
- **Puppetry** is something special or a subclass. Proposed: a Kenjutsu or Fuinjutsu branch, or hidden.
- **2–3 subclasses per primary class.**
- **Hidden / special-scenario abilities (all four):** Sage Mode + Summoning, Eight Gates, Curse Mark / Jinchuriki, Puppetry / Fuinjutsu extras. They're invisible and unlocked only in special ways. Many already exist as tools (Sage 11, Summon 11, Curse 10, Cloak 35).
- **Still open:** subclass names and effects per class, what a class changes (stat growth, exclusive jutsu, passives), how you qualify in the academy (stat thresholds, lessons, or both), whether the class lasts the whole life, the unlock scenario for each hidden ability, and the academy stage content.

### Classes: round 3 (owner, 2026-12-20, decision session)
- **A class gives all four:** exclusive jutsu/moves, a class passive, faster growth of its main stats, and higher caps on its main stats.
- **Qualifying:** pass that class's academy lesson **and** reach a small stat threshold.
- **Permanent per life** (until permadeath or a wipe).
- **Combat subclass picked at Chunin** (on passing the Chunin exam).
- **Subclasses are combat-focused; utility is a separate thing.** Draft list (owner edits applied):
  - Taijutsu: Strong Fist (Str, heavy hits, posture break) | Swift Fist (Dex, fast strings) | **Steadfast** (tank/counter, owner's name)
  - Kenjutsu: Blade Dancer (Dex) | Heavy Blade (Str, guard break) | Tool Master (thrown weapons, wire)
  - Ninjutsu: Elementalist | Battle Ninja (clones, close range) | Siege Caster (slow, huge AoE; was "Destroyer")
  - Genjutsu: Illusionist (single target) | Sound Weaver (area) | Dream Eater (draining genjutsu; was "Nightmare")
  - Medical: Combat Medic (chakra scalpel) | Poison Master | Battle Healer (self-heal, drain)
  - Fuinjutsu: Seal Master (seal chakra/jutsu) | Tag Specialist (explosive tags **and sensor tags**) | Barrier Master (trap walls/domes)
- **Sensor is sealing (Fuinjutsu), not Ninjutsu.**
- Final names: Ninjutsu third = **Professor** (not Siege Caster), Genjutsu third = **Tormentor** (not Dream Eater).
- Utility branch, one per class: Taijutsu Athlete, Kenjutsu Smith, Ninjutsu: boosted chakra-related events (passive, replaces Scout), Genjutsu Phantom (stealth/disguise), Medical Field Medic (heal others, revive), Fuinjutsu Sensor. **Unlocked separately after graduating (Genin) by doing the activity**; runs alongside the combat subclass.

### Stats: decided
- Every stat **0–100**. **Cap rises with rank:** Academy 20, Genin 40, Chunin 60, Jonin 80, top ranks 100. Class main stats reach the cap; other stats stop at 60% of it.
- Formulas (0 → 100): Health = max HP 150 → 600 (kept, damage is tuned to it) + max posture 100 → 130; Chakra = pool 250 → 1150; Strength = Str-style melee damage +0 → +60% and posture damage +0 → +30%; Dexterity = Dex-style melee damage +0 → +60% and attack speed +0 → +15%; Ninjutsu = jutsu damage +0 → +60% and chakra cost -0 → -20%; Handsign Speed = delay per sign 0.35 s → 0.12 s. Clan multipliers (Senju HP x1.2, Uzumaki chakra x1.5) stay; the rank/title flat HP/chakra ladder is removed.

### Levels and titles: decided
- **XP from:** fights (scaled by opponent level), missions and hunts, training (a little), academy lessons and exams.
- **Levels gate rank exams:** each rank has a level band (draft: Academy 1–10, Genin 11–30, Chunin 31–60, Jonin 61–90, ...). Reaching the top of the band unlocks that rank's exam; passing raises rank and stat caps. **Each level gives one jutsu point** for learning jutsu.
- **Titles are cosmetic feats:** earned for feats, class mastery, hidden abilities and rank; No stat perks. **Hidden like any other character information** (owner): not shown above the head; other players only know it if they find it out from the person.
- **Knowing someone (owner):** a player's **name and title don't show unless you know them**. You **can't inspect** someone until you know more than their name. So knowledge comes in steps: stranger (nothing shown) → known (name, title) → known better (inspect allowed). How you get to know someone: open.
- **The same knowing system ties into NPCs and reputation (owner).** Details open (see draft below).
  - Draft: NPCs also start as strangers and remember players they've met. What an NPC tells you, sells you or asks of you depends on how well it knows you and your reputation.
  - Draft: reputation per village (and with rogues/Akatsuki), raised or lowered by missions, fights and crimes. High fame or infamy means people recognise you without an introduction (e.g. a big bounty shows your name to hunters).

### Controls (owner, 2026-12-20, supersedes the Q toggle above)
- **Z** = casting mode (owner correction: **Q is dash, R is substitution**). **G/V/C** = class-move keys. **T** = throwing.
- **Two families inside casting mode (owner):** sequences of signs 1–6 are jutsu; sequences of G/V/C are class moves.
- No ability/sequence UI on screen; players memorise their binds. Only cooldowns show (bottom left).
- All moves are unique combinations; 5–6 long for complex ones, 7–8 for emergency/special. Everything costs chakra; no stamina.
- **Z casts any move that isn't basic combat** (jutsu and class moves). After R come **G/V/C and sequences**.
- **Jutsu crafting system with attributes (new, owner):** players craft jutsu from attributes.
  - **Which parts a player has is decided by their stats, loot from activities, and class.** Each source gives **pre-existing, pre-made sequences** (parts).
  - **Parts flow into moves when put together.** A move is **1–3 parts**. Later, some **specialties or talents allow 4–5 parts**.
  - **Confirmed by the owner:** each part has its own short sign sequence, and a move's full sequence is its parts' sequences in order. That makes every combination unique. Longer moves cast slower (Handsign Speed = delay per sign). Example: Fire (1-2) + Ball (3) + Large (5-4) = big fireball, cast 1-2·3·5-4, then M1.
  - **Class moves (G/V/C) are built from parts the same way.**
  - **7–8 sign sequences stay separate fixed moves** for emergency/special cases (e.g. hidden abilities).
- **Air combat is Taijutsu-only.** The game's base file is NI2 (open source), and its air combat **already exists in Kurai, disabled**: **reactivate it** rather than rebuild.

### Immersion (owner, 2026-12-20)
All class content **comes to the player as they progress through the game**, in the world: teachers, scrolls, lessons, exams, events, and insights from fights or training. Nothing is handed out up front, there are no gamey popups, and building abilities is a training act (at a campfire or training ground). Details are in [[class-build-spec]] ("Immersion").

### Classes are designed from the ground up (owner, 2026-12-20)
- **Every class, subclass and utility kit is redesigned from scratch.** The existing jutsu are **not** carried over as the class kits.
- The old jutsu tools are used **only as an asset library**: the best VFX, animations, sounds and models are reused in the new moves. Sorting old jutsu by class is a nice extra, not the basis.

### Questionnaire answers (owner, 2026-12-20)
- **Getting known:** an **introduction** plus **whatever the person types to you** in chat. **Information scrolls** are added and **can be stolen**. A scroll can hold a player's identity (name, title, rank, village), inspect details (stats, class, clan, elements), jutsu/secrets (sequences, hidden-ability leads), or village intel (bingo-book lists).
- **Academy:** about **2 hours** (basics, 6 class lessons, chakra paper test, graduation exam).
- **Equipping:** a **loadout menu only**: one weapon plus one taijutsu style, with a key to swap between them. The hotbar only holds items.
- **Migration:** **a wipe and fresh start** for everyone at launch.
- **Death:** **one life, but permadeath only happens in certain scenarios**. Triggers: executed (gripped) while knocked, wars/Conquest, killed while bountied or hunted by Akatsuki, and old age. These triggers don't make the game permadeath all the time.
- **Executions tie into reputation:** executing (gripping) a member of another village is **an act of war** unless the executor's village turns them rogue instead. **Random executions turn you rogue.** Until the **5 highest village ranks are held by players**, these decisions are made automatically; after that, those players decide. **The academy must teach this.**
- **How the high ranks decide (owner):** each case appears on an **interactive GUI for the village's high ranks** (turn the executor rogue or not). It stays there for **24 hours**. If no one decides in time, it counts as **neglected**, and the execution stands as an **active act of war**. (Open: and exactly what counts as a "random" execution versus a mission/war one.)
- **Hidden abilities:** unlock scenarios undecided for now.
- **Reputation:** **per village plus rogue/Akatsuki**. **`Notoriety` is replaced** by this.
- **Fame:** famous or infamous players are recognised by **NPCs only**. Other players learn the name when they're **in line of sight of an NPC noticing them and saying it**.
- **Knowing an NPC better unlocks:** better missions, shop prices, rumours and hints, and training/teaching.

### Level and title progression (owner, 2026-12-20): open topic, must be designed
"also dont forget the level and title system of progression and how it would tie into progression"
- Design the **level system** and the **title system** together with the stats, classes and academy. To decide:
  - What levels come from: XP sources such as fights, missions, training and exams.
  - What a level gives: stat caps, training points, jutsu ranks, subclass unlocks.
  - How levels relate to **rank** (Academy → Genin → Chunin → Jonin → ...) and to **graduation**.
  - What **titles** are: earned names shown on the character for feats, ranks, class mastery or hidden abilities. Are they cosmetic or do they carry perks? Where are they displayed?
  - How all of it interacts with permadeath and wipes.
- Today: Rank and Experience drive HP and chakra directly (see the map). There's no separate level or title system yet; check whether any title or epithet values already exist.

## Build approach (owner, 2026-12-20)
"when we actually start building it, since its mostly backend i want all these tasks to be divided between optimal agents for the least token usage"
- Split the build into independent pieces, each given to the cheapest agent that can do it well: Sonnet (low/medium) for mechanical or batch work (data tables, migrating the 887 jutsu tools to a central table, UI wiring), and Opus medium only for core architecture (the stats service, the handsign casting service, creator flow and data migration).
- Pieces with no shared files run in parallel. Each agent gets a tight brief plus the design doc, and writes its own vault-inbox note.

## Status
- A read-only map of the current character creation, stats and jutsu casting is being written to `character-and-stats-map.md` (agent).
- Like combat: plan fully with the owner before building. No changes yet.

## Open design questions (to ask after the map)
- Handsigns: the button (e.g. a dedicated key or hold), mode exit rules, sequence lengths per jutsu rank, what happens on a wrong sign, whether you can move/block while signing, cancel on hit, UI feedback (signs shown above the head? sign icons on screen?), and whether others can see/read your signs (counterplay).
- Handsign speed: a stat raised by training? Its range, and whether it's a delay per sign or an input-buffer window.
- Learned jutsu list and binding: the menu to browse known jutsu and their sequences; one-hand/no-sign jutsu (taijutsu styles, kekkei genkai, weapons) and how they're cast.
- Where weapons/taijutsu live if the hotbar no longer holds jutsu.
- Character creation: chosen vs rolled, a creator screen vs in-world, the permadeath/lives interaction.
- Stats: keep and clean up vs a redesign.
