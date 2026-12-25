---
tags: [world]
status: current
updated: 2026-12-20
---
# UI

All UI is restyled to match the TOG reference look. TOG images and visual values may be used; TOG scripts may not.

## Style system
- Module `ReplicatedStorage.TOGStyle`: assets, colours, fonts (TitilliumWeb, Balthazar where TOG uses it), helpers and `revert(root)`.
- Original values are kept in the `TOG_Orig` attribute; added pieces are named `TOG_*`. QoL Theme wraps TOGStyle.

## Pieces
| Piece | Where | Notes |
|---|---|---|
| Health bar | `StarterGui.Main.TOGHud` | TOG art, 507×125 at scale 0.8, centred above the hotbar, cropped by `HUDClip`, `LeftBracket` end cap. Numbers and a `Status` line (Combat, Knocked, Sealed, Locked, Starving) driven by the `Extras` LocalScript. Added pieces carry `TOGExtra`. |
| Old HUD | `StarterGui.Main.KuraiHud` | Rejected design, hidden and disabled. |
| Katana/consumable meter | `Inventory.InventoryHandler.Tool.Color/SageColor` | TOG gold meter. |
| Leaderboard | | Village colour stripe and tint behind the row art. Stone is clay brown (168,118,74). |
| Settings | `StarterGui.TopBar.Settings` | Reset Keybinds button restyled (not yet seen on screen). |
| Ryo menu | | Above the health bar. |
| Admin panel | `DevStuff.ModGuiHandler.AdminPanel` | F2 or ADMIN button; see [[systems/admin-and-security]]. |
| Load menu | `ServerScriptService.LoadMenu.Load` | Covers the screen until the player stands at their spawn. |

## Planned
- A **player menu** showing health and village (owner request, not built).

Screenshots: `progress/ui/ui-*`, TOG references `progress/ui/tog-*`.
