---
tags: [plan, master, options]
date: 2026-12-21
---
# GAME-PLAN: Kurai: The Return (option web; everything is a PROPOSAL until the owner ticks it)
Sources: [[combat-classes-prompts]], [[other-systems-prompts]], [[jutsu-vfx-prompts]], [[HANDOFF]] s0, AGENTS.md. No ticked items in CREATIVE-QUEUE yet. All names original (P). How to read: every option has an ID (3.5B). `links:` pairs well with / needs. `clashes:` don't combine. Size S/M/L = build effort. Pick one option per system, then see s7 for the roadmap that follows.

## 1. Pitch + pillars
Kurai: shinobi-era action RPG on Roblox; you return to a broken world, choose a discipline, earn every power in the world rather than from menus.
Pillars: (1) posture combat, skill over stats; (2) handsign casting, faster signs = mastery; (3) identity: strangers until introduced; (4) immersion, no gamey popups; (5) lean runtime: few particles, no per-frame player loops, Debris everything.

## 2. Hub: core loop options (centre of the web)
- **2A Rank ladder.** Minute: fight/cast. Session: take rank missions from the Kage office, clear, report, train. Long-term: pass rank exams up the ladder. Pro: clear goals, easy to pace. Con: structured, less roaming. M. links: 3.5C, 3.9B, 3.8C, 3.10C, 3.12A. clashes: 3.8B.
- **2B Open-world mastery.** Minute: fight/explore. Session: roam, find rumours, train by doing. Long-term: master jutsu and weapons through use. Pro: freedom, replay. Con: needs strong world content. M. links: 3.5B, 3.8B, 3.9C, 3.10B, 3.11B. clashes: 3.5C.
- **2C Hub + instances.** Minute: fight. Session: village hub, queue missions/raids with squad, return to spend loot. Long-term: gear and ladder. Pro: cheap to run (instances free memory), social. Con: world feels smaller. L. links: 3.8C, 3.10C, 3.12B, 3.7A. clashes: 3.11B.

### Webs (example strands; mix freely)
- **Web 1 Shinobi rank path:** 2A + 3.5C + 3.9B + 3.8C + 3.10C + 3.2A + 3.12A + 3.13B + 3.14B
- **Web 2 Wanderer's mastery:** 2B + 3.5B + 3.8B + 3.9C + 3.10B + 3.11B + 3.3C + 3.4B + 3.13C
- **Web 3 Squad raider:** 2C + 3.5A + 3.7A + 3.8C + 3.10A + 3.12B + 3.16B + 3.1C
- **Web 4 Collector's scroll hunt:** 2B/2A + 3.4C + 3.7C + 3.6C + 3.9C + 3.2B + 3.16A

```mermaid
flowchart LR
 L2A["2A Rank ladder"]:::loop
 L2B["2B Open mastery"]:::loop
 L2C["2C Hub+instances"]:::loop
 P5A["3.5A Level grind"]
 P5B["3.5B Use-mastery"]
 P5C["3.5C Rank exams"]
 W8B["3.8B Open world"]
 W8C["3.8C Hub+mission maps"]
 Q9B["3.9B Mission scrolls"]
 Q9C["3.9C Rumours/events"]
 B10B["3.10B Roaming bosses"]
 B10C["3.10C Instanced bosses"]
 V11B["3.11B Open PvP bounty"]
 V11A["3.11A Duels+war zones"]
 C12A["3.12A Squads"]
 C12B["3.12B Clans+hall"]
 J4B["3.4B Recipe jutsu"]
 J4C["3.4C Scroll jutsu"]
 K3C["3.3C Quick-cast"]
 I13B["3.13B Reputation"]
 I13C["3.13C Aliases"]
 G7A["3.7A Tiered gear"]
 G7C["3.7C Crafting"]
 E6C["3.6C Barter"]
 U14B["3.14B Diegetic journal"]
 L2A --- P5C
 L2A --- Q9B
 L2A --- W8C
 L2A --- B10C
 L2A --- C12A
 L2B --- P5B
 L2B --- W8B
 L2B --- Q9C
 L2B --- B10B
 L2B --- V11B
 L2C --- W8C
 L2C --- B10C
 L2C --- C12B
 L2C --- G7A
 P5B --- J4B
 P5B --- K3C
 J4B --- I13C
 V11B --- I13B
 I13B --- I13C
 J4C --- G7C
 G7C --- E6C
 L2A --- U14B
 P5A --- G7A
 P5A --- V11A
 L2B -. clashes .- P5C
 L2C -. clashes .- V11B
 classDef loop fill:#444,color:#fff
```

## 3. Systems: 3 scenarios each (state line, then options)

### 3.1 Combat (CombatCore). State: DONE, LOCKED until tester feedback; Fists/Katana/Black Rod/Executioner migrated, ~60 weapons phase 2; stun/push/anim overlap fixed; special-block loop after stun open.
- **3.1A Keep posture as-is, migrate weapons.** Finish ~60 weapons in batches of 10. Pro: safe, consistent. Con: no new depth. L (many runs, each S). links: 2A, 3.2A. clashes: none.

### 3.2 Classes. State: DONE 6 kits on `Abilities._Kit` (Taijutsu, Ninjutsu, Kenjutsu, Medical, Fuinjutsu, Genjutsu); missing passives (firstSignFree, Severing x0.8, Tool Master x0.7) and UI bits.
- **3.2A Six fixed classes, subclass at lvl 40.** One class per character, 2 subclasses each (see 4.1). Pro: clear identity, already built. Con: less flexible. S-M. links: 2A, 3.5A, 3.5C. clashes: 3.2C.
- **3.2B Primary + secondary class.** Second class picked at a milestone, gives half its kit (3 moves). Pro: build variety, uses existing kits. Con: balance explosion (36 pairs). M-L. links: 3.5B, 3.4B, 3.1B. clashes: 3.2A tiering.
- **3.2C Discipline points (classless).** All kits split into skill-trees; class = starting tilt. Pro: freedom. Con: big rework, UI heavy, exploit-prone. L. links: 2B, 3.5B. clashes: 3.2A, 3.14C.

### 3.3 Casting (handsigns). State: DONE (Z -> signs -> element -> form -> M1); sign delay 0.35 s to 0.05 s by stat; 0.4 s jutsu gap and dash-cancel only partial.

### 3.4 Jutsu roster. State: PARTIAL, forms exist (Ball/Stream/Wall/Spear/Dome) x 5 elements, no named roster; VFX only Ball/Stream/Wall built. (VFX deprioritised, see s6.)
- **3.4A Element x form grid + signatures.** 25 named jutsu (table in 4.4) + 1 signature per element. Learn at trainers. Pro: simple, built mostly. Con: predictable. S-M. links: 3.3A, 3.5A, 3.9A. clashes: 3.4B.
- **3.4B Recipe discovery.** Combine element + form + a modifier (Spread, Pierce, Delay); use it to discover a name; undiscovered combos stay nameless. Pro: exploration, feels alive. Con: balance combinatorics, UI to track. L. links: 2B, 3.5B, 3.3B/C, 3.13C. clashes: 3.4A.
- **3.4C Scroll collection.** ~60 hand-named jutsu of rarity C-S found as scrolls (drops, quests, vaults); each is tradeable once. Pro: chase loot, trading economy. Con: content-heavy, RNG complaints. L. links: 3.7C, 3.6C, 3.9C, 3.10A. clashes: 3.5A pure XP gating.

### 3.5 Progression / levels / stats. State: PARTIAL, 6 stats with rank caps, menu on M shows 0/100 for test char (bug); handsign cap 12 for Academy (test: 100).

### 3.6 Economy. State: PARTIAL, `EconomyManager` startup reads paced, shops + Chakra Paper exist; sinks/sources undefined.

### 3.7 Items/gear. State: PARTIAL, ~60 weapons, 6 outfits per village (published), Chakra Paper tool.

### 3.8 World/map. State: DONE overhaul (25 zones, stairs, 0 void edges); streaming stream-out mode and radius undecided.

### 3.9 NPCs/quests. State: audit MISSING; trainers/shops partly exist; boss skills exist.

### 3.10 Bosses/raids. State: skills exist (lunge-flight, feather-volley, lightning rings, AoE rings); not audited as bosses.

### 3.11 PvP. State: PARTIAL, combat log (resets to village), CombatGuard; Lives2 and Grip kill cost undecided.
- **3.11A Opt-in duels + war zones.** Duel prompt anywhere; open PvP only in marked zones. Pro: safe. Con: low drama. S-M. links: 3.5A, 3.1A.
- **3.11B Open PvP with bounties.** Outside villages anyone; kills add bounty/rep, infamy shows. Pro: stakes. Con: harassment risk, needs anti-grief. M. links: 2B, 3.13B, 3.8B. clashes: 2C, 3.1C.
- **3.11C PvE + ranked arena.** No world PvP; queue 1v1/2v2 ladders. Pro: clean. Con: no wild encounters. M. links: 2C, 3.5A.

### 3.12 Clans/teams. State: PARTIAL; squad UI restyled (unticked checklist), Y-ping rewritten (unpublished, bugs unverified).
- **3.12A Squads only (4).** Finish squad UI and ping. Pro: done mostly. Con: little social depth. S. links: 2A, 3.9B, 3.1C.

### 3.13 Intro/name reveal. State: BUILT (IntroService, H key); 2-player test NOT run; transformed-name and `Effects.DisplayName` replication open.
- **3.13A Keep as built.** Fix 3 items. Pro: cheap. S. links: 3.14A.

### 3.14 UI/menu. State: DONE M menu + squad UI; class UI bits missing (ward alert, seals view, Diagnose, Blackout, Mind's Eye). All UI via Fable.

### 3.15 Data/saves. State: DONE full replacement, rejoin at last position; safe shutdown.
- **3.15A Keep + schema version.** Version field, migration stub, 60 s autosave. S. links: all.
- **3.15C Backups + rollback.** Periodic snapshots, owner restore command. Pro: safety. Con: storage. M. links: 3.17B.

### 3.16 Monetisation (fair). State: MISSING.
- **3.16A Cosmetics only.** Outfits, auras (colour only), emotes. S-M. links: 3.7B, 3.15A.
- **3.16B Cosmetics + convenience.** Plus extra outfit/char slots, name colour, fast travel pass. M. links: 3.15B, 3.6B. clashes: 3.6C.
- **3.16C None at launch.** Build audience first; group donations only. S. links: any.
(Never sell power, jutsu or XP, under any option.)

### 3.17 Anti-exploit. State: PARTIAL, UserId admin, CombatGuard, remote audit; admin mismatch (11100life ModGui only, xKinG1342 Adonis only).
- **3.17A Server-validate + rate limits.** Validate every cast (cooldown/chakra/signs), rate-limit remotes, strip test remotes at release. S-M. links: all.
- **3.17B + Telemetry flags.** Log odd stats (speed, damage), review queue for owner. M. links: 3.15C.
- **3.17C + Trust scoring.** Soft-ban new accounts from trade/PvP until trusted. M. links: 3.11B, 3.6C.

## 4. Content roster options
### 4.1 Class lineup
- **4.1A Existing 6 + subclasses (lvl 40).** Taijutsu: Gatebreaker / Windstep. Ninjutsu: Stormcaller / Tidewarden. Kenjutsu: Duelist / Executioner. Medical: Field Surgeon / Toxicologist. Fuinjutsu: Warden / Binder. Genjutsu: Dreamweaver / Mirrorbound. links: 3.2A. S.
- **4.1B 6 + 2 new classes.** Beastbond (companions) and Tinkerer (traps/gadgets/puppets), after launch. links: 3.2B, 3.7C. L.
- **4.1C 4 core classes branching at lvl 20/50.** Merge Medical+Fuinjutsu into Support; Kenjutsu+Taijutsu into Blade/Fist branches. links: 3.2C. M (rework).

### 4.2 Zones (25 exist; owner maps real names later)

### 4.3 Boss styles

### 4.4 Example jutsu roster for 3.4A (forms Ball/Stream/Wall/Spear/Dome)
| Element | Ball | Stream | Wall | Spear | Dome | Signature |
|---|---|---|---|---|---|---|
| Fire | Cinder Orb | Ember Torrent | Pyre Screen | Flare Lance | Hearth Bell | Phoenix Gale |
| Water | Tide Pearl | Brook Lash | Ripple Wall | Frost Needle | Deep Bubble | Maelstrom Gate |
| Earth | Stone Fist | Gravel Run | Bastion Wall | Basalt Spike | Cairn Shell | Quake Stair |
| Wind | Gust Sphere | Razor Breeze | Gale Curtain | Skyneedle | Calm Eye | Cyclone Crown |
| Lightning | Arc Seed | Forked Surge | Static Fence | Bolt Lance | Cage of Sparks | Thunder Rain |
Elements come from Chakra Paper (Element1/2Known); odds/count in s8.

## 5. Numbers for 3.5A (only if picked; P)

## 6. Roadmap lines outside the web
Jutsu VFX is deprioritised: after the picks, run `proposals/jutsu-vfx.md` P1-P3 (verify inventory, Fire pilot end to end, Earth Faultline fix). Weapon migration (3.1A) runs in parallel in batches. Release cleanup is always the last milestone: remove every `TESTING` block/line (`ClassService`, `CastingService`, `StatsService.cap`, `KuraiTestConsole`, `Remotes.KuraiTestMsg`), set `KuraiFlags.TestGrantOpen=false`, fix `paperEffects[element]` nil.

## 7. How a roadmap follows from the picks (<=10 lines)
1. Always first (no creative pick needed): menu stat zeros, ForceAir cleanup, small passives, Y-ping audit, intro fixes, 2-client QC. (Sonnet, S-M.)
2. Build order = pick the loop (2x), then its dependents: world 3.8 -> progression 3.5 -> quests 3.9 -> bosses 3.10 -> economy/gear 3.6/3.7.
3. Social layer (3.11/3.12/3.13) after the first playable loop is stable; monetisation 3.16 after anti-exploit 3.17.
4. Each pick spawns one milestone; its prompt = options text + AGENTS.md rules (back up, tag edits, verify first item, reset live data).
5. Webs sized: Web 1 (M-L total ~8 runs), Web 2 (~10, heavy 3.5B/3.4B), Web 3 (~9), Web 4 (~11).
6. Final milestone: strip TESTING, TestGrantOpen=false, closed beta, owner publishes.
Non-creative decisions still pending: air-counter A/B (remove branch vs needs KnockedUp <=8 studs), Genjutsu break key (rebind vs block on clash), streaming stream-out (Opportunistic radius 256/512/off), admin set canonical (Adonis/ModGui/merge), Lives2 on Grip kills.

## 8. Owner pick sheet (tick one per line)
Loop 2: [ ]A [ ]B [ ]C
3.1 [ ]A [ ]B [ ]C | 3.2 [ ]A [ ]B [ ]C | 3.3 [ ]A [ ]B [ ]C | 3.4 [ ]A [ ]B [ ]C
3.5 [ ]A [ ]B [ ]C | 3.6 [ ]A [ ]B [ ]C | 3.7 [ ]A [ ]B [ ]C | 3.8 [ ]A [ ]B [ ]C
3.9 [ ]A [ ]B [ ]C | 3.10 [ ]A [ ]B [ ]C | 3.11 [ ]A [ ]B [ ]C | 3.12 [ ]A [ ]B [ ]C
3.13 [ ]A [ ]B [ ]C | 3.14 [ ]A [ ]B [ ]C | 3.15 [ ]A [ ]B [ ]C | 3.16 [ ]A [ ]B [ ]C | 3.17 [ ]A [ ]B [ ]C
4.1 [ ]A [ ]B [ ]C | 4.2 [ ]A [ ]B [ ]C | 4.3 [ ]A [ ]B [ ]C
Elements: [ ] 5 fixed [ ] 5 + hidden 6th [ ] 7 with subs. Paper odds: [ ] 2 always [ ] 1 common + 2nd rare [ ] clan-biased 60%.
Currency name: [ ] Ryo [ ] Kurai Coin [ ] own: ___
Unreal/n2r and Sculta notes: [ ] keep [ ] drop (none found).
