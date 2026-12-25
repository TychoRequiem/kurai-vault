---
tags: [classes]
date: 2026-12-20
---
# Build: temporary showcase/test mode (2026-12-20)
Gated by `ReplicatedStorage.KuraiFlags.TestGrantOpen`; everything tagged `TESTING` / `(showcase)`.

## Added
- `ServerScriptService.Kurai.ClassService`: block "BEGIN TESTING BLOCK (showcase …)" before `hookChat` (infinite loop, /infinite, /nocd, /class [Sub], /classes, join defaults, `KuraiTestMsg` remote) + 4 one-line `TESTING (showcase)` edits (chat hook call, auto-grant allNatures, modifier cap 8).
- `...Kurai.CastingService`: 5 one-liners: `KuraiNoCD` skips onCooldown/startCooldown; `KuraiInfinite` skips chakra cost; `KuraiDevAllNatures` bypasses form check and raises jutsu modifier cap to 8.
- `StarterPlayer.StarterPlayerScripts.KuraiTestConsole` (LocalScript): prints replies to the player's console.
- Attributes: `KuraiInfinite` (default ON; health+chakra refilled every 0.15 s, never inf), `KuraiNoCD` (default OFF), `KuraiDevAllNatures` (default ON).
- Guide: TEST-GUIDE.md "Chat commands (test build)".
- Backups: `ServerStorage.KuraiCombatOld.{ClassService,CastingService}_preShowcase_2026-12-20`.

## Remove for release
Delete the TESTING BLOCK (showcase) in ClassService, every line containing `TESTING (showcase)` in both scripts, the LocalScript, `Remotes.KuraiTestMsg`; or restore the backups (note: other TESTING lines predate this). Posture not refilled.

## Test results (one playtest)
- Chakra stayed 250/250 after Fire/Water/Earth casts, no paper; Water Dome (Ninjutsu-only form) cast as Taijutsu; 2-modifier jutsu cast.
- Cooldown still enforced by default (2nd Fire Ball = "cooldown"). /nocd toggled via handler.
- Health refilled 40->100 after TakeDamage; OFF -> stayed 80; ON -> 100; MaxHealth 100.
- DevGrant Medical then Taijutsu works; maxModifiers 8. Chat typing/`/class` text parsing not exercised (cannot type chat); handlers called directly.
- Note: playtest server's require() gave a separate module copy, so toggles were tested after calling init() on it. Ended: player Taijutsu, infinite default, play stopped.
