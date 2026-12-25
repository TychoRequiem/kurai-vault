---
tags: [handoff, archive]
status: archived
updated: 2026-12-20
---
# Handoff history

Everything the handoff said up to 2026-12-20. The current state is in [[HANDOFF]].

## 0. LATEST STATE (2026-12-20, third chat, end): read this first

**Place:** placeId 18519811112, Team Create; `list_roblox_studios` first. **Nothing from this chat is published.**

**Rules (all earlier rules still apply), plus new ones:**
- **Agents per task:**
  - Opus medium: core architecture.
  - Sonnet: data, sweeps, playtests, docs.
  - **Fable high: strictly ALL UI.**
  - Run agents in parallel when their files don't overlap.
- **Immersion:** content comes to the player in the world as they progress. No gamey popups; building abilities happens only at training places.
- **Assets:** existing assets only; split animations if needed; never generate or upload new ones.
- **Air combat:** reuse the original air combat; don't rebuild it.

**Where everything is:** [[vault-inbox/_inbox-index]] links every note:
- Design decisions: `next-overhaul-character-stats-jutsu`
- Build spec: `class-build-spec`
- Class kits: `class-*-draft`
- What's built and its APIs: `build-*`
- Slice playtest results and owner hand-test list: `slice-playtest`
- Other fixes this chat: `sheath-rest-combattag-fixes`

**Built (Studio only, behind `ReplicatedStorage.KuraiFlags.ClassesEnabled` = false; ON automatically in Studio):**
- Class data, stats and the casting/class framework.
- UI (Fable).
- Taijutsu kit plus the air gate.
- Jutsu executor.
- End-to-end slice playtest: 8 of 10 passed, 2 partial.
- Hand test: press Play, switch the command bar to the Client view, run `game.ReplicatedStorage.Kurai.Remotes.DevGrant:InvokeServer("Taijutsu", {anywhere = true})`.

**Live test mode (fourth chat):** `KuraiFlags.ClassesEnabled` = **true** and new `KuraiFlags.TestGrantOpen` = **true** (the game is closed to the owner + invited testers). In-game chat `/class Taijutsu` grants the class + kit with train-anywhere and all natures (`ClassService` devGrant: Studio, admin UserIds, or anyone while TestGrantOpen). The `KuraiDevAnywhere`/`KuraiDevAllNatures` checks no longer require Studio. **Set TestGrantOpen false before opening the game to the public.** Live path not playtested.
Owner then asked "make everything live, tag it with testing": while TestGrantOpen is true, `ClassService` auto-grants Taijutsu + kit (anywhere, all natures) on each player's first spawn per session (`[KuraiTest] auto-grant` console line; Studio playtest verified: class Taijutsu, 22 parts). "Tag it with testing" meant CODE, not UI: all temporary code is marked `TESTING` (BEGIN/END TESTING BLOCK in `ClassService`, plus one TESTING line each in `ClassService.isTrainingPlace` and `CastingService.natureAllowed`; attribute `TESTING` on the flag). No UI badge. **Before release: remove every TESTING block/line and set TestGrantOpen false.** **Elements (owner decision):** given by the existing **Chakra Paper** tool (shops). Each use sets `Element1Known` then `Element2Known` (old rolled Element1/Element2, clan-fixed or random). `ClassService.getNatures` now = stored Natures + Element1/2; `getRevealedNatures` = stored + each Element whose Known is true. The test grants no longer give all natures live (`KuraiDevAllNatures` only in Studio or with `opts.allNatures`). Studio-verified: before paper Fire sign `wrong`; after one paper (Earth) Earth signs ok. Open: how many elements, odds, clan influence; a `paperEffects[element]` nil error if an element isn't one of the 5.
**Live test bugs (after publish, fixed in Studio, NOT yet republished):** (1) Afterimage decoy lacked `Effects.HitBy` → DamageService L169 errors; decoy now gets a HitBy folder (`Abilities.Taijutsu.afterimage`). (2) Double-tap W froze the owner: sprint speed uses Health/MaxHealth, NaN when both are math.huge (Adonis god) or MaxHealth 0 → `Input` now uses `kuraiHpFrac()` (clamped) + WalkSpeed NaN guard (`KuraiSprintFix`). Cause confirmed by owner: Adonis `:god` (pre-existing bug, not from the class build). `NoRoam` on every character is normal (MiscHandler), not a bug. Seen leftover `ForceAir` on a player after air combos: check AirGate cleanup.
**More fixes (Studio, not yet republished):** (3) Rejoin at last position: `SpawnResolver.SavedCFrame(stats)` (PlayerCF, saved from LastCF every frame by MiscHandler; skips exams, void Y<-150, the V1/V2 pocket) used by `LoadMenu.Load.Script`; combat log already resets PlayerCF to the village (Handler L2296+). Playtested. (4) Handsign speed: was capped by rank (Academy: Handsign cap 12 of 100) and read only on entering Z. New `StatsService.signDelay` = max(0.05, 0.35·(1−0.857·f^0.8)) (0→0.35, 50→0.18, 100→0.05); CastingService refreshes `KuraiSignDelay` every sign, server slack = max(0.05, delay/2); client `KuraiCasting` pipelines signs (no round-trip wait), Release waits for pending signs. TESTING line in `StatsService.cap`: cap 100 while TestGrantOpen. Playtested at 0 and 100 (3 signs accepted each).
(5) Wall form rebuilt like the old Mud Wall (`Abilities.Jutsu` Forms.Wall + `WALL_STYLE`): clones `Mud Wall.Wall` segment model scaled to `Config.wall.width` 24, ground-snapped segments rise at random speeds with the Rock emitter + Sound; Earth copies ground colour/material, Water glass, Fire CrackedLava + Fire + light, Lightning neon + light, Wind ForceField; `D.crumble` breaks it into tumbling chunks with the Crumble sound (on break and expiry). Screenshot `progress/map/wall-rework-2026-12-20.jpg`. Only Earth/Water/Fire seen.
**Published by owner (fourth chat):** everything above incl. fixes (1)–(5). Full test checklist: `TEST-GUIDE.md` (rewritten, covers all built content + console commands for stats).
**State after the fourth chat (latest):** DONE in Studio (ready for owner's publish): player menu on **M** (`StarterGui.KuraiPlayerMenu`, note `build-player-menu`); all 5 other classes built on shared `Abilities._Kit` (plans `plan-kit-*`, builds `build-<class>`, `playtest-classes`, `build-classes-followup`); showcase mode `TESTING` (`/infinite` default on, `/nocd`, `/class`, `/classes`, all elements/forms; `build-showcase-mode`); economy startup reads paced (`EconomyManager`, backup `EconomyManager_prePacing_2026-12-20`). QC: `qc-combat` + `qc-classes` found no bugs. OPEN: owner to choose the Taijutsu air-counter fix (any jump+M1 hovers 0.3 s; A = remove the airCounter branch in `AirGate.fistAir`, B = need a KnockedUp enemy ≤8 studs); streaming stream-out Opportunistic / radius (owner undecided); class UI bits (ward alert, hidden seals, Blackout circle) for Fable. **Codex CLI** is installed + connected to Studio (`codex mcp` roblox_studio); rules for it in `AGENTS.md`; run it with `codex exec --skip-git-repo-check -s workspace-write -c approval_policy=never "<task>"`.
**Owner's three focuses for all work: token usage, runtime (in-game) speed, quality.** **Workflow (owner, 4th chat):** Claude = overseer; Codex (gpt-6.3-astra, ChatGPT plan usage) does reference gathering + building from plans; Claude agents verify. **All creative choices go through the owner via `CREATIVE-QUEUE.md`** (agents propose in batches, owner ticks, then build). In progress: Codex reference jobs → `vault-inbox/2026-12-20-codex-jutsu-asset-catalog.md`, `…-codex-jutsu-system-audit.md`, `…-codex-moves-audit.md` (read-only). Next: Claude turns them into one batched proposal set in CREATIVE-QUEUE. **Owner update:** goal = import-ready HD jutsu VFX built by Astra, staged in `ServerStorage.KuraiVFXStaging.<Form>` (not wired), owner previews/approves, then a one-line wiring edit per form. **Must be fully functional through the handsign casting system (Z → signs → M1), not just staged: each form job = build VFX + wire into Abilities.Jutsu + playtest casting.** **Jutsu only for now** (weapon M1s / other moves on hold; moves audit stopped). Pilot running: Spear × 5 elements → note `vault-inbox/2026-12-20-codex-spear-vfx-pilot.md`. Codex can't write files in its sandbox: it returns notes in its final message, Claude saves them (`--output-last-message`); full-access sandbox was blocked by Claude's auto-mode, don't retry it. **Owner allowed new VFX textures** (2026-12-20): pipeline = Blender 5.3 headless (already installed; Unreal skipped, only 67 GB free) renders greyscale flipbook sheets into `vfx-textures/`, Claude uploads via Studio `upload_image` (serve the PNGs over a localhost http server), tint per element in Roblox. References: `notes/jutsu-vfx/vfx-reference-videos.md`. Codex runs with `--dangerously-bypass-approvals-and-sandbox` (owner authorised; otherwise it can't edit Studio).
**Earlier "in progress" (now done):** (a) Fable-high agent building the player menu on **M** (replaces old `StarterGui.SkillTree` M toggle; data from new `Kurai.Remotes.GetPlayerInfo` in `Kurai.StatsBootstrap`: profile, class/subclass, 6 stats with caps, revealed elements) → note `notes/classes/build-player-menu.md`. (b) Sonnet agent building placeholder kits `Abilities._Placeholder` + Kenjutsu/Ninjutsu/Genjutsu/Medical/Fuinjutsu (owner will replace skill by skill) → note `notes/classes/build-placeholder-classes.md`. Neither published. (c) Owner dropped the video (tokens); a written recap is in `docs/project-summary.md` (mark the menu/classes done there once verified).
Note: the auto-grant wrote Class=Taijutsu to the owner's live data during the Studio test.

**Other unpublished fixes this chat** (see `sheath-rest-combattag-fixes`): katana sheath, campfire rest anim-only, IN COMBAT drain bar, parry-only F during hit-stun + longer combo stun.

**NEXT:**
1. Owner hand-tests the Taijutsu slice.
2. Build the other 5 class kits in parallel (`Abilities.<Class>`).
3. Fix the gaps listed in the `build-*` notes and `slice-playtest`.
4. Later content: in-world unlock sources, academy, knowing/reputation/execution systems, levels and titles, loadout.

**Open questions:** Genjutsu answers (draft recommendations in use), hidden-ability unlocks (parked), what counts as a "random" execution.

**Owner to-dos:** the list below still stands. Also check the "[Eclipse Agent] v4.3 Web Edition" console line; it's probably a Studio plugin.

---
## Previous state (2026-12-20, second chat, end)

**Place:** placeId 18519811112, universeId 6275285043, Group 10611047, Team Create (edits are live in the shared session). Kurai's Studio id this chat: `386498c0-2e4c-483a-94e0-79431c23cf50`; always `list_roblox_studios` first. **The game WAS published once mid-chat** (by the owner, after the combat/map/systems changelog). Everything under "Unpublished" below is only in Studio and goes live on the next publish (owner publishes; use Shut Down All Servers).

**Rules (unchanged, plus new):**
- Never touch Lighting without asking.
- Don't copy TOG scripts, webhooks, Adonis or anti-DDoS. TOG images, visual values and clothing ids are fine.
- Map agents stay in their own region.
- Keep personal details private.
- Prefer the game's own systems over raw data store writes.
- Ask before publishing.
- **Token efficiency is the owner's top priority.**
- **New:** divide big builds between the cheapest capable agents: Sonnet for sweeps, batch work and docs; Opus medium only for core architecture. Run them in parallel where files don't overlap.
- **New:** the owner wants a handoff before big new actions.
- **New:** plan with the owner fully before building a rework, as was done for combat.

**`vault-inbox/`** holds every doc update from this chat, one note per topic (`2026-12-20-*.md`). They still need applying to the vault (`docs/`, `Home.md`) by an agent. `docs/systems/progression.md` line numbers are stale (MiscHandler moved by about 97 lines after the clothing rewrite).

### Done this chat (all compile; most need playtesting, see `docs/ops/playtest-queue.md` + each note)
**Published (in the live game):**
- Map overhaul:
  - Stairs and holes.
  - 1,101 duplicates and 188 clipping parts removed.
  - 25 zone names, a perf tag, Mist zones.
  - StreamingTargetRadius 2000.
- Chat is local bubble only (`LocalChatOnly`).
- Hagoromo, the old Chinoike and the rerolls are deleted. New wipe message.
- Admin by UserId, Kage action checks, `CombatGuard` remote checks, Phase 0 security fixes.
- Hunts: Chakra Control balanced. A bounty target who leaves counts as a hunter success.
- Name picker fixed.
- Squad UI restyled. Health HUD UIScale 1.0. Single IN COMBAT tag.
- **Posture combat phase 1:** `ServerScriptService.Services.CombatCore` (Config, WeaponStats, Moves, Sounds), used by Fists, Katana, Black Rod and Executioner's Blade. Old code is in `ServerStorage.KuraiCombatOld`. Tuning rounds 1–3 are in `notes/combat/combat-tuning-1.md`.
- DamageService Orochimaru poison immunity bug fixed.

**Unpublished (Studio only, since the publish):**
- **Combat (round 4):**
  - A full blocked string from 0 posture leaves the blocker at ~95/100 (m1 14 / finisher 17; Rod 13/20; Executioner 15/14; legacy 14/17). Every weapon's `blockPostureMult` is now 1.
  - Push gets a whoosh, plus a HeavyHit sound and a smoke/spark burst.
  - **Animation overlap fixes** (`KuraiAnimFix`, backups `*_preAnimFix_2026-12-20` in `KuraiCombatOld`). Report: `notes/combat/combat-anim-overlap.md`.
  - Known gap: special blocks can still loop after a *stunning hit* (DamageService stun paths only call `StopBlock`).
- **Combat is locked as "the combat patch"** until playerbase testing (`combat-patch-locked.md`). The other ~60 weapons migrate later (phase 2).
- **Tree jumping is off while combat-tagged** (client `Input` and server `Input.TreeJump.Script`).
- **Clothing overhaul:**
  - 6 outfits per village (Snow 3), in `MiscHandler`. Add-ons and the Flak tool updated.
  - Old outfits remap once to the new ones.
  - Whirlpool is now red and white.
  - Backup: `ServerStorage.KuraiClothingBackup`.
  - Report: `clothing-overhaul.md`.
- **Y squad ping rewritten** (`StarterGui.pingcheck.LocalScript` + `LocalF` TeamPing handler). Backups are in `ServerStorage.KuraiUIBackup`.
- **Campfire rest anim:** `QoL_Server` plays `DefaultAnims.Sit` looped. Its look is unverified; `SageMeditate` is the fallback.
- **Admin panel SAFE SHUTDOWN** (Server tab): a 15 s countdown, then combat/hunt flags cleared, then everyone is kicked with data saved. It's webhook-logged and admin-only (`safe-shutdown.md`).

**Reference:** the running/punch VFX reference is Hovark's "First 2D VFX Test" (TikTok link 1 in `reference-vault/reference-vault.md`). Frames and notes are in `reference-vault/hovark-2dvfx/`. TikTok blocks direct downloads; frames were captured via the embed player (`tiktok.com/embed/v2/<id>`) in the browser pane.

### NEXT: rework character creation, stats, classes and jutsu casting (planning, NOT started)
The full design so far is in **`notes/classes/next-overhaul-character-stats-jutsu.md`**. The current-system map is in **`notes/classes/character-and-stats-map.md`**: 887 jutsu tools, `CastingService`, stats derived from XP/Rank, and lots of bugs. Decided by the owner:
- **Names:** first name chosen from a list of options. A common clan roll = no clan, so the last name is chosen from a list.
- **Clans:** village rolled first, then clan. A rare+ roll gives an existing clan, and the player picks one of its canon colour variants.
- **Stats:** Health, Chakra, Strength (renamed Taijutsu), Dexterity, Ninjutsu, Handsign Speed. Trained by dedicated training plus small gains from use. Melee scales off Str OR Dex **per fighting style or weapon type, never both**.
- **Elements:** rolled but hidden. Revealed by a chakra paper test in the academy.
- **Academy:** a full prologue stage (hours) with lessons, exams and a graduation exam. At graduation the player **picks a class from those they qualified for**.
- **Classes:**
  - 6 primary: Taijutsu, Kenjutsu, Ninjutsu, Genjutsu, Medical, Fuinjutsu (sealing).
  - Dojutsu is NOT a class; it stays clan-bound.
  - 2–3 subclasses each.
  - Hidden/special-scenario abilities: Sage Mode + Summoning, Eight Gates, Curse Mark / Jinchuriki, Puppetry / Fuinjutsu extras.
- **Jutsu casting:**
  - No more jutsu Tools in the hotbar. **Q toggles handsign mode**, keys **1–6 are signs**, and **M1 fires** the ready jutsu at the mouse.
  - A wrong sign resets the sequence for free.
  - Full movement while signing, but no attack or block. Getting hit cancels.
  - Others see only the animation.
  - **Handsign Speed = delay per sign.**
- **Still open (ask next):**
  - Subclass names and effects.
  - What a class changes (stat growth, exclusive jutsu, passives).
  - How you qualify (stat thresholds, lessons, or both).
  - Class permanence per life.
  - The unlock scenario for each hidden ability.
  - Academy content and length.
  - Stat ranges, caps, trainings and formulas (incl. HP, chakra and the posture link).
  - How weapons/taijutsu are equipped without jutsu tools.
  - Migrating existing characters.
  - Lives/permadeath (Lives/Lives2 are stubbed).
  - **The level and title progression system** (owner asked for it explicitly): XP sources, what levels give, how levels tie to rank, graduation, stats and classes, and what titles are (cosmetic or perks, where they show).
- **Then build:** split into agent pieces, e.g.:
  - Opus: StatsService, HandsignCastingService, creator flow, data migration.
  - Sonnet: the central jutsu table from the 887 tools' `Stats` folders, UI, training hooks.

### Owner to-dos (remind them)
- Set `TextChatService.ChatVersion` to TextChatService (it can't be set by script).
- Take products 1268453801 and 1738752937 off sale.
- Rotate the Discord webhooks.
- Confirm the admin mismatch: 11100life is ModGui only, xKinG1342 is Adonis only.
- Is the 400-stud jutsu range cap right?
- Map leftovers:
  - Shrink or move the original `Workspace.Water` box that cuts into the ShaleQuarry valley.
  - Stairs for 2 floors left stairless, at (17490, 850) and (11440, 7160).
  - The island house from screenshot 9 wasn't found.
- Clothing gaps: Snow has only 3 outfits, Waterfall has no flak model, there are no rank tiers.
- Permadeath design (open).

### Gotchas learned this chat
- `multi_edit` fails on whitespace mismatches in long blocks. Replace by line range via `execute_luau` + `UpdateSourceAsync` with asserts instead.
- `screen_capture` shows no UI in Edit mode unless `StarterGui.ShowDevelopmentGui` is on (turn it back off afterwards).
- The research agent pip-installed `zstandard` and `pillow` (needed to parse the .rbxl files with `scratchpad/rbxm_dump.py` / `cloth_extract.py`).

---

## Previous state (2026-12-20, first chat)

**Start with `Home.md` (vault home) or `docs/README.md` (game docs index).** The whole game is now documented there: overview, map, UI, one page per system (`docs/systems/`), the overhaul plan (`docs/overhaul/roadmap.md`), decisions and open owner questions (`docs/overhaul/decisions.md`), and how to work in Studio (`docs/ops/working-in-studio.md`). Parked ideas are in `docs/overhaul/concepts.md`. Code reviews are in `reviews/` (`archive/reviews/summary.md`, one `archive/reviews/<system>-review.md` per system). This handoff only covers what's new and what's next.

**Place:** placeId 18519811112, universeId 6275285043, Group 10611047. Team Create: edits are live in the shared session, **nothing is published**. Studio ids change on reopen; at handoff Kurai was `386498c0-2e4c-483a-94e0-79431c23cf50`. Always `list_roblox_studios` first.

**Rules from the user (unchanged):** never touch Lighting without asking; don't copy TOG scripts/webhooks/Adonis/anti-DDoS (TOG images and visual values are fine); map agents stay in their own region; keep personal details private; prefer the game's own systems over raw data store writes; ask before publishing (publish with Shut Down All Servers). **Token efficiency is the user's top priority for every agent**: narrow searches, compact outputs, short reports. They like Sonnet low for sweeps and building docs, Opus medium for heavy building.

### Done this chat
- **All 9 P0 cheat/money fixes** (Sonnet agent, then verified and patched by me). Playtest-verified: Drop/ToEco rejects negative/NaN/too-big amounts; hotbar bind can't write other values; `DataReset` from a client changes nothing; purchases (`ServerScriptService.Purchases`): unknown id not granted, offline buyer not granted, PurchaseId dedupe works, Cosmetic Scroll granted once, clan reroll works. Not live-tested: respawn cooldown (remote did nothing in test), handsign limit (needs the minigame running), stun after removing `require(14791768057)`.
- **Purchases fixes by me:** clan reroll now uses `DataStore.Handler.ClanInfo.chooseClan`; tool grants look in `ServerStorage.Scroll`, `JutsuTools`, `Tools`, `NewJutsuTools`.
- **Hidden backdoor removed:** `PlayerInteraction.ServerRegion` had escape-encoded code hidden after hundreds of spaces that sent developer-console commands to an unknown Discord webhook. Region now returns "Unknown". A full backdoor sweep (`archive/reviews/sweep.md`) found no others.
- **Webhooks:** all 29 URLs are in `ServerStorage.Webhooks`; no URL literals elsewhere. They go through proxies (mostly `webhook.lewisakura.moe`). **The user must rotate them in Discord.**
- **Wallet Swipe** (`ServerStorage.Tools["Wallet Swipe"].Script`): every tool's handler listened to everyone's SwipeEvent with any amount. Now one handler per tool, only the swiper can confirm, once, within 15 s, target must still be knocked and within 15 studs, amount capped at their Ryo. **Not playtested** (needs 2 players).
- **Hotbar `UpdateHotbar`:** tool name must be a string ≤ 60 chars.
- **User's character:** the clan reroll test moved it from Mu (Leaf) to Akafura (Stone) in live data (Studio saves to live data).
- **Docs** written (see top). Statuses in the system pages are current as of this chat.
- **Reference skills** in `.claude/skills/`: `roblox-vfx-basics`, `aoe-telegraph-ring`, `lightning-strike-rings`, `feather-volley`, `boss-lunge-flight`. The TikTok `vm.tiktok.com/ZGd4ovmT2` was a Blender-vs-Forma talk video (no skill). The GitHub repo `ruizitoestudioso-png/Blender-in-html` is point-cloud web art with no license: inspiration only, nothing usable.
- **Map inspection pipeline** built and tested on RegionNorth (details in `docs/ops/working-in-studio.md`): `tools/clipscan.luau` (read-only scan: CLIP/GROW/FLOAT/DUP), `tools/views.luau` (camera route, turns StarterGui off during the run, backup attribute `KInspectWasEnabled`), `tools/capture-series.ps1` (640px JPEGs + labelled 2×2 sheets in `progress/inspect/<region>/`). Trial sheets: `progress/inspect/trial-north/`.
  - RegionNorth scan: CLIP 17, GROW 20, FLOAT 4 (rocks ~22 studs over the lake, maybe stepping stones), DUP 293 (mostly corner fence posts and candle-stand wood).
  - Known limits: overviews hazy (Atmosphere; don't touch Lighting), some overview cams land behind border walls, the viewport crop `0,155,1428,800` assumes the current Studio layout.

### NEXT (approved by the user, start here): inspect every aspect of the new map
The user wants **every aspect** of `Workspace.MapExpansion` inspected, with token efficiency first. It was deliberately not started in this chat. Inspect only; fixes come after the user has seen the findings.

**Areas:** RegionNorth, RegionEast, RegionSouth, RegionNortheast (~82k descendants, scan in chunks), and the original top-level folders (Ground, Trees, Outpost, Shrine, Camp, PassTrail, PointsOfInterest…; give the scripts a pseudo-region that covers them).

**What to check, cheapest method first:**
| Aspect | Method |
|---|---|
| Clipping, foliage into builds, floating props, doubled parts | `tools/clipscan.luau` per area (code, no images) |
| Walkability: path continuity, sudden drops (known: 44 studs at PassMeadow X 14420, Z 260–380), stairs/ramps that don't connect, valley-to-valley connectivity | New Luau scan: sample along `Paths`/stairways/ramps with downward raycasts, report height jumps > ~6 studs and gaps; flood-fill a coarse walk grid between area centres |
| Holes and void: gaps in borders/NoClimb walls (deliberate openings: North X 11240–11520 Z≈8005, East slot), void slivers where North/East meet Northeast Underland, ground holes | New Luau scan: grid raycasts over each region's bounds, report cells with no ground; check wall continuity |
| Water edges: water parts floating, ending mid-air, or not meeting banks | Code scan of `Water` folders vs ground heights |
| Performance: parts per area, unanchored parts, CanCollide/CastShadow on tiny props, huge unions/meshes | One counting pass, compact table |
| Gameplay data: `Workspace.Areas` zones missing for new regions ("Wilderness"), spawn points without ground | Code check |
| How natural it looks: repetition, odd scale, bare or sparse floors (Northeast valleys known sparse), floating/odd lighting effects | `tools/views.luau` + `tools/capture-series.ps1` → sheets → **one** Sonnet reviewer reading only the sheets (≈700 tokens each) plus the scan lists |

**Token rules:** scans return counts plus the first ~25 hits with positions, never dumps; write full lists to files in `progress/inspect/<area>/` (e.g. `scan.md`) instead of returning them; images only at 640px/2×2 sheets; no model looks at images during capture; one reviewer for all sheets; Sonnet low for agents. Studio must stay open and not minimized during capture; one capture or playtest at a time.

**Output:** `archive/reviews/map-inspection.md`: per area a ranked fix list (what, where, why it matters, suggested fix), then a short summary for the user. Then ask which fixes to make; fix agents each stay in their own region.

### Waiting on the user
1. (see NEXT above)
2. Next overhaul item: phase 0 leftovers, recommended combat server checks (cooldown/range/equipped-weapon). Full list in `docs/overhaul/roadmap.md`.
3. HardCode product 1226991600 (tool doesn't exist), Cosmetic Scroll pickup error ("Packages is not a valid member of ReplicatedStorage").
4. The 8 owner questions in `docs/overhaul/decisions.md`.

### Gotchas learned this chat
- `loadstring` is not available in the Server datamodel. To test server code, copy its source into a temporary ModuleScript in Server, require it, then destroy it.
- The auto-mode safety check blocks firing destructive remotes (like DataReset) at live data; the user approved one exact call. Ask first.
- PowerShell 5.1 `Get-Content`/`Set-Content` garbles UTF-8 (emoji, dashes). Use `[IO.File]::ReadAllText/WriteAllText` with `UTF8Encoding($false)`, or the Write/Edit tools.
- PowerShell variables ignore case (`$names` overwrote the `$Names` parameter).
- Handsign training's remote is `trainingGui.LocalScript.RemoteEvent` created per session; `...Remote.Training` is a ModuleScript.

---

# Earlier state (2026-12-19/20, before this chat)

## Previous latest state (superseded by section 0 above)

**Place:** Kurai: The Return, placeId 18519811112, universeId 6275285043, creator Group 10611047.

**Studio ids change when a place is reopened.** Always run `list_roblox_studios` first and pick by name.
- At handoff, Kurai was `08fd587a-257b-42c8-b37f-260c7a8c4fe4`.
- A second Studio window may still have "Place1 (Version 581)" open. That's an old version the user opened for the Lighting copy; it can be closed without saving.
- The TOG reference file (`C:\Users\matvo\Downloads\Updated TOG NI2.rbxl`) is closed. If it's reopened, treat it as **read-only** reference.

**Kurai is a Team Create place.**
- Every Studio edit is saved to the shared cloud session straight away.
- **Nothing has been published**, so the live game still runs the old version.
- Opening the place again joins the same session; it is not a separate copy.
- Older versions only exist in Version History. Restoring one reverts the whole place, so back it up first.
- When publishing, use **Shut Down All Servers**. Ask the user before publishing: the live game would get all of today's work, including the cheat bugs listed below.

### Fixed in the last part of the session (2026-12-19/20)
- **Players couldn't move after spawning.**
  - Cause: `StarterPlayerScripts.PlayerScriptsLoader.CameraInjector` (EgoMoose's wall-walk camera hack) was required twice. The second run waited forever for `FakeUserSettings`, so PlayerModule and its controls never started.
  - Fix: a guard at the top of CameraInjector (comment `KuraiCamGuard`). The first run stores its result in `_G.KuraiCameraModuleResult`; any re-require returns that instead of running again.
  - Verified in a playtest: the character walks, sprint works, and the infinite-yield warning is gone.
- **Lighting restored** from Version 581, which the user identified as correct.
  - Copied across: the Lighting properties (ClockTime 8.3, Brightness 2, FogStart 7000, Ambient, ColorShift and so on), plus Atmosphere, Sky (asset 91458024 etc.), Bloom ×4, Blur ×2, the ColorCorrection set and every jutsu effect (Sharingan, Byakugan, Kamui, Tsukuyomi, KisameBowl/2 and the rest), the `Old` folder, Raining, Season and the three weather sounds.
  - The wipe had also deleted the effects that scripts toggle. That crashed `StarterCharacterScripts.Input` (sprint/dash) at line 8 and `Swimming` at line 100.
  - Six objects scripts expect were never in v581 either, so they are disabled stand-ins I made: Tenseigan, ExplodingHuman, BellOverlay, BellBlur (effects), ConquestActive (BoolValue), Conquest (Folder). Each has the attribute `RestoredFrom`.
  - The cause of the original Lighting wipe is still unknown. **Never clear Lighting.**
- **UI fixes:**
  - STARVING and the other status labels were held tiny by a UITextSizeConstraint; it's removed.
  - The leaderboard TOG row art now sits behind the village tint.
  - Settings' Reset Keybinds button is TOG grey (70) with a stroke. It wasn't seen on screen.
  - The admin panel now opens at y 0.42.
  - The health bar got a `LeftBracket`, readable numbers and a visible hunger track.

### Systems review: done, read-only, nothing fixed yet
- **Where it is:** 10 Sonnet reviews in `reviews\` (one file per system). The ranked list is **`archive/reviews/SUMMARY.md`**, so start there.
- **A separate earlier map:** the session [Kurai systems review and overhaul] wrote `systems-map.md` in its shared notes folder.
- **What is verified:** only the Drop/ToEco Ryo minting bug, which I read myself. Everything else is from reading code, not playtesting.
- **P0: cheats and money.** Fix these before any publish:
  - Drop/ToEco mint Ryo with a negative amount.
  - The HotbarSaving remote writes any saved string value.
  - `DialougeEvent("DataReset")` lets a client wipe their own data.
  - Handsign training trusts the client's `won` flag.
  - The respawn cooldown is only checked on the client.
  - Two ProcessReceipt handlers compete (`ThingsForBean` grants anything), with missing PurchaseGranted returns and no dedupe.
  - `require(14791768057)` in `globvariables` ~L1321 loads outside code.
  - About 15 scripts have hard-coded Discord webhooks; rotate them.
  - `PlayerInteraction.Servers` kicks everyone once it counts more than 3 servers, and sends the server IP to ip-api.
- **The user was last asked:** "fix the nine cheat/money problems now and then playtest them?" No answer yet.

**Rules from the user:**
- Don't copy TOG scripts, webhooks, Adonis or the Anti-DDoS code. TOG images and visual values are fine.
- Never touch Lighting without asking.
- Map agents each work only in their own region.
- Keep the user's personal details private.
- Prefer the game's own systems (WIPE etc.) over raw data store writes.

**Playtest tips:**
- To start, click `LocalPlayer.PlayerGui.Load.Frame.TextButton`.
- Edit changes apply only from the next playtest. Mirror them into the Client to see them immediately.
- Only one playtest at a time; coordinate if agents are running.
- Edit scripts with `ScriptEditorService:UpdateSourceAsync` and check them with `loadstring`. Never put a `--` comment inside a call or table.

### UI (done)
- **Health bar:** `StarterGui.Main.TOGHud`, TOG's real art.
  - Size 507×125, UIScale `TOGScale` 0.8, centred above the hotbar.
  - The diamond and village logo are removed. The art is cropped by `HUDClip` (CUT 0.235), and a `LeftBracket` closes the left end.
  - Number labels and a `Status` line (Combat, Knocked, Sealed, Locked, Starving) are driven by the `Extras` LocalScript.
  - Added pieces carry the `TOGExtra` attribute. `StarterGui.Main.KuraiHud` is an old rejected design (hidden, disabled).
  - User wants health and village shown in a **future player menu** (not built yet).
- **Every other UI restyled to TOG:** module `ReplicatedStorage.TOGStyle` (assets, colours, fonts, helpers, `revert(root)`).
  - Original values are stored in the `TOG_Orig` attribute; added pieces are named `TOG_*`.
  - Fonts are TitilliumWeb, with Balthazar where TOG uses it.
  - The katana/consumable meter (`Inventory.InventoryHandler.Tool.Color/SageColor`) is now a TOG gold meter.
  - QoL Theme wraps TOGStyle.
- **Leaderboard:** village colour stripe and tint behind the TOG row art. Stone is clay brown (168,118,74).
- **Admin panel:** `ServerScriptService.DevStuff.ModGuiHandler.AdminPanel`.
  - Open it with F2 or the ADMIN button. Tabs: Player, Stats, Weapons, Jutsu, Server. It only uses the existing ModGui remotes.
  - The old ModGui UI and `givejutsu:D` are disabled (`AdminMerge_Orig` attribute).
  - Not tested: Teleport, Respawn, Rejuvenate, Wipe, Spawn Dummy and Stats Set.
- **QoL features:** music, reset countdown, settings tweaks, and Ryo menu moved above the bar.
- **Console cleanup:** 78 broken animation ids → 507766388 (old value in `BrokenAssetId`), Adonis console off.

### Map expansion (`Workspace.MapExpansion`)
- **Regions:** RegionNorth, RegionEast (plus the Highlands), RegionSouth and RegionNortheast.
  - RegionNortheast covers Mistwatch, BambooHollow, SteamvaleOnsen, ShaleQuarry, Underland valleys, and 23 valley stairways plus 6 ramps. It is about 67.5k parts.
- **All regions have massive NoClimb boundary walls** at the original map's scale (attribute `WallPass` for E/N/S), and the void between areas is filled.
- **Deliberate openings:**
  - the North border gap at X 11240–11520, Z ≈8005 (backup in `ServerStorage.MapBackup_NorthBorderGap`)
  - the East slot (backup in `ServerStorage.MapBackup_EastBorderGap`)
- **Known leftovers:**
  - A few void slivers where North/East meet the Northeast Underland.
  - A 44-stud drop at PassMeadow's west edge (X 14420, Z 260–380).
  - Northeast valley floors are sparser than the areas.
  - A full valley-connectivity check hasn't been re-run.
- Workspace.Areas has no zones for the new regions, so the area name shows "Wilderness".
- **Lighting:** restored from Version 581 (see above).

### Open questions for the user
1. Fix the P0 cheat/money list from `archive/reviews/SUMMARY.md` now? (last question asked)
2. Add Areas zones for the new regions?
3. Lower StreamingTargetRadius from 3000 to 2000?
4. Build the AoE rings and VFX from the Streamable reference in `reference-vault/reference-vault.md`?
5. What are the three unwatched TikTok links in the vault for?

### Still to do
- Leave-and-rejoin data store test.
- Playtest walk of all new regions.
- Areas the reviews didn't cover:
  - ageing and old-age death
  - training XP sources
  - Akatsuki, Conquest and the NPC AI
  - the Jounin exam
  - the ~1,000 regular game remotes; only the admin remotes were audited
- The console floods with `DataStoreService: StandardReadExperienceThrottled ... Data Store: global` at server start. That's the Aero economy's ~290 reads.

### NEXT: systems overhaul
The user wants to overhaul the game's systems to their liking.
1. Start from `archive/reviews/SUMMARY.md`.
2. Fix P0 first, then playtest each fix.
3. Then ask which P1/P2 items and which design changes they want, for example combat, clan odds or hunger.
4. Make design decisions with the user, explained in plain language.

The user likes parallel subagents (Sonnet 5.5 low for read-only sweeps, Opus 5.5 medium for building). Agents must not stop each other's playtests or edit each other's areas.

---

# Earlier work: data store rework + error cleanup

**Place:** Kurai: The Return (placeId 18519811112, universeId 6275285043), open in Roblox Studio via the Roblox Studio MCP.
**State:** All changes are in the Team Create session and **not published**. On publish, use **Shut Down All Servers**, not a soft update (see "Publish caveat").

---

## 1. Player data: full replacement (done, verified)

**Decision (user):** the old data is not used. The new store **fully replaces** the old one: no migration and no reads of the old stores. **Every player starts with a fresh profile.** The old stores (`KuraiNewBeginningsBEASTNEWKEY<UserId>`, berezaa method) are left untouched in the universe but are never read or written.

### New module: `ServerScriptService.DataStore.PlayerData`
A drop-in replacement for the DataStore2 API. `DataStore.Handler` line 3 requires it (`local DataStore2 = require(script.Parent.PlayerData)`; the variable name was kept). The old **`DataStore2` module was deleted**.

- **Storage:** DataStore `KuraiPlayerData`, key `User_<UserId>`. Value: `{ Data = <combined table, field names as in the Handler's keys table>, Meta = { Version, Created, SaveCount, LastSave, Lock } }`. Field names are unchanged (`Experience1`, `Clan2`, …). The UserId is attached to every write (`userIds`) for automatic right-to-be-forgotten deletion.
- **Load:** 1 `UpdateAsync` (read + take session lock). If no record exists, a fresh `{Data = {}}` record is created (1 more `UpdateAsync`) and the Handler fills in all defaults.
- **Save:** 1 `UpdateAsync`. Refuses to write if another JobId holds the lock (then kicks with "loaded on another server"). Runs on PlayerRemoving (deferred), on BindToClose (also sets `InCombat=false` for everyone, like the old code), and as an autosave every 300 s when dirty. The lock is refreshed every 600 s and treated as stale after 1800 s. A waiting load retries 8 × 4 s, then takes the lock over.
- **Request queue:** at most 4 requests in flight, waits for request budget (`GetRequestBudgetForRequestType`), 6 retries with exponential backoff.
- **Safety:** if a load fails, the player is kicked and nothing is ever saved (in Studio it falls back to in-memory data with no saving). A save that hits a value it can't store, or a `BeforeSave` error, keeps that field's previously stored value.
- **API kept:** `PlayerData(key, player)` → `:Get(default, dontAttemptGet)`, `:Set`, `:Update`, `:Increment`, `:GetTable`, `:OnUpdate`, `:BeforeInitialGet`, `:BeforeSave`, `:AfterSave`, `:Save`. Also `Combine` (no-op), `SaveAll`, `IsLoaded`, and `GetOfflineData(userId)` (reads the new record only).
- **Monitoring:** the module script gets attributes `Requests_<Type>`, `ProfilesCreated`, `Saves`.
- **Respects `ServerStorage.SaveInStudio`** (currently `true`, so Studio playtests write to live data).
- **Testing gotcha:** don't `require()` the module from `execute_luau`. The command context gets its **own separate instance**, which loads and saves the same player too. Read its attributes or the data store instead.

### Handler edits
- Added the missing key `["ConquestWins"] = "ConquestWins"`. The value was never created or saved before; it's now an `IntValue`.
- `GetRawDataOffline` now uses `PlayerData.GetOfflineData`. The old version read a store name that never existed.
- `"Backups"` (previously its own separate DataStore2 store, costing 2 extra requests per join) now lives inside the single record.
- **Removed** `playerAddedBackupServer` (it rolled back the old stores) and its `ServerStorage.BackupServer` branch; `PlayerAdded` now calls `playerAdded` directly. For rollbacks, use data store versioning on `KuraiPlayerData` (`ListVersionsAsync` / `GetVersionAsync`).
- **Fixed a new-player crash:** `LeftEyeOwner` / `RightEyeOwner` (`IntValue`s) defaulted to `player.Name`, a string, so for **every player without saved data** both values failed to be created (breaking the eye-owner, wipe and eye-awakening logic). They now default to `player.UserId`. This matters a lot now that every player starts fresh.

### Verified in playtests
- A fresh profile (tested against scratch stores `KuraiPlayerData_Test` / `_Test2`, then switched back to `KuraiPlayerData`) loaded with no old-store reads (2 `UpdateAsync`, 0 `GetSortedAsync`), all values were created including both eye owners, and there were **0 server errors**. It saved on shutdown with the lock released.
- Leftover: 1 small test record in each of `KuraiPlayerData_Test` and `KuraiPlayerData_Test2`. They're harmless and can be deleted in Creator Hub › Data Stores Manager. Edit mode can't write to data stores (it returns "Access forbidden"), so writes have to happen in a playtest.
- The user's own `KuraiPlayerData` record (`User_2020370512`) was created by the earlier migration build and holds the wiped character. If the user wants it truly empty, wipe it through the game's WIPE system or delete the key in Creator Hub.

### Publish caveat
Old servers still running old code keep reading and writing the old stores, so players on them would see their old characters. Hence: **Shut Down All Servers** when publishing.

## 2. Economy data (Aero) — made safe, not restructured
- `ServerStorage.Aero.Modules.Data`: every GetAsync, SetAsync, RemoveAsync and UpdateAsync now goes through `GatedCall`: at most 4 in flight, budget wait, 5 retries. Previously about 290 economy reads fired at once on server start (9 villages × ~32 keys, store `global/global`).
- `EconomyManager.addValue`: a failed load now uses the default and **never saves from this server** (previously the error string was written into an `IntValue`). Keys over 49 characters are skipped silently: Rogue and Akatsuki are deliberately unsaved, but Waterfall/Whirlpool `AnbuHitStatus` and "Empty Eight Triagrams Seal1" are real data that has **never** been saved.
- **Possible follow-up:** consolidate each village's keys into one record. Needs cross-server merge logic (values sync via MessagingService `ECONOMY_VALUE_UPDATE`).

## 3. Error fixes

**Real bugs, fixed:**
- `Services.WIPE2`: used `LocalPlayer` at module level and crashed on require, which broke **DeveloperProducts** (purchases weren't processed) and `Dialouge Server Thing`. `stats` is now looked up per player inside `Wipe`.
- Bounty: moved `Remotes.FetchBountyTarget` to `ReplicatedStorage.FetchBountyTarget`, where all 4 scripts expect it. The `Bounty` and `Notify` client modules no longer block on a nonexistent `ReplicatedStorage.Notify`, and `Notify` uses `BountyHud.NotificationFrame`.
- `NB2CompatbilityLayer`: wrong module paths (`ServerScriptService.Modules.*` → `ServerScriptService.*`), so `_G.RegionHitbox`, `_G.RRegion3` and `_G.wait` were never set.
- `Zipline`: skips incomplete ziplines (`Workspace.Ziplines` only has `Part` + `Start`, no Finish), nil-player guard, fixed a misplaced `end` in the reverse-direction handler, switched to the new collision-group API.
- `CollisionGroups`: `RegisterCollisionGroup` / `.CollisionGroup`.
- `LoadMenu.Load.Script`: debounce, and a nil-parent guard after `LoadCharacter`.
- `StarterCharacterScripts.WalkingStuff.PlaySound.Script`: looked sounds up by `hit.Material` (an EnumItem) instead of `.Name`, so it errored and footsteps stopped permanently. Also added input validation and a pitch clamp.
- `StarterGui.TopBar.Settings.ImageLabel.LocalScript`: blocked on the pre-menu character's `PlayerValues`, so the **whole settings menu was dead**. It now uses a `getPlayerValues()` helper; the Reset button is fixed.
- `White Scarf | $1500.Script`: warns and exits (the model has no `Head`/ClickDetector).
- Timeouts plus a clean exit for missing content: `DialogMain` (`NPCS.Dialog`), `TruthSeekingSwords` (`AbilityRemote`), `BingoDataHandler` (`BingoBoard`), `ApartmentHandler` (`ApartmentStuff`).

**Disabled (each has a `DisabledReason` attribute; they never worked, so live behaviour is unchanged):**
`5hourlives`, `Kakashi Copy`, `Lizard Turret`, `PluginScript`, `Optimize`, `TargetTraining`, `RunService` (**Conquest timer: owner decision pending**; enabling it requires changing `Conquest_Module` → `Conquest_Manager`), `Workspace.ActivateInCameraMode`.

**Kept dormant with a clean exit instead of hanging (owner decision):**
- `StarterCharacterScripts.Client` (~2,000 lines: crouch, ledge-grab, swim, fall damage, legacy sprint/dash) waits for `MainScreenGui` and `workspace.Live`, neither of which exists, so it has **never run**. The newer `StarterCharacterScripts.Input` handles sprint and dash.
- `StarterGui.Client` waits for a nonexistent `HUD`. The code after it is a harmful LeftShift → Scriptable-camera toggle plus the Conquest UI listener.

## 4. Open items / next steps
1. **Name picker** (`PlayerInteraction.ChooseName` line 25) is deliberately skipped in Studio (`and not IsStudio()`); the user asked where it went. Offered: make it testable in Studio. Bug: the picker opens when Gender is "Not Chosen", but the submit handler requires `name.Value == "Not Chosen"`, so a player with a name and no gender gets stuck.
2. Decide on Conquest mode and on the dormant legacy client.
3. About 90 jutsu, AI and tool scripts still use deprecated `SetPartCollisionGroup` (warnings only; they still work).
4. **Asset permissions:** hundreds of sounds and animations fail with "Requester does not have permission". These need permission grants or re-uploads in Creator Hub.
5. **Dev tool** `DevStuff.ErrorLogger.GiveCoolGui :3` (its parent is disabled, but the child scripts still run): username-based whitelist, and the server grants any skill name without checking who sent it. Suggest a UserId check on the server.
6. Adonis console errors on the client ("TopBar is not a valid member"): a conflict with the third-party admin system.
7. "Cloud instance must exist under Terrain" warning: source not found.
8. Webhook URLs are hard-coded in several scripts (Handler, WIPE, EconomyManager).

## 5. User's character
The user's character (UserId 2020370512) was wiped through the game's own `Services.WIPE.Wipe`, as the user asked; the user prefers game systems over raw data store writes. The old stores are no longer used; the pre-wipe character is still in them at key `1797697621`.

## 6. DONE: Play button no longer shows the void
**User request:** "fix the start up so that when you press play you spawn in before it disappears and you dont see the void".

**Fix (in Studio, not published):**
- New `ServerScriptService.SpawnResolver` (ModuleScript): `ShouldTeleport(stats)` (the Chunin Exams rule) and `Resolve(stats)` (the village's ClanSpawn part; Rogue → random `Rogue2-9`). Shared by the menu and MiscHandler.
- `LoadMenu.Load.ResetOnSpawn = false`, `IgnoreGuiInset = true`, `ScreenInsets = None` (the black menu covers the whole screen, top bar included). `Load.Script` (server) resolves the spawn, calls `RequestStreamAroundAsync` on it, puts an `ObjectValue` `PendingSpawn` on the player, `LoadCharacterAsync()`, pivots the character onto the spawn, then fires `RemoteEvent` "Ready" (with the spawn position). On "Done" from the client it destroys the menu. Errors fall back to a plain spawn + "Ready".
- `Load.LocalScript`: on click fades a black `SpawnFade` ScreenGui in, fires the server; on "Ready" streams around the spawn on the client, waits until the HRP is within 50 studs of it **and** a downward raycast hits ground (10 s timeout; 20 s if the server never answers), then fades out and fires "Done".
- `MiscHandler` lines ~48–70: uses `PendingSpawn` if present (same part, Rogue number kept) and sets `spawnedByMenu`, which skips its own HRP teleport on that spawn. Respawns are unchanged.
- Side effect: on first spawn, MiscHandler's 30 s ForceField now stays until the player moves 10 studs (before, the teleport itself removed it).

**Verified in playtest:** per-frame client trace, 0 frames with the screen uncovered without a character standing on ground; character placed directly at `ClanSpawn.Stone`; `PendingSpawn` cleaned up; menu removed on server; no new errors.

### Original trace notes

### How startup works now
- `Players.CharacterAutoLoads = false`. The menu is `ServerScriptService.LoadMenu.Load` (ScreenGui: `ResetOnSpawn = true`, `DisplayOrder = 700`, holding `Frame` > `ImageLabel` + `TextButton`), copied into PlayerGui on join.
- `Load.LocalScript`: the button fires `Load.Script.RemoteEvent`.
- `Load.Script` (server): debounce, then `player:LoadCharacter()`, then destroys the menu. Because of `ResetOnSpawn = true`, the respawn itself already removes the menu.
- The character spawns at a `SpawnLocation` in `Workspace.SpawnBox.Spawns` (9 of them, y≈40).
- Then **`StarterPlayer.StarterCharacterScripts.MiscHandler`** (server Script, 3,044 lines) teleports it to the clan/village spawn:
  - Lines 48–54 pick `clanSpawn = workspace.ClanSpawn:WaitForChild(Stats.Village.Value)`; Rogue gets `Rogue<2-9>` at random.
  - Lines 1289–1303 (inside `if LocalPlayer then` from line 1227) set `HumanoidRootPart.CFrame = clanSpawn.CFrame` when not in Chunin Exams or `Lives2 <= 0.99`. This runs only after a long chain of waits (Effects, PlayerData folder, …).
- `Workspace.StreamingEnabled = true` (TargetRadius 3000, MinRadius 64), so the destination usually hasn't streamed in yet.

### Measured timeline (client, Play pressed at t=8.01 s)
- 8.35: CharacterAdded (no HRP yet).
- 8.50: camera subject set to the new Humanoid.
- 8.60: **menu removed**, about 0.25 s after spawn and long before the teleport.
- 8.9–11.8: HRP at (-61, 167 → 65 → 88, -68): falling and bouncing at the first spawn while the camera shows the void / unstreamed world, then the teleport to the clan spawn.

### Planned fix
1. Set `Load.ResetOnSpawn = false` and stop `Load.Script` from destroying it; the client removes it.
2. Server: before `LoadCharacter`, resolve the player's clan/village spawn the same way MiscHandler does (factor it into a shared helper so the two can't drift) and call `player:RequestStreamAroundAsync(spawnPos)`. After the character exists, pivot it straight to that spawn so it never shows at SpawnBox. Then tell the client it's ready (attribute or remote).
3. Client: keep the menu up (optionally fade it to black) until the HRP is near the final spawn **and** the area has streamed (`RequestStreamAroundAsync` + a downward raycast hits ground), with a ~10 s timeout fallback. Then fade the menu out and destroy it.
4. Keep MiscHandler's own teleport, so respawns and exams behave as before; it just becomes a no-op on first spawn.
5. Playtest: no frame should show the void, and the menu should fade only once the character is standing at its village.

### Spawn markers with no ground under them (found while tracing, not fixed)
- `Waterfall` ×4 (y 2334–2388) and `Otsutsuki` (y 1558): nothing below them, so players of these villages fall forever or die.
- `Hatake` (y 2248): ground is 619 studs below.
- `Akatsuki`: 9 studs above ground.
Ask the user whether these are intentional (sky islands that haven't streamed in?) before touching them.


---

# Handoff as it stood until 24 December 2026

# Handoff: Kurai: The Return (Roblox)

Older sessions, in full: [[handoff-history]]. All build notes: [[notes-index]].

## 0. LATEST STATE (2026-12-21): read this first

**Place:** placeId 18519811112, universeId 6275285043, Group 10611047, Team Create. Studio ids change on reopen, so always run `list_roblox_studios` first.

**Live now (2026-12-22):** [[WORKBOARD]] holds the running tasks, the owner's exact words, the quality bar and the work loop. It is newer than anything below.

**Before that:** the owner is near the weekly usage limit, so building is paused. The current job is choosing direction in [[GAME-PLAN]]. Next week starts from those picks and the ready prompts: [[combat-classes-prompts]], [[other-systems-prompts]], [[jutsu-vfx-prompts]].

### Rules
- Lighting may be changed (owner, 2026-12-22): back it up first, never clear it (steps in `AGENTS.md`). Never publish: the owner does, with Shut Down All Servers.
- Don't copy TOG scripts, webhooks, Adonis or anti-DDoS code (TOG images, visual values and clothing ids are fine).
- Keep personal details private. Prefer the game's own systems over raw data store writes.
- Focuses: token usage, runtime speed, quality, minimal text. Immersion: no gamey popups; abilities are built only at training places.
- Creative choices: build first, owner approves the result afterwards ([[CREATIVE-QUEUE]]). Only free, licence-free (CC0 / public domain) assets.
- Studio playtests save to live data: reset class and stats afterwards, remove dummies.
- Full agent rules: `AGENTS.md`. Studio how-to: [[working-in-studio]].

### Built
| Piece | State | Note |
|---|---|---|
| Player data, saving, rejoin where you left | Done | [[systems/data-and-saving]] |
| Posture combat (Fists, Katana, Black Rod, Executioner's Blade) | Done, locked until testers give feedback; ~60 weapons still on the old code | [[combat-patch-locked]] |
| 6 stats, 6 classes, handsign casting | Done, solo-tested; some passives and UI bits missing | [[build-classes-followup]], [[playtest-classes]] |
| Player menu on M | Built; stats show 0/100 for the test character, M/Esc untested | [[build-player-menu]] |
| Introductions (strangers see no name, prompt key H) | Built; 2-player test not run | [[build-introductions]] |
| Map overhaul, clothing, squad UI | Published | [[notes-index]] |
| Basic jutsu VFX | v3 Ball/Stream/Wall is what casting uses. Newer `ReplicatedStorage.Kurai.JutsuFX` v3 is in Studio but not wired in. Unreal v4: 15 effects made, conversion to Roblox stopped partway | [[fable-basic-jutsu-vfx-v3]], [[codex-jutsufx-v3]], [[jutsu-vfx-prompts]] |

Published by the owner: everything up to the fourth chat of 2026-12-20. Later Studio work may not be live.

### Test mode (must come out before a public release)
`KuraiFlags.TestGrantOpen` = true: auto-gives Taijutsu, `/infinite`, `/nocd`, `/class`, `/classes`, all elements and forms. Remove every `TESTING` block, then set the flag false. Ready prompt: [[other-systems-prompts]] (A). Details: [[build-showcase-mode]].

### Known bugs
- Taijutsu air counter: any jump + M1 hovers 0.3 s. Owner picks A (remove the branch in `AirGate.fistAir`) or B (needs a KnockedUp enemy within 8 studs).
- `ForceAir` can stay on a player after air combos (AirGate cleanup).
- Special blocks can loop after a stunning hit (DamageService stun paths only call `StopBlock`).
- `paperEffects[element]` nil error when the element isn't one of the 5.
- Transformed players may show no name; `Effects.DisplayName` still replicates.

### Waiting on the owner
- Picks in [[GAME-PLAN]] and the questions in [[decisions]].
- How many elements, at what odds, and whether clan matters.
- Permadeath design. Streaming stream-out mode and radius.
- Admin mismatch: 11100life is ModGui only, xKinG1342 is Adonis only.
- Is the 400-stud jutsu range cap right?
- Map leftovers: the original `Workspace.Water` box cuts into the ShaleQuarry valley; two floors without stairs at (17490, 850) and (11440, 7160).
- Clothing gaps: Snow has 3 outfits, Waterfall has no flak model, no rank tiers.

### Gotchas
- `multi_edit` fails on whitespace mismatches in long blocks: replace by line range with `UpdateSourceAsync` and asserts.
- `loadstring` isn't available in the Server datamodel: copy the source into a temporary ModuleScript, require it, destroy it.
- PowerShell 5.1 `Get-Content`/`Set-Content` garbles UTF-8: use the Write/Edit tools or `[IO.File]` with `UTF8Encoding($false)`.
- Parts spawned on the server far from the character don't stream to the client: build effects client-side.
- HttpService can't reach localhost: load local files through Studio's content folder with `GetObjects("rbxasset://...")`.
