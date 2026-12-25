---
date: 2026-12-21
tags: [proposal, combat, classes]
---
# Proposal: combat, classes, handsign casting (data pass 2026-12-21, read-only, no Studio)
Sources: HANDOFF s0, _inbox-index, build/playtest/qc/codex notes (grepped, not fully read).

## 1. State per system
- **Posture combat (CombatCore: Config/WeaponStats/Moves/Sounds):** done, LOCKED as "combat patch" until playerbase testing; Fists/Katana/Black Rod/Executioner migrated, ~60 other weapons = phase 2. Old code in `ServerStorage.KuraiCombatOld`.
- **Stun/push/anim overlap:** done (round 4, `KuraiAnimFix`); qc-combat found no code fault, 2-player checks still listed in `qc-combat`.
- **Class framework (ClassService, StatsService, CastingService, `Abilities._Kit`):** done, flag `KuraiFlags.ClassesEnabled` true.
- **Taijutsu kit + AirGate:** done; owner hand-test pending; air-counter fix undecided.
- **Ninjutsu / Kenjutsu / Medical / Fuinjutsu / Genjutsu kits:** built on `Abilities._Kit`, `playtest-classes` all pass (2 projectile tunnelling fixes). Genjutsu has client part `KuraiGenjutsuClient`. Partial: passives and UI bits missing (below).
- **Handsign casting (Z -> signs -> element -> form -> M1):** done; `Abilities.Jutsu` forms Ball/Stream/Wall/Spear/Dome etc. Sign delay `StatsService.signDelay` (0.35s -> 0.05s). Wall rebuilt from Mud Wall. VFX forms: Ball/Stream v2/v3 built; Dome not confirmed.
- **Elements:** via Chakra Paper (Element1/2Known); how many/odds/clan influence open.
- **Cooldowns/test flags:** done; `/infinite` (default on), `/nocd`, `/class`, `/classes`, all elements/forms under `TestGrantOpen`; TESTING-tagged blocks in `ClassService`, `ClassService.isTrainingPlace`, `CastingService.natureAllowed`, `StatsService.cap`.
- **M player menu (`StarterGui.KuraiPlayerMenu`, Fable):** built; replaces old SkillTree M toggle; data from `Kurai.Remotes.GetPlayerInfo`. Key toggle untested.

## 2. Known bugs / open items
- Taijutsu air-counter: any jump+M1 hovers 0.3s; owner picks A (remove airCounter branch in `AirGate.fistAir`) or B (needs KnockedUp enemy <=8 studs). [HANDOFF, qc-classes]
- Leftover `ForceAir` on a player after air combos: check AirGate cleanup. [HANDOFF]
- Special blocks can loop after a stunning hit (DamageService stun paths only call `StopBlock`). [combat-anim-overlap]
- Menu: all 6 stats show 0/100 for test char (check `StatsService.getAll`; extra `rank` nil entry). M/Esc keys untested. [build-player-menu]
- Ninjutsu Shield hitbox cf fixed at cast, lags behind movement (followup says hitbox follow fixed; verify). [playtest-classes, build-classes-followup]
- Missing: Ninjutsu `firstSignFree`; Severing attack-speed x0.8; Tool Master throw cd x0.7; Genjutsu break X-key clash. [build-classes-followup]
- UI not built: ward alert, hidden seals view, Diagnose readout, Blackout vision circle, Mind's Eye marker. [followup, playtest-classes]
- Untested: Riposte/Disarm vs live attacker, WireTrap on moving target, Feint, 2-client Genjutsu, dome hit, real projectile reflect/absorb. [playtest-classes]
- Slice playtest: dash-cancel (Q) only PARTIAL; 0.4s jutsu gap not shown; many DefaultAnims fail to load in Studio (Launch/Air0/Air1 need live eye-check; they may fail live too, see the lead in [[roblox-library]]). [slice-playtest]
- Fireball root cause found in v3, Dome not confirmed; Dome tinted sphere weak visually. [fable-basic-jutsu-vfx-v3, codex audit]
- Release blockers: remove all TESTING blocks, set `TestGrantOpen` false; `paperEffects[element]` nil if element not one of 5. [HANDOFF]
- Streaming stream-out Opportunistic/radius undecided. [HANDOFF]

## 3. Next steps (value per token)
1. Owner decides air-counter A/B (one-line edit, no tokens until chosen).
2. Owner hand-test with `TEST-GUIDE.md`; collect failures as one list (cheapest bug source).
3. Fix M menu stat zeros (small, one script read).
4. 2-client QC run (qc-combat checklist + Genjutsu client + Riposte/Disarm).
5. Missing small passives (firstSignFree, Severing speed, Tool Master cd) in `Abilities._Kit`.
6. Fable pass for remaining class UI (ward alert, seals, readouts).
7. Jutsu VFX per form via Astra (Dome, Wall, Spear); owner approves the result afterwards (CREATIVE-QUEUE).
8. Release cleanup (TESTING removal) last.

## 4. Build prompts (next week)
**P1 Menu stats + AirGate cleanup (Sonnet low):**
Task: (a) in Studio read `StarterGui.KuraiPlayerMenu` + `Kurai.StatsBootstrap` GetPlayerInfo; find why 6 stats show 0/100 via `StatsService.getAll`; drop the nil `rank` entry. (b) grep `ForceAir` in `AirGate`; ensure it is cleared on combo end, death, dismount.
Rules: back up each script to `ServerStorage.KuraiCombatOld.<Name>_<tag>_<date>`; compile-check with `loadstring`; tag edits `-- FIX2026w52`; UpdateSourceAsync only; no Lighting; no publish.
Accept: menu shows real stats after `/class Taijutsu`; after 3 air combos `ForceAir` absent; reset class to Taijutsu and stats, remove dummies, stop playtest. Note `vault-inbox/<date>-fix-menu-airgate.md`.

**P2 Taijutsu air-counter (after owner picks A/B):**
Edit `Abilities.Taijutsu`/`AirGate.fistAir` per choice [A: remove airCounter branch; B: require enemy with KnockedUp <=8 studs]. Backup first, tag edit. Accept: jump+M1 no hover without trigger; with trigger counter works; ground combos and Q dash-cancel unchanged. Reset live data after playtest.

**P3 Missing class passives (Sonnet medium):**
In `Abilities._Kit` + Ninjutsu/Kenjutsu add: Ninjutsu `firstSignFree` (CastingService skips first sign delay), Severing attack speed x0.8, Tool Master throw cd x0.7. Back up `CastingService`, `Abilities.*` before editing; tag `-- PASSIVES`. Accept (dummy, `/nocd` off): first sign instant for Ninjutsu only; M1 interval x0.8/1.25 measured; throw cd 70%. Reset class/stats, remove dummies.

## 5. Open questions for owner
1. Air-counter: A (remove) or B (needs KnockedUp enemy)?
2. Elements: how many, odds, clan influence on Chakra Paper rolls?
3. Streaming stream-out Opportunistic/radius: choose?
4. Genjutsu break key: replace X to avoid clash?
5. When to strip TESTING code and set TestGrantOpen false (public opening date)?
