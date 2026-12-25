---
tags: [review]
status: snapshot
updated: 2026-12-19
---
# Squads & social review (read-only)

> System page: [[systems/squads-and-social]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1. How it works
- Server: ServerScriptService.PlayerInteraction.PartySystem (410 lines). RemoteFunctions in ReplicatedStorage.PartySystem.Remotes: CreateParty(L20), LeaveParty(L57), SendRequest(L95), RequestResponse(L188), KickRequest(L283), PingTeam(L359). Parties are Folders in ReplicatedStorage.PartySystem.Parties, cloned from script.PartyTemplate/MemberTemplate (Members/<name> with IsLeader, Position, Color). Max 8 (3 in Chunin Exams). Invites only to same village or mutual allies (L150-168).
- Client: StarterGui.Squads.Squads.Manager (decompiled Synapse code): Create/Leave button, invite textbox with name autocomplete, member bars (health/chakra from Effects.Chakra), head markers (PartyMarker), click name to kick (leader).
- Invites: server calls client ResponseGui:InvokeClient -> SetCore notification (Accept/Deny).
- Friendly fire: AttackService L41-52 skips targets sharing a party only if jutsu Info.NoSquad is set (opt-in per jutsu). Clone jutsus etc. read Parties directly.
- Leaderboard: ServerScriptService.PlayerInteraction.Leaderboard (47 lines) fires LeaderboardHandler "Add/Update/Delete" with village, clan, name, title, OnDuty. UI StarterGui.Leaderboard. Carry: StarterPack.Grip.Carry RemoteEvent (not reviewed in depth). Chat uses TextChatService.
- Other consumers: MissionQueueSystem, ChuninExams/JouninExams, BingoDataHandler, Assassinate/Supplies missions, ReplicatedStorage.Shared.getNear.

## 2. Bugs
- PartySystem:20-55 CreateParty returns the party but never stamps/validates Mission/Queue; fine. BUT Leave (L57-93): members are re-numbered/promoted (L63-77) BEFORE the Mission check at L79 `return`, so leaving during a mission returns nil after positions already shifted -> positions/leader duplicated while player stays in party (corruption). Move the check to the top.
- LeaveParty when leader leaves: only promotes if the next member's Position becomes 1; fine, but the leader's own old Position never reset for others by Kick.
- KickRequest L317: destroys member but does NOT renumber positions/colors/leader (unlike Leave); gaps in Position, duplicate colors. Also no Mission/Queue/Chunin-stage check, so leader can kick mid-mission/exam. Also Update:InvokeClient(sendTo) (L318) can hang the kick handler if target client is unresponsive/leaves.
- SendRequest L140: `outgoingRequests[sendTo.Name]` keyed by name; one pending invite per target globally -> anyone can block a player from receiving invites by spamming an invite (griefing, no expiry). Entry cleared only on respond or CharacterRemoving (L277-281) -> player respawn silently cancels the invite while notification (Duration=math.huge) stays; a later Accept returns "Too lazy to put reason." Requests never expire.
- SendRequest L163 InvokeClient to target before returning: malicious/slow target client can yield the inviter's request indefinitely; also if the client errors, outgoingRequests stays set permanently (blocked until respawn).
- RequestResponse L208/253: hard-coded 8, ignores Chunin limit of 3 -> invite flow in exams can exceed 3 (inviter is checked at invite time, but two invites to different people both pass, then both join).
- RequestResponse L197-205 sets `canjoin` then returns, dead code. If neither branch matches (e.g. response not true/false, or full + canjoin) function returns nil and request stays.
- RequestResponse: joining removes player from old party but skips the Chunin stage check LeaveParty has; also leaves a leaderless party if leader accepts into another party (promotion done, OK) but does not call Update on old party members.
- RequestResponse L248: Update:InvokeClient(player,...) - client handler Manager L277 returns "Squad doesn't exist" if the folder hasn't replicated yet (race) and never sets currentParty -> UI shows no squad although server added the member. Client relies on CreateParty return/Update only; no initial sync for players that join mid-game or rejoin (no ChildAdded watch on Parties).
- Manager L173: `currentParty.Value.Members:FindFirstChild(LocalPlayer.Name).IsLeader` errors (nil index) when a member is added right after local player was kicked/left. L106 `u15` can be nil (character not in workspace.Alive yet) -> error at L107.
- Manager L169: `GetPlayerFromCharacter(u15).CharacterAdded` errors if u15 nil.
- Manager L136/154: Size-changed connections created inside v22() are never disconnected on respawn -> duplicate tweens accumulate each respawn.
- Manager L77: u6[p1.Name] may be nil when u8 runs (u8 called at L201 before? u6[p3.Name] set L189 before, OK) but MarkerColorChanged overwrites previous connection (leak) when u8 runs again on respawn (L203-206).
- Manager L15-21: invite uses FocusLost; Text replaced with server response string (L19), so error message sits in the textbox and is then used as a name prefix by autocomplete.
- PingTeam L359-380: no cooldown, `Pos` unvalidated, FireClient(TeamMember) when TeamMember nil (member left mid-iteration) errors; Pings[5] duplicates "question". GetPing is a global function.
- Leaderboard L5-6: `wait(5)` after PlayerAdded; if player leaves before, "Add" still fires after "Delete" -> ghost entry. Existing-player replay uses WaitForChild 5s per player sequentially (up to 5s * N). L12 sends OnDuty Instance across remote (fine) but `Rank` update listener fires `Update` with no rank sent. Late joiner replay (L31-38) passes OnDuty, "Add" at L9 does not.
- Leaderboard shows `Title`/Village from server stats -> fine, but the "Add" uses stats.Title before it may be loaded (DataStore).

## 3. Exploits / trust
- All remotes are server-checked for membership/leader (good), but: SendRequest/Kick accept any string name; no type check (`sendToName` non-string -> error, harmless).
- PingTeam: client-supplied Pos broadcast to teammates; spam flood / fake ping location. Needs rate limit.
- Invite spam: unlimited SendRequest calls with no cooldown -> notification spam to target (Duration=math.huge, stacks) and the pending-lock griefing noted above.
- Friendly-fire is opt-in via Info.NoSquad per jutsu: any jutsu missing the flag hits squadmates; squad membership is also an exploit vector for "no-hit" (invite alt, farm bounty/mission together). Squad also used to bypass? Mission/Queue state is stored in replicated Value objects in ReplicatedStorage (readable by clients, but only server writes unless a client script can; verify nothing under PartySystem is client-writable).
- Parties live in ReplicatedStorage: any server script (jutsu scripts in ServerStorage, 20+ copies) read them directly; MissionQueueSystem trusts `Event:Fire(party)` from a BindableEvent (server-only, OK).
- Leaving squad right before Chunin Exams check: CreateParty returns nil for kages but LeaveParty only blocks while stage>0; fine.
- Names as identity: Players with same Name impossible; but DisplayName used for bars is read from Effects.DisplayName (character-owned folder, server writes) - OK.

## 4. Performance
- Every operation scans all parties (`for ... in parties:GetChildren()`) - O(parties) several times; fine at small scale. Jutsu/AttackService scan all Parties per candidate target per hit (AttackService L31-52: workspace.Alive x Parties x FindFirstChild) -> O(targets*parties) per attack; should cache a name->party map.
- Manager prints "Matching Query" on every keystroke (L31); iterates all players each change.
- Per-member Humanoid/Chakra tween connections leak on respawn (see bugs). Leaderboard replay WaitForChild serial.
- Dead scripts: ServerStorage.BIN.SquadsOld, SkillTree.HandlerOld, StarterCharacterScripts.MiscHandlerBROKEN, JouninExams (copy of ChuninExams, mostly commented) - clutter.

## 5. Design weaknesses & recommendations (priority)
1. HIGH: Fix LeaveParty ordering (check Mission/Queue/Chunin stage before renumbering) and make Kick reuse one shared `removeMember()` helper (renumber, recolor, promote, Mission/Queue/exam guards, no InvokeClient). Same helper for Leave/Join/PlayerRemoving (code is triplicated at L61-80, L214-235, L386-407).
2. HIGH: Replace InvokeClient (L163, L248, L318) with RemoteEvents / attribute-driven UI; never yield on client. Add invite expiry (30s), key requests by (target,inviter), cooldown per inviter, cap pending invites.
3. HIGH: Make squad friendly-fire default-on in AttackService (skip squadmates unless a jutsu opts out), and build a cached name->party lookup instead of nested loops.
4. MED: Server-validate chunin max in RequestResponse; apply Chunin guards consistently.
5. MED: Client Manager: nil guards at L106/L169/L173; disconnect old connections on respawn; add initial sync for existing party (Parties.ChildAdded) so rejoin/race doesn't leave UI blank; rewrite decompiled code cleanly; remove debug print.
6. MED: PingTeam rate limit + clamp/validate Pos, nil-check TeamMember.
7. LOW: Leaderboard: cancel Add if player gone; replay without serial waits; include Rank in Update.
8. LOW: Delete old/broken copies; "Too lazy to put reason." message -> real text. Note: no trade/give-item system exists in the squad/PlayerInteraction scripts I reviewed (PlayerInteraction folder is mostly Economy/Mine/Bingo/Missions); Carry (StarterPack.Grip.Carry) and TextChatService phrases were only located, not audited.
Not reviewed in depth: Grip/Carry server script, chat phrase scripts, Squad benefits (none found beyond marker colours/pings/missions).
