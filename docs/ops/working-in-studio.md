---
tags: [ops]
status: current
updated: 2026-12-20
---
# Working in Studio

## Team Create and publishing
- Every Studio edit saves to the shared cloud session immediately. Opening the place again joins the same session.
- Nothing is live until **published**. Publish with **Shut Down All Servers**: old servers would otherwise keep using the old data stores and old code.
- Ask the owner before publishing.
- Older versions are only in Version History, and restoring one reverts the whole place. Back up first.
- Studio ids change when a place is reopened; always look the place up by name.

## Before the next publish
- [ ] Rotate every webhook in Discord, paste new URLs into `ServerStorage.Webhooks`.
- [ ] Fix Wallet Swipe ([[systems/economy]]).
- [ ] Decide on the HardCode product and the broken Cosmetic Scroll pickup ([[systems/economy]]).
- [ ] Leave-and-rejoin data test.

## Playtesting
- Studio playtests **save to real data** (`ServerStorage.SaveInStudio = true`).
- Start by pressing the load menu's button (`PlayerGui.Load.Frame.TextButton`).
- Edits apply from the next playtest.
- One playtest at a time; agents must not stop each other's.

## Editing rules
- Edit scripts with `ScriptEditorService:UpdateSourceAsync`, then check they compile with `loadstring`.
- Never put a `--` comment inside a function call or table.
- Lighting may be changed (owner, 2026-12-22): back it up first, never clear it (steps in `AGENTS.md`).
- Don't copy TOG scripts, webhooks, Adonis or anti-DDoS code.
- Prefer the game's own systems (e.g. WIPE) over raw data store writes.
- Keep the owner's personal details private.
- Don't `require()` the PlayerData module from the command bar: it makes a second copy that loads and saves the same player.

## Map inspection (`tools/`)
1. `tools/clipscan.luau`: paste into `execute_luau` (Edit) with `REGION` set. Read-only. Lists CLIP (trees/rocks/builds cutting into builds), GROW (foliage into builds), FLOAT (props above the ground) and DUP (doubled parts that flicker), with positions.
2. `tools/views.luau`: paste into `execute_luau` (Edit) with `REGION`, `MAX_VIEWS`, `SKIP_FIRST`. Picks an overview and a player-height spot per area, checks line of sight, turns StarterGui off during the run and back on after (backup attribute `KInspectWasEnabled`). Returns `startMs|names`.
3. `tools/capture-series.ps1 -OutDir progress\inspect\<region> -StartMs <startMs> -Names "<names>"`: captures each view on the same clock as a 640px JPEG and makes labelled 2×2 sheets (`sheet-NN.jpg`) for a reviewer. Studio must stay open (not minimized). The viewport crop assumes the current Studio layout.
Overviews look hazy because of the Atmosphere; player-height shots are the clear ones.

## Agents
Sonnet at low effort for read-only sweeps, Opus at medium for building; token efficiency first. Agents stay in their own area.
