---
tags: [social-and-admin]
date: 2026-12-20
---
# Intro / nametag bug: findings (no code changed)
Date 2026-12-20. Status: **STOPPED, needs design decision.** No Studio edits, no backups, no playtest.

## Root cause
The introduction system **does not exist in code yet**. It is only a design note (`next-overhaul-character-stats-jutsu.md` lines 77-80: stranger = nothing shown, known = name+title, how you get known = "open"). Grep for Introduc/Known/Stranger/Acquaint/Recogni finds nothing relevant (only ClassData Phantom blurb).
Names show for everyone because:
1. `StarterPlayer.StarterCharacterScripts.AppearanceHandler` (server Script, Legacy) lines ~386-403 sets `humanoid.DisplayName = Effects.DisplayName.Value` (full character name) every Heartbeat; it replicates to all clients. (Hidden effect swaps it to an invisible char.)
2. StarterCharacter Humanoid: DisplayDistanceType=Viewer, NameDisplayDistance=35, so Roblox's default nameplate shows it to everyone within 35 studs.
3. `StarterPlayer.StarterPlayerScripts.StarterPlayerScripts.LocalF` ~1015-1022 also writes `cHum.DisplayName` into the custom `HealthTag` (name above others' health bars): a second place names show.
No TESTING/TestGrantOpen code reveals names.

## Not fixed because
A fix needs a who-knows-whom store (server table + replication), a way to become known (decision: introduction action? chat? proximity?), and a client renderer for both default nameplate and HealthTag. Stranger-only hiding is easy (hide others' nameplate + HealthTag name) but nobody could ever be introduced.

## Options
A (interim, small): client hides others' nameplate and HealthTag name for everyone (stranger view = nothing). Own name unaffected. ~2 scripts (LocalF, a new local script). Names return when system is built.
B (full): per-player Known set (server, saved), `Introduce` remote, client shows name only for known + fame/bounty exceptions. Needs owner decision on how introductions happen.
Recommendation: A now, B after owner picks the introduction mechanic (put in CREATIVE-QUEUE).
