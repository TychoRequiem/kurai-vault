---
tags: [classes]
date: 2026-12-20
---
# Player menu (M) — build + review, 2026-12-20

## Paths
- `StarterGui.KuraiPlayerMenu` (ScreenGui, ResetOnSpawn false, attribute `MenuKey="M"`)
  - `View` (ModuleScript): builds/renders the "Shinobi Record" window in TOG style
  - `Controller` (LocalScript): input, data polling, gating
- Server: `ServerScriptService.Kurai.StatsBootstrap` (bottom), `ReplicatedStorage.Kurai.Remotes.GetPlayerInfo`
- Old skill tree: `StarterGui.SkillTree.Handler` line 140

## Open / close
- M toggles (key from `MenuKey` attribute). Esc or the "Close [M]" button closes.
- Not opened while typing (focused TextBox / processed input) or while the K training screen (`KuraiClassUI.Training`) is visible; it closes if K opens.
- The root is a full-screen TextButton with `Modal = true`, so the mouse is free while it is open.
- Only active when `KuraiFlags.ClassesEnabled` is true or in Studio. While active, the controller sets the player attribute `KuraiPlayerMenuActive`.

## Data
- The RemoteFunction is polled every 2 s while the menu is open. The client gives up on a call after 4 s, and on a miss it shows the last data or "The record is not at hand."
- The server returns the caller's own data only and is limited to 1 call per 0.5 s per player. It returns name, village, clan, age, title, rank, rankTier, ryo, class, subclass, passive, utility, stats, revealed elements and elementSlots=2.

## Sections
Profile (name, title, village, clan, age, rank, ryo) · class / subclass / passive / utility · 6 attributes with value/cap bars, main stats marked with a gold diamond · Chakra Nature with 2 slots; unrevealed slots show "???".

## Old SkillTree change
- When `KuraiPlayerMenuActive` is set, the Handler skips its M branch.
- Backup: `ServerStorage.KuraiUIBackup.SkillTree_Handler_original_2026-12-20`.

## Review
- Read the Controller, the View render/open/close code and the server handler. No real bugs found, so no edits were made.
- Remote timeout, nil data, refresh-loop shutdown (token + isOpen), respawn (ResetOnSpawn false), input gating and caller-only data all look correct.

## Playtest
- Spawned via Load RemoteEvent; `KuraiPlayerMenuActive` = true.
- VirtualInputManager key events are blocked, so the M key path was not exercised live.
- Rendered the View in a temporary test ScreenGui using live GetPlayerInfo data: Tycho, Stone/Akafura, Academy · 2, Ninjutsu + Chakra Control passive, mains Chakra/Ninjutsu/Handsign Speed, 2× "???". Closed it and removed the test GUI.
- No errors from the menu in the console.
- Screenshot: `progress/ui/player-menu-2026-12-20.jpg`

## Open issues
- The M key toggle, Esc close and the old SkillTree staying shut need a manual key test (code-level gating looks fine).
- All 6 stats show 0/100 for the test character. Check that `StatsService.getAll` returns real values and not unset data.
- `StatsService.getAll` also returns an extra `rank` entry (value nil). The View ignores it, but it is untidy.
- Esc also opens the Roblox core menu at the same time. This is harmless.
