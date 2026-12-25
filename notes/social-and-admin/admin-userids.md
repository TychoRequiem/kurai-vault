---
tags: [social-and-admin]
date: 2026-12-20
---
# Admin lists by UserId; GiveCoolGui off

**Done in Studio 2026-12-20, not playtested.**

## What changed
- `ServerScriptService.DevStuff.ModGuiHandler`: `whitelist`, `CMWhitelist`, `wl2` and `TestServer` are keyed by UserId (comment `KuraiAdminIds`, names kept as comments). The 8 admins' UserIds were resolved from their current usernames on 2026-12-20. `playerAdded` gives the panel once (before this, Studio gave it twice) and the loop for players already in the server reuses it.
- Adonis `Workspace.Adonis_Loader.Config.Settings`: Creators (7 names) and Admins (`xKinG1342`) are now plain UserIds. Note: `11100life` is a ModGui admin but not an Adonis Creator, and `xKinG1342` is an Adonis Admin but not a ModGui admin. Owner to confirm both.
- `DevStuff.ErrorLogger.GiveCoolGui :3.givejutsu:D.LocalScript.Script` disabled (`DisabledReason`). It granted any skill name with no check. Its parent was already disabled, so it was unreachable, but it's now off too. The AdminPanel replaces it.

## Apply to
- Roadmap Phase 0 "Admin list by username → UserIds; GiveCoolGui": ✅ (not playtested).
- `systems/admin-and-security`: mark the name-based whitelist and GiveCoolGui issues fixed; add the Adonis note above as an owner question.
- Playtest queue: "Admin panel still opens for an admin (F2) in Studio and on a live test server; a non-admin account gets nothing".
