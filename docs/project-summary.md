---
tags: [summary]
updated: 2026-12-20
---
# Kurai: The Return — what's been made (2026-12-19 → 12-20)

Short recap of everything built since the project started. Details: [[HANDOFF]], [[TEST-GUIDE]], [[notes-index]].

## Foundations & safety
- **Player data rebuilt** — one new store (`KuraiPlayerData`) with session locking, retries, autosave, rollback-safe; every player starts fresh. Fixed the new-player eye-owner crash.
- **Economy data made safe** — throttled data store calls; failed loads never overwrite.
- **Startup fixed** — players can move after spawning (camera hack loop), Play button no longer shows the void, Lighting restored from v581.
- **Cheats & money** — all 9 P0 exploits fixed (Ryo minting, hotbar writes, data reset, purchases/dedupe, wallet swipe…), a hidden Discord backdoor removed, webhooks centralised, admins by UserId, remote checks (`CombatGuard`).
- **Dozens of broken scripts fixed or cleanly disabled** (settings menu, footsteps, bounty, ziplines, purchases…).

## World
- **Map overhaul** — four new regions (North, East, South, Northeast valleys), stairs/holes fixed, 1,101 duplicate and 188 clipping parts removed, 25 zone names, Mist zones, streaming radius 2000.
- **Clothing overhaul** — 6 outfits per village (Snow 3), Whirlpool red/white, old outfits remapped.
- **Local bubble chat only.**

## UI
- **TOG-style restyle** of every UI, new health HUD, leaderboard village tints, squad panel.
- **Admin panel** (F2): player/stats/weapons/jutsu/server tabs + **safe shutdown**.
- **IN COMBAT drain bar**, Y squad ping rewrite.
- **Class UI**: handsign sequence, cooldown tiles/bars, diegetic "learned" lines, **K training screen**.
- **Player menu on M** (profile, class + passive, 6 stats with caps, elements "???" until revealed) — built, needs a hand test of M/Esc.

## Combat
- **Posture combat** (Fists, Katana, Black Rod, Executioner's Blade): posture bar, block/parry, push, guard break, tuned over 5 rounds; parry-only during hit-stun; longer combo stun; animation-overlap fixes.
- Tree jumping off while in combat; katana sheath fix; campfire rest animation.

## Class & jutsu system (new)
- **6 stats** (Health, Chakra, Strength, Dexterity, Ninjutsu, Handsign Speed) with rank caps and derived values.
- **6 classes**, each with Actions + Modifiers you combine into **G / V / C** moves at training places.
- **Taijutsu kit** complete (11 actions, 11 modifiers, subclasses, original air combat reused).
- **Other 5 classes built** (Kenjutsu, Ninjutsu, Genjutsu, Medical, Fuinjutsu) on a shared `_Kit` toolkit, from the plans in `notes/classes/plans/plan-kit-*.md`; all actions pass a dummy playtest; passives wired; Genjutsu break on X. Open: their UI bits (Fable), 2-player tests.
- **Handsign jutsu**: Z → signs 1–6 → M1. Nature × Form × Modifier, 5 elements with on-hit effects, clashes, walls/domes, Ninjutsu-only forms. Handsign Speed now ranges 0.35 s → 0.05 s per sign, no ping penalty.
- **Elements** revealed by the in-world **Chakra Paper**; only revealed elements can be used.
- **Walls** rebuilt in the style of the old Mud Wall, per element.
- **Rejoin where you left**; combat logging keeps its penalty and sends you to your village.

## Test build status
- Live in the closed game with `TESTING`-tagged code (auto-given Taijutsu kit, `/class` command, no rank caps, train anywhere). **Remove all `TESTING` code and set `KuraiFlags.TestGrantOpen` false before opening to the public.**

## Open owner to-dos
Switch chat to TextChatService · take products 1268453801 / 1738752937 off sale · rotate Discord webhooks · confirm admin list · map leftovers (Water box, 2 stairless floors) · clothing gaps · permadeath design · element count/odds · academy, levels & titles.
