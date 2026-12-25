---
tags: [combat]
date: 2026-12-20
---
# Combat server checks (CombatGuard)

**Done in Studio 2026-12-20, not playtested.**

## What changed
- New `ServerScriptService.Services.CombatGuard` (ModuleScript), `check(player, action, tool, state)`:
  - attacker alive with `Effects`
  - weapon remotes: the tool must be in the player's character (equipped), so backpack weapons and other players' weapons can't be fired
  - fist remotes: Light refused while holding any tool, Heavy refused while holding a non-weapon tool, Block refused when the held weapon has its own Block
  - Sub: server now refuses on SubCD, Gripping, ChakraSealed, Executable, NoSub, ChinoikeGenjutsu, SharinganGenjutsu
  - rate limits (s): Light/Heavy/Block 0.1, Sub 0.9, Push 0.35, Grip/Loot/Carry 0.5; Block release (`false`) is always allowed
- Guard line added (comment `KuraiCombatGuard`) to 100 weapon `Wep.<Light|Block>.Script` stubs (ServerStorage.JutsuTools 67 tools, Tools 4, Katana 1, BIN 1), the 5 `StarterPack.Combat V2` stubs, and `StarterPack.Grip.{Grip,Loot,Carry}.Script`.
- Grip/Loot/Carry already choose targets server-side within a few studs: range was fine.
- Weapons only have Light and Block remotes; M2 with a weapon uses the fist Heavy.

## Apply to
- `systems/combat` known issues: #2 fixed (cooldowns; range already server-side), #3 fixed, #4 fixed. Status "Fixed 2026-12-20, not playtested".
- Roadmap Phase 0 "Combat remotes": ✅ (not playtested).
- Playtest queue: add "CombatGuard: M1/M2/F/R/E with fists and with a weapon; combos still chain at normal click speed; block release never sticks; Sub refused during genjutsu; Grip/Carry/Loot a downed dummy".
