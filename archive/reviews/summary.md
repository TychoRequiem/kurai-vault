---
tags: [review, index]
status: snapshot
updated: 2026-12-19
---
# Kurai systems review: ranked summary (2026-12-19)

Ten read-only Sonnet reviews, one per system. Full details with script paths and line numbers are in the other files in this folder.

**Coverage was partial.** Several reviewers hit the 50-result search cap or skipped parts:
- old-age and ageing code
- training XP sources
- Akatsuki, Conquest and the NPC AI
- the Jounin exam
- the ~1,000 regular game remotes

**Verified:** the Drop and Send To Eco minting bug, checked by reading the scripts myself. Everything else comes from reading code only; nothing has been playtested.

## P0: cheats and money (fix before any public update)
1. **Drop / Send To Eco mint Ryo.** A negative amount passes the `Currency < Amount` check, so the player gains Ryo, and Send To Eco also drains the village bank. Scripts: `StarterGui.Main.HealthBar.Main.Money.Button.MainHandler.Drop.Script` / `ToEco.Script`.
2. **Hotbar remote writes saved values.** `PlayerInteraction.HotbarSaving:58-92` lets a client set any string value: Village, Title, Clan or Name. No size limit, so it can also break saves.
3. **Self-wipe.** `DialougeEvent("DataReset")` lets any client wipe their own data.
4. **Handsign training** trusts a client `won` flag, so its XP can be maxed in seconds.
5. **Respawn cooldown** (30 min) is checked only on the client, so a cheater can respawn every 20 s. Each respawn also leaks a server listener.
6. **Purchases:**
   - Two ProcessReceipt handlers compete (`ThingsForBean`, `DevStuff.DeveloperProducts`), and `ThingsForBean` grants any product.
   - Some products never return PurchaseGranted, so Roblox re-grants them on every join.
   - There is no PurchaseId de-duplication.
   - One NPC product is handled only by a disabled script.
7. **External `require(14791768057)`** in `ServerScriptService.globvariables` ~L1321 runs third-party code with full server rights. Verify its owner or replace it with a local copy.
8. **Discord webhook URLs** with tokens are hard-coded in about 15+ scripts, some readable by clients. Rotate them and move them server-side.
9. **"Only 3 servers allowed"** (`PlayerInteraction.Servers`):
   - It kicks everyone once its message-based counter goes above 3, and a crashed server leaves the counter inflated.
   - It also sends each server's IP to ip-api over plain HTTP.

## P1: broken features players notice
- **Progression:**
  - The old garbled rank block (`MiscHandler` L309-349) is the likely cause of the breakage above rank 14 / 2,000 XP.
  - The Chunin bonus never applies ("Chuunin" vs "Chunin").
  - Special Jounin is unreachable.
  - Accessories, mask and Wallet Swipe are re-cloned on every XP change (leak).
- **Missions:**
  - One error stops the whole queue until the server restarts (no pcall).
  - Only 5 of 19 missions are reachable.
  - Dialog NPCs (Bounty Hunter, Hagoromo) are gone from `workspace.NPCS`.
  - Bounty rewards are off.
- **Jutsu:**
  - 31 tree nodes have no tool and 27 have no module.
  - An error mid-cast leaves the jutsu stuck on cooldown.
  - The chakra check ignores the ×1.5 off-element cost, and holds can drive chakra negative.
  - Frostbite appears in the tree twice.
- **Event merchant** is fully broken and probably kills the global event loop.
- **Economy:**
  - Gourd purchases charge twice.
  - Ore selling is wrong (one ore of each type per click).
  - The village `Wipe` and `Enemies` values share one data store key.
  - Wallet Swipe takes 100% of the victim's Ryo.
- **Death:**
  - The hourly "log" prompt buttons probably never fire.
  - The teleport after a wipe never runs.
  - Hunger never drains on its own.
  - No combat-log penalty.
- **Squads:**
  - Leaving or being kicked during a mission corrupts the party.
  - Invites can be spammed or locked.
  - The exam size cap is ignored.
  - Pings are unlimited.
- **Clans:**
  - Odds are per village, then per clan, so small-village clans are much more common.
  - The reroll product doesn't reset headband or title.
  - Kage powers aren't re-checked on the server.
  - The rogue-recall village check never blocks anything.

## P2: big design projects
- **Combat:**
  - About 68 weapon copies of the combat code. Replace them with one config-driven module.
  - A bug in every copy cancels multi-target hits (`return` should be `continue`).
  - No server rate limits or range checks on attack, block, grip, loot or carry.
  - Grip can break or freeze the gripper.
- **Server trust:** jutsu range uses the client's mouse position.
- **Economy writes:** every bank or stock change does a data store write plus a MessagingService publish, unbatched.
- **Cleanup:**
  - dead duplicates: MiscHandlerBROKEN, SkillTree/Squads old copies, 235 jutsu tools without Stats, scroll tools in 5 places
  - 50+ `while true do` loops

## Good news
- Player data saving is sound: session lock, autosave, saves on leave and on shutdown.
- Combat damage and hitboxes are calculated on the server.
- The admin panel's remotes all check the caller. Its whitelist should use UserIds instead of names.

## Review files
| System page | Review |
|---|---|
| [[systems/admin-and-security]] | [[reviews/admin-and-security-review]] |
| [[systems/clans-and-villages]] | [[reviews/clans-and-villages-review]] |
| [[systems/combat]] | [[reviews/combat-review]] |
| [[systems/data-and-saving]] | [[reviews/data-and-saving-review]] |
| [[systems/death-and-lives]] | [[reviews/death-and-lives-review]] |
| [[systems/economy]] | [[reviews/economy-review]] |
| [[systems/jutsu]] | [[reviews/jutsu-review]] |
| [[systems/npcs-and-missions]] | [[reviews/npcs-and-missions-review]] |
| [[systems/progression]] | [[reviews/progression-review]] |
| [[systems/squads-and-social]] | [[reviews/squads-and-social-review]] |
| [[systems/admin-and-security]] | [[reviews/sweep]] (backdoor sweep) |

Back to [[Home]].
