---
tags: [social-and-admin]
date: 2026-12-20
---
# Y-key marker (ping) investigation — 2026-12-20

## FIXED (main session, `KuraiUI 2026-12-20`)
- `StarterGui.pingcheck.LocalScript` was rewritten. The cursor always resets to normal (it used to be left as the busy cursor), on release, death, respawn and focus loss. The server call runs in the background, so it can't block the reset. There's no first-character dependency. The icon shown is now exactly the ping sent: 1 converge, 2 exclaim, 3 group, 4 healing, 5 question. Before, an off-by-one sent the wrong type.
- In the `LocalF` TeamPing handler, a new ping from the same player replaces the old marker. The marker stays in `workspace.Effects`; it used to be re-parented onto your Head and die with you. The sonar sound now actually plays (it was never parented). There are guards for unknown types and destroyed parts, and markers are cleared when the sender leaves.
- Backups: `ServerStorage.KuraiUIBackup` (`pingcheck_LocalScript_original_2026-12-20`, `LocalF_original_2026-12-20`). Server side unchanged. Solo players still get no ping (no party).
- Playtest: "hold Y cycles 5 icons, release pings the shown one; cursor back to normal every time (also when dying mid-hold); squadmate sees the marker + sound; pinging again replaces your old marker".

## Original investigation (read-only)

## Where the code is
- Client input: `StarterGui.pingcheck.LocalScript` (77 lines). ScreenGui `pingcheck` has `ResetOnSpawn=false` and 5 ImageLabels (group/question/exclaim/converge/healing) used only as cursor art refs.
- Remote: `ReplicatedStorage.PartySystem.Remotes.PingTeam` (RemoteFunction, `InvokeServer`).
- Server: `ServerScriptService.PlayerInteraction.PartySystem` lines 384-430 (`Pings` map, `GetPing`, `OnServerInvoke`); fires `ReplicatedStorage.TeamPing` to every party member.
- Receiver / marker UI: `StarterPlayer.StarterPlayerScripts.StarterPlayerScripts.LocalF` lines 338-384 (clones `LocalF.pingpart`, an anchored part with `pinggui` billboard + `pulsegui`).

## How it works
Hold Y -> cursor icon cycles through 5 ping icons every 0.7s (pingcheck 61-74). Release -> `InvokeServer(Cycle-1, mouse.Hit.p)`. Server rate-limits (1s), validates type/position (<=600 studs), finds the sender's party, and FireClients `TeamPing` to all members. Each client clones `pingpart`, shows the icon, and a Heartbeat loop pulses it + plays a sonar sound; after 18s it disconnects and destroys it. Solo players (no party) get nothing at all.

## Bugs (cause / location / fix)
1. **Cursor never resets (the main "UI doesn't fix itself")** — pingcheck line 68 sets `mouse.Icon = "rbxasset://SystemCursors/Wait"` (an hourglass/wait cursor) instead of `""`. Cursor stays a busy cursor after every ping. Fix: `mouse.Icon = ""`.
2. **Cleanup runs after a yielding call with no protection** — line 66 `InvokeServer` is before the reset (68). If the server returns early/errors/hangs (no party, throttle, invalid), or `GetMouse()` errors (see 3), the reset/`Cycle=1` is skipped and the icon is stuck on the last ping icon. Fix: reset icon/state first (or in a `pcall`/`task.spawn` around the invoke), set `Cycling=false` in all paths.
3. **`GetMouse` can error** — line 47 `workspace.Projectiles` is indexed directly; if missing it throws, the loop dies after `Cycling=false` is set but with icon stuck. Also `mouse.Hit.p` is nil-ish/sky -> very far point -> server drops it silently (>600 studs) with no feedback. Fix: `FindFirstChild`, clamp/raycast, and reset icon in all paths.
4. **Stale state on death/respawn** — LocalScript is in StarterGui with ResetOnSpawn=false, so it runs once; `character`, `humanoid`, `effects` (lines 1-10) are captured at start and never refreshed (unused, but `repeat wait()` / `WaitForChild("Effects")` at script start can hang the whole script if the first character lacks Effects). If you die mid-hold, the loop continues and invokes with a dead character (server rejects: no HRP) and icon stays stuck. Fix: listen to `humanoid.Died`/`CharacterAdded`; on death reset icon + `Cycling`; drop the unused vars.
5. **Marker re-parented onto the Head, destroyed on death** — LocalF line 367 `PingPart.Parent = char.Head` inside the Heartbeat pulse (done every pulse, odd/unintended; likely meant to parent the sound). When the character dies/respawns the marker is destroyed with the old head, while the Heartbeat connection keeps running until the 18s delay (`PingPart.pinggui` access then errors every frame; `Con:Disconnect()` at 345 would then run on the orphan). Marker disappears on death and spams errors. Fix: keep `PingPart` in `workspace.Effects`; parent the sound clone to PingPart; check `PingPart.Parent` in the loop and disconnect when nil.
6. **Markers pile up (no per-sender dedupe)** — each ping lives 18s with its own Heartbeat connection, tween and sound; server throttle is 1/s, so up to ~18 per sender per client. Old markers aren't cleared when the same player pings again, when the party disperses, or when the sender leaves. Fix: keep `activePings[senderName]`, destroy previous on new ping; clear on leave/party change.
7. **Spawned tween completion can set properties on a destroyed Pulse** (LocalF 372-376) — minor error spam on destroy. Fix: guard with `Pulse.Parent`.
8. **Client trusts `PingType` and `Name` blindly** (LocalF 352, 362) — indexes `pinggui[PingType]`/`PulseColor[PingType]`; fine now (server validates) but any nil/unknown type errors and leaves a half-built marker. Add `FindFirstChild` guard.
9. **Duplicate/odd ping ids** — Pings table has [0] and [5] both "question", so cycle 5 and "released at first icon" give the same result; `Truec = Cycle-1` is off-by-one prone (release immediately -> `Cycle` already 2 -> type 1; release at 5th -> 4 etc.; type 0/5 only reachable via edge cases). Cosmetic but confusing.

## Quality verdict
Functionally works but is fragile: it looks like a template/free-model ping system (global functions `CyclePings`/`GetMouse` with no `local`, deprecated `wait`/`:connect`/`.p`, unused variables, `repeat wait()` at startup) with state captured once and no teardown path. The server side is decent (throttle, type and range validation, party lookup), though it returns nothing to the client, loops all parties per ping, and matches by player Name. The client receiver has no lifecycle management (re-parenting to the Head, per-ping Heartbeat connections, no dedupe, no death/leave cleanup). Abuse risk is low (1/s throttle, 600-stud cap); the main problems are UI state and cleanup.

## Recommended fix plan
1. One-line fix first: `mouse.Icon = ""` (pingcheck line 68) — likely resolves most of the "UI stuck" the owner sees.
2. Rewrite the pingcheck loop: localize functions, `Cycling` and icon reset in a single `finish()` called on release, on `humanoid.Died`/`CharacterAdded`, and wrapped in `pcall`; make `InvokeServer` non-blocking (`task.spawn`) or switch to a RemoteEvent; guard `workspace.Projectiles`.
3. LocalF `TeamPing` handler: remove `PingPart.Parent = char.Head`; keep marker in `workspace.Effects`; one Heartbeat connection per marker that exits when the part is gone; `activePings[Name]` dedupe; clear on PlayerRemoving/party change; guard tween callbacks.
4. Optional: give feedback when not in a party (local-only ping or small notice), and fix the duplicate [0]/[5] ping ids.
