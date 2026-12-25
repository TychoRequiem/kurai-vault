---
tags: [social-and-admin]
date: 2026-12-20
---
# Chat is local only (bubbles over heads)

**Owner decision 2026-12-20.** Done in Studio, not playtested.

## What changed
- `TextChatService.ChatWindowConfiguration.Enabled = false`: no chat window. The input bar stays so players can still type. Bubble chat on (MaxDistance 100 studs, as before).
- New `ServerScriptService.LocalChatOnly`: `RBXGeneral` and `RBXTeam` only deliver a message to players within the bubble distance (100 studs) of the speaker. Nobody else receives it at all.
- The old legacy `Chat.ClientChatModules.ChatSettings` already had bubble-only (ClassicChatEnabled false).

## Owner to do
- `TextChatService.ChatVersion` still says **LegacyChatService**, and scripts can't change it. In Studio: Explorer → TextChatService → Properties → ChatVersion → **TextChatService**. Roblox has retired legacy chat, so it most likely already runs as TextChatService, but setting it makes sure the new settings apply.

## Apply to
- Decisions: "Chat is local only: no chat window, bubbles over heads within 100 studs".
- `world/ui` page: chat section.
- Playtest queue: "2 players: messages show as bubbles only, no chat window; a player 150+ studs away gets nothing; jutsu shouts (Toad/Manda summoning) still show a bubble".
