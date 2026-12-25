---
tags: [proposal]
date: 2026-12-21
---
# Proposal: non-combat systems (data pass, no building)
Sources: HANDOFF §0, _inbox-index, notes named below. Not read: Unreal/n2r, Sculta (no notes in the index; see Q4).

## 1. State per system
- **Introductions / name reveal:** BUILT (note build-introductions), single-player test clean, 2-player flow NOT run. Server `ServerScriptService.Kurai.IntroService`, client `StarterPlayerScripts.KuraiIntroClient`, `Handler` value `KnownIds`. Prompt key is H (changed from F). The "full names visible" report matches the older note `intro-nametag-fix`; that was written before the system was built, so it may be stale. UNVERIFIED live.
- **Appearance / nameplate:** `StarterCharacterScripts.AppearanceHandler` now sets DisplayName once to U+200E (backup `KuraiCombatOld.AppearanceHandler_preIntro_2026-12-20`). Clothing overhaul done and published (6 outfits/village, backup `ServerStorage.KuraiClothingBackup`).
- **Economy / data:** `EconomyManager` startup reads paced (backup `EconomyManager_prePacing_2026-12-20`). Player data full replacement done. Rejoin-at-last-position done (`SpawnResolver.SavedCFrame`). Elements come from the Chakra Paper tool; counts and odds undecided.
- **Map / world:** overhaul published (stairs, 1,101 dupes removed, 25 zone names, water bank walls, 0 open void edges). Streaming stream-out mode and radius undecided.
- **Squad / UI (non-M):** squad UI restyled and published, but its checklist (`squad-ui`) is unticked. Y squad ping rewritten, unpublished.
- **Admin / security:** UserId admin, Kage checks, CombatGuard, remote audit, safe shutdown: published/done.
- **Player menu (M):** done, Fable (out of scope, listed for context).
- **NPCs / bosses:** no open notes in this pass; the boss skills (lunge, volley, rings) exist. Not audited.
- **Tooling:** Codex CLI works (rules in AGENTS.md). Blender 5.3 headless is the texture pipeline. The Intelfy poster sheets were reviewed but the Studio integration was blocked (`astra-intelfy-vfx`).

## 2. Known bugs / open items
- Intro: `Effects.DisplayName` still replicates, so an exploiter can read names; Squads UI and crate messages read it (build-introductions).
- Intro: transformation jutsus copy `Humanoid.DisplayName`, so transformed players may show no name. Fix: read `Effects.DisplayName` (build-introductions).
- Intro: `KnownIds` reset on wipe/new life is unverified. Offline testing falls back to an in-memory `T<UserId>` that is not saved.
- Y-ping: 9 bugs, the main one a stuck cursor (`pingcheck` L68 uses the Wait icon instead of `""`). Others: stale death state, markers re-parented to the Head and pile-up, no per-sender dedupe (y-marker-investigation). It is unclear whether the rewrite fixed them all.
- Leftover `ForceAir` on players after air combos: check AirGate cleanup (HANDOFF).
- Release blockers: remove every `TESTING` block/line (ClassService BEGIN/END block, `StatsService.cap`, `CastingService` one-liners, `isTrainingPlace`, `natureAllowed`, `KuraiTestConsole`, `Remotes.KuraiTestMsg`, the auto-grant); set `KuraiFlags.TestGrantOpen=false` (build-showcase-mode).
- `Chakra Paper`: a `paperEffects[element]` nil error if the element is not one of the 5 (HANDOFF).
- Admin mismatch: `11100life` (ModGui only), `xKinG1342` (Adonis only) (owner-decisions-hunts).
- Campfire rest anim `DefaultAnims.Sit` look unverified; fallback `SageMeditate`.
- Grip kills do not cost `Lives2` (stub in Grip.Script ~L466-493 and Handler ~L2217); permadeath undecided.
- Adonis `:god` causes NaN sprint speed. Already guarded, but this is a pre-existing bug.
- The "[Eclipse Agent] v4.3" console line is probably a Studio plugin (owner to check).

## 3. Next steps (value per token)
1. Owner 2-player intro test (steps are in build-introductions). It costs nothing in agent tokens and it settles the reported bug.
2. Release-cleanup script: a single read-only grep that lists every `TESTING` marker, then one removal pass. Cheap, mechanical, a Sonnet job.
3. Intro follow-ups: the transformed-name fix (a few lines), then hiding the `Effects.DisplayName` replication.
4. Y-ping verify: one grep of `pingcheck` for the `SystemCursors/Wait` icon and the Head re-parent. Fix only if still present.
5. Squad UI checklist walk-through (Sonnet playtest).
6. Streaming and permadeath: decisions needed before any building.

## 4. Build prompts (paste next week)
**A. Release cleanup** (Sonnet, low)
Goal: strip test mode. Studio: `ServerScriptService.Kurai.ClassService`, `CastingService`, `StatsService`, `StarterPlayerScripts.KuraiTestConsole`, `Remotes.KuraiTestMsg`, `KuraiFlags.TestGrantOpen`.
1. Back up each script to `ServerStorage.KuraiCombatOld.<Name>_preRelease_<date>`.
2. `script_grep` for `TESTING` and `KuraiInfinite|KuraiNoCD|KuraiDevAllNatures` across the Kurai services.
3. Remove the BEGIN/END TESTING BLOCK and every `TESTING` line. Check `loadstring` compiles before each write.
4. Set `TestGrantOpen=false` and delete the TESTING attribute.
5. Playtest once: a normal join gets no auto-grant, `/class` is refused, Taijutsu cast works.
6. Reset any player data you touch. Note to `vault-inbox/<date>-release-cleanup.md`.
Accept: zero grep hits for `TESTING`, no console errors, and the owner's class data is unchanged.

**B. Intro fixes** (Sonnet, medium)
1. In the transformation jutsu scripts (grep `DisplayName` under `Abilities`/`Tools`), read `target.Effects.DisplayName.Value` instead of `Humanoid.DisplayName`.
2. Check the wipe/new-life path in `Handler` resets `KnownIds` to `[]`.
3. Back up first (tag `KuraiIntro`).
Accept: a transformed player shows the transformed name to known viewers and nothing to strangers. A wipe empties `KnownIds` (check via `game.ServerStorage.KuraiIntroTest:Invoke("status")`).

**C. Y-ping audit** (Sonnet, low)
Read only `StarterGui.pingcheck.LocalScript` and the `TeamPing` handler in `LocalF`. Check items 1, 2, 5 and 6 of `y-marker-investigation` against the current code. Fix the ones still present: cursor reset in all paths, marker kept out of the Head, per-sender dedupe (`activePings[sender]`).
Accept: after a ping the cursor resets, and 3 pings in a row leave one marker per sender.

## 5. Open questions (owner)
1. Did the 2-player intro test show names to strangers? Do you want the introduction key to stay H?
2. How many elements, at what odds, and does clan matter (Chakra Paper)?
3. Permadeath: constant or conditional? Should Grip kills cost a life?
4. Do Unreal/n2r and Sculta have notes anywhere? I found none in the index. Keep or drop?
5. Streaming stream-out mode and radius: pick Opportunistic or not? Which admin set is canonical, Adonis or ModGui?
