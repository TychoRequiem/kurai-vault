---
tags: [classes, progression]
date: 2026-12-26
status: being tuned with the owner, nothing built yet
---
# Progression: what the owner decided (26 December 2026)

Earlier decisions: [[next-overhaul-character-stats-jutsu]]. Built parts: [[build-stats]]. This note wins where they differ.
**P** = proposal of the main chat, not confirmed yet.

## Decided
- **The old system goes** (Experience, number rank 1-24, HandsignExperience); only levels count (owner: "yes").
- **Hours to reach a rank** (Genin 2, Chunin 12, Jonin 30, top 50) only make sense "if there is a way to lose this said progress": a "permadeath/hardcore mechanic".
- **Every execution is a wipe**: "i want it to be so realistic that executing a player any time is a wipe. it should be a consequential decision to execute a player". No difference in or out of PD.
- **Leaving during a fight:** no body stays behind; "just give the other player the same reward as winning against the player as if they knocked him out".
- **Leaving while hunted or in PD:** "for any reason is an instant wipe".
- **No protection for beginners:** "academy students can be wiped".
- **Missions are won by knocking the other side out**, not by killing them (owner: "so winning missions is by knocking them out. rather than killing them").

## Proposed, waits for the owner
- P: leaving while knocked down = wipe too, or leaving would be the way out of every execution.
- P: leaving in any other fight outside PD costs the leaver 3 levels, never below the start of the rank.
- P: server restart, update and travel between villages never count as leaving; a crash does.
- P: PD is a state per player: hunted, bounty, fighting an enemy village in a war, PD event by staff, boss or hardest mission.
- P: ordinary death (fall, drowning, ordinary NPC) is never permanent; bosses and the hardest missions can be.
- P: the XP for winning comes at the knock-out; executing adds no XP.
- P: consequences for the executor, see the chat order below.

## Order of the talk
1 ranks, pace, loss (busy) · 2 missions and XP · 3 training and stats · 4 jutsu points · 5 academy and classes · 6 exams

## How it works now (read in the code of main, not play-tested)
- Nothing calls `StatsService.train`; `Level`, `LevelXP`, `JutsuPoints` are only saved. `setClass` is only called by the test grant.
- Ordinary melee ignores Strength and Dexterity (`meleeMult` only in class moves); it uses old Experience (`TaiBoost`).
- `_G.MissionLost` (EconomyManager 660, 674): `missionPay` is negative and is subtracted, so losing gives 120-160 mission experience; a win gives about 32-40.
- Execution (`StarterPack.Grip.Grip.Script` 460-530): wipe only if `ServerStorage.PermaDeath`; otherwise the victim keeps 1/4 Experience, 1/2 mission experience, 1/3 ryo.
- `CMD.pd` 15: sets a player's `InPD` only if it is already true, so it never turns on.
- Leaving while hunted wipes at the next join (`DataStore.Handler` 2311), not at once.
