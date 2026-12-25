---
tags: [social-and-admin]
date: 2026-12-20
---
# Safe server shutdown in the admin panel (2026-12-20)

The owner asked for a safe server shutdown in the admin panel's Server tab.

- **Client** (`DevStuff.ModGuiHandler.AdminPanel.PanelClient`, `KuraiAdmin 2026-12-20`): a "Shutdown" section in the Server tab with a red SAFE SHUTDOWN button and a confirm dialog. `SafeShutdown` was added to the remote list.
- **Remote:** `ModGuiHandler.ModGui.SafeShutdown` (RemoteEvent, cloned per admin like the other panel remotes).
- **Server** (`ModGuiHandler` inside `giveGui`):
  - Only the admin who owns that panel can fire it (others are kicked); it's refused for community mods, and it runs once per server (`_G.KuraiShuttingDown`).
  - It's logged to the ModGui webhook.
  - New joins are refused. A 15 s countdown goes to everyone through `ReplicatedStorage.QoL.Notice`.
  - Then every player gets their `InCombat`/`Hunted`/`InBeserk` flags cleared, the `BeingHunted` tag removed, the Combat effect removed and an iFrame added. That way nobody gets the combat-log or hunted-leave wipe.
  - After a 1 s wait, players are kicked one by one ("The server was shut down by staff. Your data has been saved."). Data saves through the normal leave path, and the `DataStore.Handler` BindToClose waits 7.5 s.
- Note: a hunted player escapes the hunt through this. That's intended, since it's a staff action.
- Playtest (needs a real server, BindToClose is skipped in Studio): "admin → Server tab → Safe shutdown → confirm: countdown notices, everyone kicked with message, rejoin → data intact, no wipe even if you were in combat/hunted".
