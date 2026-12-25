---
tags: [social-and-admin]
date: 2026-12-20
---
# Squad invites and pings: rate limits and validation

**Done in Studio 2026-12-20, not playtested (needs 2 players).** Script: `ServerScriptService.PlayerInteraction.PartySystem` (comment `KuraiP0`).

## What changed
- Per-player cooldowns: invite 2 s, ping 1 s, kick 1 s, create/leave 1 s, respond 0.5 s. Throttled calls return "Slow down".
- Name arguments must be strings of 1 to 40 characters; the respond argument must be a boolean.
- **Invites expire after 30 s.** Before, one pending invite locked the target out of all invites until they respawned. The lock is also cleared if the invite notification fails (`InvokeClient` is now in a `pcall`).
- Joining by invite now honours the Chunin exam cap of 3 (was hard-coded 8) and refuses if the squad no longer exists.
- **Pings:** the ping type must be a number that exists, and `Pos` must be a finite Vector3 within 600 studs of the sender. Missing teammates no longer error the loop.

## Not done
- Invite and update still use `InvokeClient` to the client (review item 2). A slow client can still hold the inviter's call; the pcall only covers errors.
- Duplicate `question` ping slot, global `GetPing` function.
- Two invites to different people can both pass the cap at invite time (cap is now checked at join, so this is fixed in practice).

## Apply to
- Roadmap Phase 0 "Squad pings and invites can be spammed": ✅ (not playtested).
- `systems/squads-and-social` known issues: mark ping/invite spam and pending-lock griefing fixed.
- Playtest queue: "2 players: invite repeatedly (second invite within 2 s says Slow down); decline, then re-invite; ignore an invite for 30 s then invite again (works); ping repeatedly (max one per second, teammates see it)."
