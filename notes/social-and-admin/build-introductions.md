---
tags: [social-and-admin]
date: 2026-12-20
---
# Build: introduction system (2026-12-20)
Status: built, single-player playtest clean (no errors). 2-player flow NOT run (needs owner, steps below).

## Design as built
- Identity = character id `MadeAt` (per character, from data folder). Server sets Player attribute `KuraiIntroId` (opaque id).
- Known list = JSON array of ids, new Handler value `KnownIds` (key `KC_KnownIds`, default `[]`, cap 500, oldest dropped). Saved by existing PlayerData system.
- Server `ServerScriptService.Kurai.IntroService` (Script): remotes `ReplicatedStorage.Kurai.Remotes.IntroRequest/IntroOffer/IntroAccept/IntroSync`. Validation: no self, both alive, <=10 studs (accept <=12), 1.5 s rate limit, offer expiry 10 s (+1 grace), pending offer required for accept, no re-offer if both already know each other. Accept teaches BOTH sides; clients get "add"/"set" via IntroSync.
- Name leak stopped: `AppearanceHandler` (backup below) no longer sets DisplayName every Heartbeat; sets once to invisible char (U+200E). StarterCharacter Humanoid.DisplayName also set to U+200E (no default-name flash).
- Client `StarterPlayer.StarterPlayerScripts.KuraiIntroClient` (LocalScript, event-driven): per other player a local ProximityPrompt "Introduce yourself" (key F, hold 0.6 s, 8 studs) only while stranger; incoming "Accept introduction" prompt (F, instant, 10 s). Sets Humanoid.DisplayName locally: real name (from Effects.DisplayName) for self/known, invisible + DisplayDistanceType None for strangers or Hidden. LocalF's HealthTag follows cHum.DisplayName, so it needed NO edit (strangers show blank tag name).

## Backups (ServerStorage.KuraiCombatOld)
`Handler_preIntro_2026-12-20`, `AppearanceHandler_preIntro_2026-12-20`. Edits tagged `KuraiIntro 2026-12-20`.

## Tests done
Single player: no console errors; own client name = "Tycho Akafura", server DisplayName = invisible char, KnownIds loaded `[]`, junk remote args ignored. Playtest stopped; no data/class changed.

## Owner verification (2 players)
Studio Test tab > Local Server, 2 players. Wait ~15 s. Walk within 8 studs: nothing above the other head; prompt "Introduce yourself" (F, hold). Other player gets "Accept introduction" (F) for 10 s. After accept both see full names (nameplate + health tag) and prompt vanishes. Rejoin: still known (saved). TESTING (flag TestGrantOpen): Server command bar `game.ServerStorage.KuraiIntroTest:Invoke("status")` or `:Invoke("forgetAll")` to reset. If data does not load in local test, after 25 s an in-memory id `T<UserId>` is used (not saved).

## Open issues
- `Effects.DisplayName` StringValue still replicates (exploiter-visible only; Squads UI and crate messages read it). Not touched.
- Transformation jutsus copy `target.Humanoid.DisplayName` server-side, which is now invisible char: transformed players may show no name. Fix = read target.Effects.DisplayName (jutsu scripts not edited).
- New life/wipe resets `KnownIds` only if the wipe path recreates values (default `[]`).
- F key may clash with other binds; change KeyboardKeyCode in KuraiIntroClient if so.

- Claude fix: prompt key changed F → H in KuraiIntroClient (F is Block in StarterPack.Combat V2; H is unused).
