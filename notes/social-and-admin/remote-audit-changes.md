---
tags: [social-and-admin]
date: 2026-12-20
---
# Remote audit: dangerous handlers fixed, rest ranked

**Done in Studio 2026-12-20, not playtested.** Full table: `archive/reviews/remote-audit.md`. Scan covered 498 scripts with `OnServerEvent` / `OnServerInvoke`.

## What changed (comment `KuraiP0`)
- `ServerScriptService.SelfDamage`: the client packet was passed straight to the damage service. Now only a validated damage number is used, capped at 20% of max HP, 1 s apart.
- `...Akatsuki.Hunt.Frame.Hunt.StartHunt`: only a player with the Akatsuki title can start a hunt, on another real player, once per 30 s. Before, anyone could target anyone, and a bad name errored the script.
- `ServerStorage.Trainings.Chakra Control`: the remote handler read the player argument as `won`, so every event counted as a win. Fixed the signature, sender and type checks, 40 event cap.
- `ServerScriptService.Lizard Turret`: uses the server's character instead of the client's argument; 5 s cooldown; nil guards.
- `...Apartments.ApartmentHandler` MakeFood: type check, 0.5 s rate limit.

## Not done
- Chakra Control reward formula (`wins / min(wins+fails, 0.1)` is always `wins * 10`): changing it changes rewards, left for the owner.
- Flying Thunder God remotes, `GetStat` argument handling, Collector `Death` spam, DialougeEvent REROLL dead branch, rate limits on the ~380 tool-bound remotes. All listed in the audit.
- NewLife, ClanReroll, FinishJob, Loot: no remotes with those names exist; they are dialog actions or purchase products.

## Apply to
- Roadmap Phase 0 "Audit of the ~1,000 other remotes": ✅ for the triage and the clearly dangerous ones; keep a follow-up for the open list (link `archive/reviews/remote-audit.md`).
- `systems/admin-and-security` known issues: add the five fixed handlers; list the open ones from the audit.
- Playtest queue: "Do Chakra Control training (rewards still arrive); join as Akatsuki and start a hunt (works), as another title (nothing happens); Lizard Turret fires once per 5 s; cook food in an apartment."
