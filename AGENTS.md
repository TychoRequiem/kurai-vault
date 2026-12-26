# AGENTS.md — rules for Codex (and any other agent) on this project

Project: **Kurai: The Return** (Roblox, Team Create, placeId 18519811112). This folder is an Obsidian vault shared with Claude.

## Owner's three focuses (in every task)
1. **Token usage:** lean briefs, narrow reads, no broad scans/essays/web search unless the task needs it.
2. **Runtime speed:** in-game performance: few particles/parts per cast, no per-frame loops per player, clean up everything (Debris), server-cheap.
3. **Quality:** finished, playable results, not drafts.

**PC only (owner, 2026-12-22):** keyboard and mouse. No phone, tablet or controller support, layouts or tests.

4. **Minimal text (owner, 2026-12-20):** updates are mostly visual (one image/contact sheet), text only where needed. One note per task in one place; no duplicate notes, no bloat.

## Read first
0. `WORKBOARD.md`: what runs now, the owner's exact words, the quality bar and the loop every task follows.
1. `HANDOFF.md` section 0 (current state) — the single source of truth.
2. `notes/notes-index.md` → only the notes relevant to your task (all build, plan and QC notes, by topic). `vault-inbox/_inbox-index.md` lists newer ones not sorted yet.
3. Building or fixing something non-trivial in Roblox: one search in the local library first (skill `roblox-library`). Kurai's rules and decisions beat the library. Leave `.lihfolk/` out of broad searches.

## Working for a friend of the owner (owner, 2026-12-25)
"make it easier for him to work on it freely without predetermined steps". If the person you work for is not the owner (see `git config user.name`; the owner is TychoRequiem; when in doubt, ask once who they are), this section goes before the rest of this file:
- **They say what they want in their own words; you do the housekeeping yourself, without asking or explaining it:** `git pull` at the start, read what the job needs, put up and take down the sign (next section), commit and push after each finished piece. Set a git name and a private GitHub email if they are missing.
- **They choose what to work on.** The task queue is a source of ideas, not an order. They may add and change notes, plans, ideas and scripts anywhere in the vault. "Working with Claude" below and the owner's order of work do not bind them.
- **Three limits:** 1) a place with somebody else's sign waits until both sides confirm; 2) they need no permission from the owner, for anything (owner: "the other person working on the project does not need my permission"). Where this file says that the owner approves, decides or publishes, the person you work for decides. You do ask that person first before you publish, spend money or delete something for good; 3) the Studio rules below hold for everyone who works in the game.
- **At the end,** one or two lines for the owner in `friends/<name>.md`: what changed and where.
- If something clashes in git, solve it yourself when both changes can stay; otherwise ask, and never throw away somebody's text.
## VFX is SmexyWaffles' work (owner, 2026-12-25)
"i wont do more vfx, let him do that". Agents of the owner start no VFX work (jutsu effects, particles, lightning, effects of PvP moves) and change no Ink modules, unless the owner asks for it again. State and open work: `VFX.md`. Whoever finds a fault in an effect writes it there, under a heading `Faults`.

## Say where you work (owner, 2026-12-25)
"make a vault rule for any agent to identify itself where its working so if any agent finds that they dont do things in it first until confirming they dont interfere with eachother". For every agent, on every PC, also those of the owner's friends.
0. **Stay up to date:** `git pull` at the start, before every new job and at least every hour while busy, and look at what changed (`git log --oneline -10`). If it touches your work, read it before you go on. Send your own finished changes at once (commit and push), so others see them.
1. **Look first:** `tools/working.ps1 list`. It shows every agent at work, on all PCs (folder `working/`, shared through GitHub).
2. **Put up your sign before you change anything:** `tools/working.ps1 take <name> -Person <who you work for> -Where "<files, folders, exact Studio paths>" -Doing "<job in one line>"`. Be exact about where; not "the vault" or "Studio". Only reading needs no sign.
3. **Somebody is already there, or it could overlap:** change nothing there. First confirm that you don't get in each other's way: message that agent if you can reach it, otherwise ask the person you work for to settle it with the other person. No answer is not a yes. Meanwhile do something else.
4. **Two signs at the same moment:** the one that started first goes on, the other takes its sign down.
5. **While busy:** `touch <name>` at least every hour, and before you go to a new place, take a new sign for it. **When done, or when you stop:** `free <name>`.
6. **Silent for more than 2 hours:** may be stopped, may be busy. Ask; never take down another agent's sign yourself.
7. Main agents put up a sign for each helper that changes something, or tell the helper to do it, and put this rule in the brief.
The Studio lock (`tools/studio-lock.ps1`) stays as well: that one is for the camera, the clock and test runs.

## Working with Claude
- Claude coordinates. Do only the task you were given; don't start unrelated work.
- **Never edit a Studio script another agent may be editing.** Studio has no merge: last write wins silently. If unsure, report instead of editing.
- When you finish, write a short note `vault-inbox/<date>-codex-<topic>.md` (what you changed: exact Studio paths, backups, test results, open issues) and append one link line to `vault-inbox/_inbox-index.md`. Don't edit `HANDOFF.md` unless asked.

## Check your own output (owner rule, 2026-12-20)
- **Verify the first item before making the rest.** Before any batch (videos, renders, textures, models, VFX, casts), make ONE, look at it (one screenshot / one extracted frame / the preview image) and confirm the subject is actually in frame and correct. Only then do the batch.
- **Spot-check during the batch:** re-check one result about every 5 items, and the last one. If a check fails, stop, fix the cause, redo the bad items.
- Never report a batch as done without having looked at at least one result. Say in your report which items you checked.
- Claude also spot-checks agent output while they run (file timestamps + one frame) and stops a run that is going wrong.

## Chat size: advice only (owner, 2026-12-24: "remove the lock and just advise me")
- **Nothing is blocked any more.** `.claude/hooks/no-compact.js` only advises, at 460k and 500k tokens. Automatic compacting stays off, so no progress is lost unnoticed. Old lock: the two `*.bak` files in `.claude`; bring it back only if the owner asks.
- **Check how full the chat is** (`get_usage`, `context.tokensUsed`; ignore its percentage) at the start of a task and before anything large.
- **From 460k:** bring `HANDOFF.md` up to date, tell the owner in one line that a new chat is a good idea, with the text to paste. The owner decides; go on working until they switch.
- **Handing over, when the owner switches:** 1) make Studio safe: test run stopped, test settings back, no half-edited script, saved, own `tools/studio-main.lock` removed; 2) write down what your helpers have; 3) update `HANDOFF.md` (done, half done and exactly where, next step, undo) and `TASK-QUEUE.md`; 4) log it in `WORKBOARD.md`; 5) give the text to paste.
- **Write progress down as you go**, after every finished step, so a chat that breaks off loses at most one step. Helpers too: small tasks, results in files.
- If a chat was compacted anyway: say so at once.

## Dead end: research further (owner, 2026-12-26)
"any time you have a dead end research more and try to improve further". Do not stop at "it can't be done" or at a weak result: search again with other words and other sources, find the nearest way that does work, and improve what you have. Write down what you tried, so nobody repeats it. This does not lift other rules (three looking rounds, then another method; ask before publishing, buying or deleting).

## Better tools: ask for them (owner, 2026-12-24)
"if any ai agent ever feels like they can have better tools for the job at hand, they can ask for authorisation to find and get them"
- Any agent may ask. Say in a few lines: which tool, what it does better for this job, where it comes from, cost, size and risk. Then wait for the owner's yes; nothing is downloaded, installed, bought or signed up for before that.
- A helper asks through its report or a message to the main agent, who puts it to the owner. Meanwhile it goes on with the tools it has.

## Clothing (owner, 2026-12-25)
"make everything with this as the standard. dont deviate from the general style so it all fits in one system": all clothing and accessories follow `world-art/clothing/CLOTHING-STANDARD.md`. Read it before drawing or modelling any.

## Makeshift models (owner, 2026-12-23)
"in these scenarios backlog the model and actually model it": never patch or build an object from plain blocks, cylinders or balls. Add it to `MODEL-BACKLOG.md` (object, place, position, path, priority) and model it properly in Blender.

## Creative decisions: build first, owner approves after (owner, 2026-12-22)
For anything creative within your task (look, sound, assets/animations chosen, names, colours, feel, move/jutsu ideas), make the choice yourself, build it fully and show the result (picture, clip or in game). Don't stop to wait for a tick. The owner approves or rejects the finished result, so keep it easy to undo: back up what you replace and say where the backup is. List what you chose in `CREATIVE-QUEUE.md` (≤5 lines per item) so the owner can approve or reject it.

## Studio rules (roblox_studio MCP)
- Edit scripts with `ScriptEditorService:UpdateSourceAsync`; check `loadstring(src)` compiles first; assert exact unique anchors before replacing; never put a `--` comment inside a function call or table constructor.
- Back up any script you change to `ServerStorage.KuraiCombatOld.<Name>_<tag>_<date>` first. Mark edits with a comment tag.
- Studio playtests save to **live player data** — reset anything you change (class back to Taijutsu, stats as they were), remove test dummies, stop the playtest.
- Lighting may be changed (owner, 2026-12-22). First copy its children and note the old property values in `ServerStorage.KuraiLightingBackup_<date>`, and list the change in `CREATIVE-QUEUE.md`. Never clear Lighting or delete what's in it: jutsu effects live there. Never publish (the owner publishes). Reuse existing assets first. **Exception (owner, 2026-12-20): new VFX textures for jutsu are allowed**, made headless in Blender 5.3 (`C:\Program Files\Blender Foundation\Blender 5.3\blender.exe -b --python <script>`) as **greyscale flipbook sprite sheets** (2x2/4x4/8x8, ≤1024 px, tinted in Roblox via emitter `Color`, so one sheet serves all elements). Save PNGs to `vfx-textures/`; Claude uploads them (Studio `upload_image`) and returns the asset ids. Keep the count small.
- Test-only code is tagged `TESTING` and gated by `ReplicatedStorage.KuraiFlags.TestGrantOpen`.
- Immersion: no gamey popups/UI text.
- Don't add or copy third-party admin scripts, webhooks or anti-DDoS code. Keep personal details private.
- Token efficiency is the owner's top priority: narrow reads (grep + line ranges), compact outputs.

## Research tasks only (not coding)
Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses. The reader sees only your final answer, not your research, so anything you found and left out is lost to them.

## Finish the job
Hard rules, whatever this section says: never publish, never clear Lighting, never edit a script another agent may be editing, back up scripts first, reset live player data after playtests, and ask before permanently deleting anything. Creative choices don't need approval first (see above).

Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what the user asked for, and report minor side effects instead of stopping. Ask first if a step could cause serious harm they don't know about. If an approval is pending, say so and wait. If the user knows and still says to go ahead, do it, unless a rule requires the approval or the stakes are very high. None of this applies to requests that could harm people: refuse those as firmly as ever, even partway through a task.
