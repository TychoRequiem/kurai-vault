# Publishing list, 23 December

Measured at 06:45: every package in main compared with its newest published version (`tools/package_check.luau`). 40 differ, 45 are the same.
Run the check again just before publishing: work done after 06:45 can add to the list.

## 1. Owner, in main: publish 40 packages
Right-click the package, "Publish to Package". Claude selects them in the Explorer first. (The Roblox page describes this one at a time; try it on the whole selection once.)
- **ServerScriptService (7):** KuraiTravel (first), DataStore, KuraiProgress, PlayerInteraction, KuraiWorld, Services, KuraiPlayers. **Also** Kurai.
- **ServerStorage (8):** Aero, Assets, Jutsus, JutsuTools, Missions, Morphs, Throwables, Tools
- **ReplicatedStorage (4):** Assets, DefaultAnims, KageCloaks, QoL
- **StarterGui (12):** AreaGui, BountyHud, ComboCounter, KuraiClassUI, KuraiPlayerMenu, KuraiServerInfo, Leaderboard, Main, Prompts, Shop, Squads, TopBar
- **StarterPlayer (8):** KuraiClient, StarterPlayerScripts, Animate, AppearanceHandler, Input, KuraiPostureBar, MiscHandler, Tilt
Claude then runs the check in main: DIFF has to be 0.

## 2. Owner, in Leaf, Sand and Mist: get the new versions
"Update All" skips packages that were changed in the village itself, and there are some. So: Claude selects them, owner right-clicks, "Get Latest For Selected Packages". Claude runs the check: DIFF has to be 0.

## 3. Everything outside the packages
Claude makes two folders in main (`KuraiMove` with `tools/village_move.luau`, `KuraiNPCMove` with `world-art/leaf/npc-into-leaf.luau`, WRITE = true). `KuraiNPCMove` also carries all clothing, masks, item looks and the ink pictures (KuraiClothing, KuraiWardrobeNet, KuraiItemLooks, KuraiInk, KuraiClothFar). Owner copies both (Ctrl+C) and pastes them into ServerStorage of each village (Ctrl+Shift+V). Claude runs the scripts there, first listing, then writing.
Then Claude: Mist `PlaceRole` = "Mist"; Sand gets arrival part "Mist" and its gate; one playtest per village, then `NPCSystem` on.

## 4. Owner publishes the places
Leaf, Sand, Mist, main last. Device support: Computer only.

Not proven: the village half of `village_move.luau` and all three `npc-into-*.luau` have never run in a village.