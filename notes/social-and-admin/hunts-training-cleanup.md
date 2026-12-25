---
tags: [social-and-admin]
date: 2026-12-20
---
# Hunts, training and cleanup (2026-12-20)

## What changed
- **Chakra Control training** (`ServerStorage.Trainings.Chakra Control`): reward ratio was `wins / math.min(wins+fails, 0.1)`, which is `wins * 10` for any win, so the clamp always paid the 14 cap and the 30% fail check never triggered. Now `wins / (wins + fails)`.
  - Before: any run with at least 1 win paid 14 XP (cap), regardless of accuracy.
  - After: `round(random(8,14) * ratio)`, clamp 0 to 14. Perfect run averages 11 XP (max 14); a 50% run about 5; at or below 30% fails (0 XP).
  - Other trainings per completed run (first-time, not the same training twice in a row): Kunai random 8-20 minus time/10 (clamp 1-30), Parkour random 8-26 minus time/10 (clamp 1-14), Rock 2-26 by drag distance. Average about 11-14. Chakra Control now matches.
- **Bounty missions** (`PlayerInteraction.BingoBook.BingoDataHandler`): if the target leaves, the hunters' mission is a SUCCESS ("Mission completed!"). Before it counted only if the target left in combat. Marked `-- KuraiOwner 2026-12-20`.

## Not done
- **Delete Chinoike genjutsu / SelfDamage:** NOT deleted. `OldKageSpecs.Chinoike["Blood Dragon Attack"]` is live. `ServerScriptService.CleanUp` flattens every spec ModuleScript into `ServerStorage.Jutsus`, `JutsuTools["Blood Dragon Attack"]` (granted by `AppearanceHandler` L1655 for the Ketsuryugan eye) requires `Jutsus["Blood Dragon Attack"]`, and its `Genjutsu` LocalScript is the only `SelfDamage` caller. So the remote and script stay too.
- **`REROLL` branch in `Dialouge Server Thing`:** NOT deleted. `ServerStorage.Dialogs.Hagoromo` line 17 fires `DialougeEvent:FireServer("REROLL")`, so the branch still opens the reroll purchase prompt. Only its post-prompt `if success and purchaseDetails then DataResetWithReroll` part is dead (the prompt returns nothing). Receipt handling is in `Purchases` (parked). Also note a second script with the same name sits in ServerScriptService (uses `DialogueEvent`, `PlayerDataService`, its own ProcessReceipt); looks stale, not touched.
- **Hunted player leaves counts as a death (all three hunts):** NOT added, because the premise does not match the code:
  - A grip kill does not remove a life today. In `StarterPack.Grip.Grip.Script` L466-493 and `DataStore.Handler` L2217 the decrement is stubbed (`Lives2.Value = Lives2.Value`). The only grip-kill death effects are BreakJoints, loot transfer, and `WIPE.Wipe` when `PermaDeath` is on. There is no hunt-kill reward code for Anbu or Akatsuki either (bounty "reward" is only the message; XP line commented out).
  - A leave penalty already exists for all three hunts: the shared `BeingHunted` tag makes `MiscHandler` L1822 set saved `Hunted = true`; `DataStore.Handler` L2168-2172 wipes the player (`WIPE.Wipe(player, true)`) on next join. That is harsher than a life loss, and it is saved with the player.
  - Anbu: the `AnbuHit` script already ends the hunt as succeeded when the victim leaves. Akatsuki has no end-state or reward logic.
  - Adding another life loss would be an invented raw write and would double-punish. Needs your call.
- No webhook log for the bounty leave (the bounty script has no webhook key; I did not add URLs).

## Apply to
- Questions for the owner: (a) is the existing wipe-on-rejoin enough as "counts as a death", or should it become a life loss once life loss is re-enabled? (b) Should grip kills really cost a life again? (c) Keep the `REROLL` prompt branch, or trim its dead tail?
- Docs: `docs/systems/death-and-lives.md` says "Lives2 -1 on grip kill"; correct it (stubbed) and add the wipe-on-rejoin hunt penalty.
- Playtest (deferred): Chakra Control with all wins, half wins, and spam of the remote (reward 14 / about 5 / fail); bounty mission where the target leaves (hunters see "Mission completed!"); target leaves not in combat (same); hunter leaves (still fail).
