---
tags: [classes]
date: 2026-12-20
---
# Build: 6-stat system (2026-12-20, agent: stats)

## Built
- `ServerScriptService.DataStore.Handler`: 16 new keys (keys table, datastore keys `KC_*`) + `addValue` entries after "Pants" (~L1839). Marked `KuraiClasses 2026-12-20`.
  - **Name change:** `Health` and `Chakra` already exist (saved current HP/chakra, NumberValue 9999999), so the stats are **`HealthStat`** and **`ChakraStat`** (like `NinjutsuStat`). `Strength` reuses the old unused `"Strength"` key (no addValue existed, so it was never written).
  - IntValue 0: HealthStat, ChakraStat, Strength, Dexterity, NinjutsuStat, HandsignSpeed, LevelXP, JutsuPoints; IntValue 1: Level. StringValue "": Class, Subclass, Utility; "[]": OwnedParts, Natures, RevealedNatures; "{}": Builds.
  - None is in `allowedStats`, so `Remotes.GetStat` never returns them (Natures stays hidden).
- `ServerScriptService.Kurai.StatsService` (ModuleScript) + `ServerScriptService.Kurai.StatsBootstrap` (Script).
- `StarterPlayer.StarterCharacterScripts.MiscHandler` (statsUpdated): switch branch for max HP / chakra.
- CombatCore **not edited**: posture max uses its existing `PostureMaxOverride` character attribute hook.

## API (`require(ServerScriptService.Kurai.StatsService)`)
Stat names: `Health, Chakra, Strength, Dexterity, Ninjutsu, HandsignSpeed` (aliases `HealthStat`, `ChakraStat`, `NinjutsuStat` accepted, so ClassData's `mainStats` works as is).
- `enabled()`: IsStudio or KuraiFlags.ClassesEnabled.
- `get(p, stat)` effective value = min(stored, cap). `getRaw(p, stat)` stored. `getAll(p)` → `{[stat]={value,raw,cap,main}, rank=tier}`.
- `cap(p, stat)`: rank cap (ClassData.Rules.rankCaps, fallback 20/40/60/80/100) if main stat, else floor(cap × offClassCapFrac 0.6).
- `mainStats(p)` / `isMainStat(p, stat)`: from ClassData.Classes[Class].mainStats; an `"A|B"` entry = the subclass `scaling` stat if set, else both.
- `train(p, stat, amount, source)` → `gained, newValue`. source `"train"` (default), `"use"` (each call capped at 0.25), `"admin"` (no bonus). Main stats ×1.25. Stops at cap. Fractions accumulate in memory per session (not saved). Fires `StatsService.Changed(p, stat, new)`.
- Derived: `baseMaxHealth` 150→600, `baseMaxChakra` 250→1150, `maxHealth`/`maxChakra` (incl. Senju ×1.2 / Uzumaki ×1.5, no skill/morph adds), `maxPosture` 100→130, `meleeMult(p, "Strength"|"Dexterity")` 1→1.6, `postureDamageMult` 1→1.3 (Str), `attackSpeedMult` 1→1.15 (Dex), `jutsuDamageMult` 1→1.6, `jutsuCostMult` 1→0.8, `signDelay` 0.35→0.12 s. Ninjutsu "first sign free" is CastingService's job.
- `rankTier(p)`, `applyPosture(p)`, `dataFolder(p)`.

## Rank mapping (`rankTier`)
Title first: contains kage / Advisor / Council / Clan Head → **Top**; Jounin/Jonin (incl. Special Jounin) → **Jonin**; Chuunin/Chunin → **Chunin**; Genin → **Genin**.
Otherwise (Academy Student, Rogue, Akatsuki, other) by numeric Rank: ≥20 Top, ≥14 Jonin, ≥8 Chunin, ≥3 Genin, else **Academy**.

## Applying (switch on only)
- MiscHandler `statsUpdated`: `kuraiStatsFor(LocalPlayer)` (player + module present + enabled) → MaxHealth = baseMaxHealth, Chakra.MaxValue = baseMaxChakra, and the title ladder (Akatsuki/kage/Genin/.../Rogue, old L768-800) is skipped. Everything after it is unchanged (Raidboss, morphs, Flak, Senju ×1.2, Uzumaki ×1.5, Immortal, Rej, Rock Cells) and the HP/chakra fraction is kept.
- **Live update:** with the switch on, MiscHandler also connects `HealthStat.Changed` / `ChakraStat.Changed` → `statsUpdated`, so max HP/chakra update immediately (and on every respawn). Note: Title/Rank changes don't call statsUpdated (same as before); caps refresh on the next stat/XP change or respawn.
- Posture: bootstrap sets `PostureMaxOverride` on spawn (+1 s) and on HealthStat change, and patches a live CombatCore state (`st.max`, `PostureMax` attr).
- Switch off: the old lines are inside `else` / `if not KuraiStats` blocks, unmodified; the HealthStat/ChakraStat connections aren't made; the bootstrap's apply does nothing; no override attribute is set, so CombatCore uses Config.postureMax. NPCs (no player) always take the old path. (Checked by reading the code, not by a second playtest.)

## Tested (1 Studio playtest, switch on via IsStudio)
- All 16 fields present with the right types/defaults on a fresh spawn.
- Health 0, Akafura, Academy: MaxHP 150, chakra 250, PostureMax 100 (override 100).
- HealthStat=50 at Academy → capped to 12 → MaxHP 204, posture 104 (live, no respawn). Title "Hokage" (Top, off-class cap 60) → MaxHP 375, posture 115. ChakraStat 100 → capped 60 → chakra 790.
- Senju at 0 → MaxHP 180; Uzumaki → chakra 375.
- train: Str +5 → 5; +50 → stops at 12 (off-class Academy cap); again → 0. 10 "use" calls of 1 → +2 Dex (0.25 each).
- Mults at Str 12/Dex 2: meleeMult(Str) 1.072, postureDamageMult 1.036, attackSpeedMult 1.003.
- All test values were set back (stats 0, Clan/Title restored). No errors in the output.

## Open items / needs from others
- Kit/framework agents: use `HealthStat`/`ChakraStat` (not Health/Chakra) if they read the values directly; prefer the API.
- No trainer hooks training stats yet (old trainings still give Experience). Who calls `train()` and the amounts are still to be decided.
- Talent effects (Vitality, Scientist, Quick Hands...) aren't on the new path except what MiscHandler applies later in the code. Decide whether talents stay after the wipe.
- Class switch rule: the stored value is kept and `get()` clamps it to the new cap (nothing is lost, so switching back restores it). Change it if the design wants decay.
- Level / LevelXP / JutsuPoints are stored only; nothing uses them yet.

## Owner change (2026-12-20): Kage HP
- A Jonin with full Health is ~500 HP (Health cap 80 -> 510), as the owner wanted. The **village Kage** (Title ending in 'kage', one per village) gets **+400 max HP** (`StatsService.KAGE_HP_BONUS`), so ~1000 at Health 100. Senju x1.2 still applies on top (Senju Kage ~1200). Code: `StatsService.isKage` / `baseMaxHealth`. Not playtested (pure formula change).
- **Kage chakra:** +400 (`KAGE_CHAKRA_BONUS`), so ~1550 at Chakra 100; Uzumaki x1.5 on top (owner: clan bonuses stay uncapped, that's their point). Jonin chakra stays ~970.
- **Uzumaki chakra is now x1.2** (was x1.5) in the new system (`StatsService.maxChakra`). The old live formula in MiscHandler (switch off) still uses x1.5 until launch. Uzumaki Kage ~1860.
