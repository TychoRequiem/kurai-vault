---
tags: [social-and-admin]
date: 2026-12-20
---
# Kage actions re-checked on the server

**Done in Studio 2026-12-20, not playtested.** Script: `ServerScriptService.PlayerInteraction.Economy.EconomyGui` (comment `KuraiKageCheck`).

## What changed
- New `stillLeader()` runs at the start of all 23 village-leader handlers. The player must still be in that village with a title containing "kage", or Advisor/Council for the limited panel. If not, the action is refused and the panel is removed. Before this, the panel kept its powers after the title or village was lost.
- `isPlayer()` check on every player argument.
- **Exile:** a leader can't exile themself or another Kage/Advisor/Council. 10 s between exiles. Each exile is logged to the economy webhook.
- **Recall rogue:** fixed the precedence bug (`not a == b`), so a Kage can now only recall rogues whose headband is from their own village.
- **Titles:** only the fixed title list. Custom titles could never apply anyway, and that path called the text filter on every click with no pcall. Negative prices are treated as 0.
- **Anbu:** bug fixed. The old check `Bank < price and Anbu < max` let the bank go negative and ignored the 5-Anbu cap. Now it refuses if the bank is short, the cap is reached, or the target is already Anbu.
- **Tax / BuyStock:** type checks on the numbers (NaN refused).
- **Migrate:** target validated, can't migrate yourself, nil-character guard.

## Not done (still open)
- Title promotion logic in the client `MiscHandler` (review item 4).
- Six duplicate KageChair Seat scripts and their polling loop.
- `string.find(title, "kage")` substring matching (review item 5).

## Apply to
- Roadmap Phase 0 "Kage actions not re-checked; title prices could add bank money": ✅ (not playtested).
- `systems/clans-and-villages` known issues: mark the matching ones fixed. Add the Anbu bank bug as found and fixed.
- Playtest queue: "As a Kage: change a title, appoint Anbu (bank goes down once, refused at 5), exile (refused on another leader, 10 s gap), recall a rogue of your headband only; then lose the Kage title and check the panel stops working".
