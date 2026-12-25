---
tags: [social-and-admin]
date: 2026-12-20
---
# Squad UI restyle (2026-12-20)

## What the squad UI is
- ScreenGui `StarterGui.Squads` > Frame `Squads` > Frame `Main` (Squad label, Leave/Create button, Invite button, InviteTextBox + PredictionLabel, Players list frame + UIListLayout).
- Client script: `StarterGui.Squads.Squads.Manager` (LocalScript). Its children: `SquadMember` (member-entry template: Bars.Health/Chakra Inner/Outer, TextLabel (TextButton, leader clicks to kick), ImageLabel colour marker), `PartyMarker` (head BillboardGui), `Values.currentParty`.
- Other references: `StarterGui.SkillTree.Handler` / `HandlerOld` toggle `PlayerGui.Squads.Enabled`. Server: `ServerScriptService.PlayerInteraction.PartySystem`; data in `ReplicatedStorage.PartySystem` (Parties, Remotes). Invites use the Roblox SendNotification core popup (not restyled, it's CoreGui).

## Reference style used
- `ReplicatedStorage.TOGStyle` (the TOG art/colour module the HUD, TopBar, Main, BountyHud already use): panel grey 70 @0.2 + 2px border (53,53,53) + diagonal lines texture rbxassetid://300134974 + 9-slice shadow rbxassetid://6015897843; title strip PanelDark (35,35,35) with warm lines; buttons grey 70 + 2px border 35; field grey 100; TitilliumWeb (SemiBold/Bold), white text with black stroke 0.75; square corners; diamond accent.
- Reference HUD: TOG health/chakra bar (red / blue with line texture), hotbar slots.

## What changed (all via TOGStyle helpers, originals saved in `TOG_Orig` attributes)
- `Main` is now a TOG panel card with shadow, header "SQUAD" (reuses the hidden `Squad` label: title strip + lines + diamond), Create/Leave and Invite side by side, InviteTextBox pops out to the right as a TOG field with placeholder "Player name...".
- Sizing now Scale-based: Main = 0.15 x 0.12 of the screen, UIAspectRatioConstraint 2.1 (height-dominant) + UISizeConstraint min 170x81 so it stays readable on phones. Position: left edge, ~30% down the screen (was offset-based ~150px).
- Players list sits under the card (scale, fits 8 members). `SquadMember` template is a TOG panel row: colour marker, name (TextScaled, max 18), health (red 196,48,48) and chakra (blue 64,150,224) bars on dark TOG meter tracks with lines texture + sheen; lag fill warm white. Fixed the bars' -0.03 offset.
- All texts TextScaled + UITextSizeConstraint; no names/paths/classes changed; decorations are `TOG_*` (none are Frames inside `Players`, so the Manager's clear loop is unaffected).
- Scripts edited: none (the hardcoded kick-hover colours red/white still fit).

## Backup / revert
- `ServerStorage.KuraiUIBackup.Squads_original_2026-12-20` (disabled copy). Or run `require(game.ReplicatedStorage.TOGStyle).revert(game.StarterGui.Squads)` (note: that would also revert the earlier TOG pass on its buttons).
- Note: screenshots in Edit mode need `StarterGui.ShowDevelopmentGui = true` temporarily (was restored to false).

## Playtest checklist
- [ ] Create squad: button text Create -> Leave, your own row appears under the card with bars filling.
- [ ] Invite: Invite button shows for leader; textbox opens to the right, autocomplete grey text shows, Enter sends.
- [ ] Accept/Deny invite notification; new member row appears with correct marker colour; head markers show.
- [ ] Health/chakra bars move and lag fill tweens.
- [ ] Leader hovers a member name -> red, click kicks; row removed.
- [ ] Leave: rows cleared, button back to Create.
- [ ] Invite expiry / squad deleted while in it.
- [ ] 8-member squad fits on screen; SkillTree open/close hides/shows squad UI.
- [ ] Mobile / small window: card min 170x81, text readable, no overlap with other left-side HUD.
