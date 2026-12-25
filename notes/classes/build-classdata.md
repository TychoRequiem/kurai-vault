---
tags: [classes]
date: 2026-12-20
---
# Build note: ClassData (2026-12-20)

**Path:** `ReplicatedStorage.Kurai.ClassData` (ModuleScript, pure data). Also created `ReplicatedStorage.Kurai` folder and `ReplicatedStorage.KuraiFlags.ClassesEnabled` (BoolValue, false).

## Contents
`Version = 1`, `Classes` (6, each with passive, subclasses, utility), `Subclasses` (18), `Parts`, `Utility[classId]`, `Jutsu` (Natures 1-5, Forms 1-5 + 61-66, Modifiers 1-5 + 61-66, Advantage), `Rules`.

| Class | Actions | Modifiers | Subclasses |
|---|---|---|---|
| Taijutsu | 11 | 11 | 3 |
| Kenjutsu | 9 | 11 | 3 |
| Ninjutsu | 6 | 7 | 3 |
| Genjutsu | 9 | 9 | 3 |
| Medical | 9 | 9 | 3 |
| Fuinjutsu | 9 | 10 | 3 |

Part ids: `Tai_`, `Ken_`, `Nin_`, `Gen_`, `Med_`, `Fuin_` + PascalName. Header comment says all numbers are first-pass tuning values.

## Unlock source scheme (immersion rule)
Every part has `unlock.source` (requirements stay in `unlock.rank/stat/subclass/loot`). Filled by rule, then overrides:
- no requirement -> `{kind="lesson", lesson=<academy lesson>}`
- Genin rank -> `{kind="teacher", who="<class instructor> (after graduating)"}`
- Chunin rank -> `{kind="exam", exam="Chunin"}`
- stat-only (Heavy/Quick/Potent/Deep...) -> `{kind="insight", trigger=...}` (one line each)
- stat OR loot (Chakra Burst, Infused) -> `{kind="scroll", from=...}`
- subclass parts -> `{kind="teacher", who="<subclass mentor> (after the Chunin exam)"}`
- ~13 hand overrides (e.g. Tai_Counter = parry 30 attacks insight, Ken_Disarm = event, Med_Revive = event, Fuin_Release = scroll).
The content agents can swap any source later; it is data only.

## Choices where drafts were silent
- Taijutsu 2-key codes, single-key moves (Burst Step/Brace/Recover) dropped per owner; Ninjutsu has no Shadow Step; Medical passive has no squad-health; Battle Healer passive = half-rate combat regen + self-heal +25%.
- Genjutsu used as written (X break key not in data; `disruptPresses`/`extraPresses` values exist for it).
- Ninjutsu subclass "Form 66 / Modifier 66" must be subclass.action/modifier (Parts of kind Action/Modifier), so they are parts with `values.jutsuSlot` / `values.jutsuCode="66"` and `jutsu` tag; chakra = jutsu base. `Jutsu.Forms["66"]`/`Modifiers["66"]` carry `bySubclass = {subId = partId}`. The framework must not allow these on G/V/C.
- Ninjutsu class parts: Quick, Heavy, Infused (Genin), Wide. Jutsu Forms flagged `everyone` = Ball, Stream, Wall.
- Stat names: Strength, Dexterity, NinjutsuStat. Qualify lessons: Taijutsu, Weapons, Ninjutsu, Genjutsu, Medical, Sealing. Medical/Genjutsu qualify on Chakra 10, Fuinjutsu on NinjutsuStat 10.
- `unlock.stat` + `unlock.loot` together = stat OR loot.
- Incompatibilities are symmetric (linked in-module): Heavy/Quick pairs, Rising/Diving, Rising/Launch, Rising/AirStrike, Spin/Diving, Feint/Double, Feint/Cleave, Quick/Potent, Quick/Deep, healing actions vs damage modifiers (Numbing, Severing, Drain, Toxic), Area vs single-target genjutsu (Bind, Torment, Puppet Mind), Reflect/Quick.
- Natures carry an extra `values` table; Forms have `bySubclass` only on 66.

## Checks (execute_luau, Edit): PASS
All 6 classes present, 18 subclasses with correct action/modifier kind, class and unlock.subclass; every part has a source; all incompatible ids exist; Forms/Modifiers codes prefix-free; codes 1-5, 61-66 present; Natures 1-5 present.

## Needs from others
None. Utility is descriptive only (no executor).
