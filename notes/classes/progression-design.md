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

- **Nothing of the old mission, training and rank systems is reused**: "i dont want any of the old systems they use the old map as well". New missions, made for the new map.
- **First step: base missions in the maps that exist now** (owner: "its not built yet. i just want to make the base missions and have them be implemented into the map"). The land between the villages comes later.
- **Where missions are:** "academy student missions are in the village map, genin missions can be inside the village and in the areas right next to the village".
- **Travel takes time:** "for the full realised version of the map you dont directly travel from village to village. it is supposed to take time to go from village to village".
- **Chunin exam in one host village:** that travel gives "actual importance for the chunin exams to be hosted in one village requiring a genin squad to travel to the associated village".
- Still valid from 21 December (`docs/overhaul/decisions.md`, the player journey): one in-game year = 4 real days, each year another village hosts; a scroll stage and a duel stage, total score decides; entry with enough missions and a squad; failing = wait for next year; explicit class pick in the academy; no world map. Replaced: "limited lives" (now one execution = wipe) and "academy is safe".

## Decided later on 26 December
- **Execution, for the killer** (owner agreed with the proposal): free = a price on the head, somebody hunted, an enemy in a war. Own village = rogue at once and a bounty that grows with the victim's level. Another village = the high ranks have 24 hours to make the killer rogue; silence = act of war (20 December). Fewer than five players in the high ranks = rogue by itself. Leaving is a wipe in the first 15 minutes after the kill and in any fight while the bounty stands, not for as long as the bounty lasts.
- **The academy teaches this first:** "seeing as this execution ruling system is in the game the academy should probably inform the players of this pretty early in a immersive way (talk about alliances and the consequences of actions on the field)".
- **Academy to genin:** "you need to be level 10 and have a certain amount of classes completed with the other requirements we've decided on", then: "not 3 out of 6 classes passed all of them".
- **No lesson per class:** "i never agreed on that. one lesson should just showcase the potential of each class".
- **Class:** one, chosen at graduation, for life; small stat for it is 5 (was 10; owner: "the other 2 points i also agree with").
- **Class moves cost jutsu points:** 2 for a move a teacher shows; what you find yourself (scroll, exam, fight) is free.
## Proposed, waits for the owner
- P: leaving while knocked down = wipe too, or leaving would be the way out of every execution.
- P: leaving in any other fight outside PD costs the leaver 3 levels, never below the start of the rank.
- P: server restart, update and travel between villages never count as leaving; a crash does.
- P: PD is a state per player: hunted, bounty, fighting an enemy village in a war, PD event by staff, boss or hardest mission.
- P: ordinary death (fall, drowning, ordinary NPC) is never permanent; bosses and the hardest missions can be.
- P: the XP for winning comes at the knock-out; executing adds no XP.
- (decided, see above) consequences for the executor: bounty or hunt target, or enemy in a war = allowed; own village = rogue at once and a bounty; other village without a war = the high ranks decide within 24 hours, rogue or act of war; opponent during a mission = the mission fails as well. The bounty grows with the level of the victim and puts the killer in PD. Executing takes a few seconds and can be interrupted.

## Order of the talk
1 ranks, pace, loss (busy) · 2 missions and XP · 3 training and stats · 4 jutsu points · 5 academy and classes · 6 exams

## How it works now (read in the code of main, not play-tested)
- Nothing calls `StatsService.train`; `Level`, `LevelXP`, `JutsuPoints` are only saved. `setClass` is only called by the test grant.
- Ordinary melee ignores Strength and Dexterity (`meleeMult` only in class moves); it uses old Experience (`TaiBoost`).
- `_G.MissionLost` (EconomyManager 660, 674): `missionPay` is negative and is subtracted, so losing gives 120-160 mission experience; a win gives about 32-40.
- Execution (`StarterPack.Grip.Grip.Script` 460-530): wipe only if `ServerStorage.PermaDeath`; otherwise the victim keeps 1/4 Experience, 1/2 mission experience, 1/3 ryo.
- `CMD.pd` 15: sets a player's `InPD` only if it is already true, so it never turns on.
- Leaving while hunted wipes at the next join (`DataStore.Handler` 2311), not at once.
