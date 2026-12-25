---
tags: [combat]
date: 2026-12-20
---
# Combat phase 1: owner's answers (2026-12-20)

- **Parry look and sound:** keep the existing assets for now (counter animation / Recoil, PARRY1 + Clash, sword sparks + flash). Revisit after the owner's playtest.
- **DamageService poison bug:** fixed (comment `KuraiOwner 2026-12-20`). The immunity check used the attacker and looked the data up by Player instance, so it errored on every player hit and never applied. Now an Orochimaru-morph player who **gets hit** is immune to poison. Playtest: "Orochimaru morph takes no poison; no DamageService error per hit".
- **Phase 2 (migrating the remaining weapons):** on hold until the owner has playtested fists, Katana, Black Rod, Executioner's Blade and the posture bar.
