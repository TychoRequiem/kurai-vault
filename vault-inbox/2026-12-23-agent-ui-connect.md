---
tags: [ui, shop, missions, agent]
---
# Night ink connected to shops, boards and windows (main, version 927)

Picture: `ui-v3/connected-2026-12-23.jpg` (preview with test numbers). Tested by script in Edit with stand-in players, wrong and flooded requests included. **Not play-tested.**

## Check in the playtest
| Step | Expected |
|---|---|
| Click goods in the Leaf shop | New shop screen, starts on the clicked item, goods within 14 studs, real price, stock and ryo; no old text over the goods |
| E, then Shift+E on Kunais | One, then up to five; ryo and stock change; with a full pouch the line at the bottom says so |
| Second Katana; too little ryo; sold out | Line at the bottom, nothing charged |
| Walk about 18 studs away | Shop closes, mouse and movement back |
| Mission board without a squad, then with one | Reason at the bottom right; then only slips for the rank can be taken |
| Take a slip | Board closes, squad waits as before; when the mission starts, both squads' boards close |
| Training board, take one | Costs 100 mission experience, training starts, no old window as well |
| Kitchen, Bingo book: open, Esc | Closes; opening another window closes the first |
| Talk to someone with the shop open, and the other way round | Only the newest stays |
| Die, leave or teleport with a window open | Nothing left, mouse locked again, W A S D work |
| Main menu, water beside the character | No straight edge |

## Touched
- Packages: PlayerInteraction (new KuraiCounters, EconomyManager, MissionQueueSystem, ApartmentHandler), KuraiPlayers (LoadMenu picture), KuraiClient (new KuraiCounterClient), KuraiClassUI (View).
- Not a package, copy by hand to the village places: `ReplicatedStorage.KuraiInk` with Counter, Dialogue, Skin.
- Backups: `ServerStorage.KuraiCombatOld.<Name>_uiconnect_2026-12-23` (8). Old menu picture id: attribute `ImageBefore_uiconnect` on `LoadMenu...Scene.Feet`.
- Text check at 1366x768 and 1920x1080: only the words under a jutsu slot were cut off, now on more lines. Record, Squad, Settings fine.

## Changed behaviour
- Prices round up to whole ryo. The Gourd was charged twice and gave a second one: now once, and refused if already owned.

## Open
- Trainings and meditation do not close with Esc: they are activities, not windows. Roblox's own menu also opens on Esc.
- White Scarf models in `workspace.Shops` stand at old coordinates and sell through their own script: left alone.
- Dango, Onigiri and Shurikens plates have no item module, so they are not sold.
- The Empty Eight Triagrams Seal can be bought more than once (tool and module names differ).
- Nothing was found that opens the Contract window.