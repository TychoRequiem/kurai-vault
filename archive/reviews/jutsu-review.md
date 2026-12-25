---
tags: [review]
status: snapshot
updated: 2026-12-19
---
# Review: Jutsu and skills (read-only, Studio 08fd587a)

> System page: [[systems/jutsu]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1. How it works
- **Tree data:** `ReplicatedStorage.SkillTreea.Jutsus.<Category>.<Node>`. Each node has an `IsJutsu` folder (Cost, Description, later Requires and Clan) and a `RemoteEvent`. There are 45 categories (elements, Medical, Taijutsu, Kenjutsu, Misc and about 35 clans) and 220 nodes. `StarterGui.SkillTree.Handler` is the UI. `HandlerOld` and `SkillTreeOld` are leftovers.
- **Learning:** `ServerScriptService.PlayerInteraction.SkillTree` (327 lines). At boot it builds `JutsuFrom`/`JutsuTo` links from the Beams and a recursive `Requires` list, and copies clan names into `IsJutsu.Clan`.
  - A remote handler per node (L116) checks: not already known, clan matches, enough SkillPoints, hand-coded exclusivity rules, requirements owned.
  - Then it deducts points (L292) and parents a `Folder` named after the jutsu under `PlayerData.<name>.Skills` (L294).
  - `SkillLearnedClient` tells the client (L309-325).
- **Granting tools:** nothing in the tree script gives tools. `StarterCharacterScripts.AppearanceHandler` and `MiscHandler` clone from `ServerStorage.JutsuTools` (892 Tools) on spawn, based on the Skills folders. Dojutsu are handled at AppearanceHandler L1610-1695, gated on eye ownership and skills.
- **Casting:** each tool's `Script` builds a `packet` from the tool's own `Stats` values (e.g. `JutsuTools.Lightning Bolt.Script` L11-17) and calls `Services.CastingService.Cast` (373 lines).
  - Cast checks: Casting flag, `shared.CanAttack`, in-air, required effects, the tool's `CD` BoolValue, chakra, global cooldown.
  - Chakra cost is x0.85 for your first element, x1.0 for your second, x1.5 otherwise (L220-228).
  - Handsigns: 0.35 s each, with a hold drain.
  - Execution: `require(ServerStorage.Jutsus[tool.Name])` (L141), then `.Jutsu` or `.Jutsu2` run in a coroutine.
  - There are five types: Projectile, Instant, Charges, Aim, Hold.
- **Scrolls:** `Services.Scrolls` has rarity tables of 2 skills each (Common to Mythic, Cosmetic). Each scroll tool's `Main` calls `GiveSkill` and destroys the tool. Scroll tools exist in 5 places: JutsuTools, Scroll, Tools, ConquestRewards.Loot and more.
- **Skill points:** earned in `MiscHandler` (L796, L1344, L2194), `ServerScriptService.Code` (redeem codes, L91/183/189), DeveloperProducts and the admin panel. They are refunded by the Respec Scroll and `SPR.Activate`.

## 2. Bugs
1. **Tree nodes with no tool (31):**
   - Thrust, Iron Grip, Soaring Dragon Flash, Great Fireball, Fire Annihilation, Chidori Nagashi, Dynamic Entry, Gate of Healing, Byakugan Upgrade 1 and 2.
   - Great Breakthrough, Violent Whirlwind M2, Passing Typhoon M2, Accurate Puppetry, Scorch Blast, Wind Fan M2, Crystal Prison, Laser Volley.
   - Great Earth Rampart, Earth Spikes, Rumble M2, Clone Throw M2, Water Whip M2, Water Gun M2, Tearing Torrent, Water Pillar M2, Great Waterfall.
   - Genjutsu Release M2, Shadow Clone Upgrade 1 and 2, Transformation M2.
   - Many are M2 or upgrade flags (probably intended), but some are real jutsu. `ServerStorage.BIN` holds Great Fireball, Fire Annihilation, Great Breakthrough, Great Waterfall, Earth Spikes, Great Earth Rampart, so they were moved out of the live tools. Players pay points for nothing.
2. **27 tree nodes have no module under `ServerStorage.Jutsus`**, so `require(Jutsus[tool.Name])` (CastingService L141) errors.
   - Examples: Iron Grip, Chakra Scalpel, Ice Sword, Copy, Gentle Fist, Wind Fan, Puppet, Steel Shuriken, Chakra Blades, Snowflake Chakrams, Chakra Longswords.
   - Some are probably handled by other mechanisms (dojutsu tools, `SkillCaster`), so verify each one in play.
   - `Cast` does `require` with no pcall, and it runs after nothing has been set. The error aborts before `CD.Value = true`, so the tool just does nothing.
3. **Duplicate node name `Frostbite`** (Yuki and Water). Skills are keyed by name only, so learning one marks the other as known, and the Requires chains collide.
4. **Handler wiring:** SkillTree L110-116. `remote = v:FindFirstChild("RemoteEvent")`, then `remote.OnServerEvent` with no nil check. One node without a RemoteEvent breaks the whole server script loop. Currently all 220 have one. It also iterates every child of each category (including non-jutsu children like "IsClanJutsus").
5. **`jutsuInfo.Parent.Parent` (L126, `requiredElement`)** is unused. The element check is commented out (L131-135), so any element tree can be learned by anyone. Is this intended? The Element1Known/Element2Known stats (L120-121) are fetched but never used.
6. **Possible CastingService errors:**
   - L77: `hit.Name` when the ray hits nothing (`needswater`) errors, and `casting` is never cleaned up.
   - L333-334 (Aim): `maxrange` and `minrange` are nil if not in the packet, so the compare errors.
   - L333 happens after the `CD` flag is set, so an error leaves the CD stuck true (tool dead until respawn).
   - L163: `cooldown > 30` errors if `cooldown` is nil.
   - Hold loop (L364) and Handsigns stay in `repeat` forever if the character dies. The `check` Heartbeat is disconnected, but the hold loop only ends when `Holding` is false or chakra <= 0. The Holding value is cleared on Unequipped, so this is probably OK.
7. **Chakra can go negative.** Hold drains (L364) and the handsign hold (L91) subtract without clamping. Also `cost` is only checked against `chakra.Value < chakraCost` using the base cost, before the x1.5 off-element multiplier is applied (check L206, multiplier L220-228). So an off-element cast can end up below 0.
8. **Scroll quirks:**
   - `GiveSkill` adds a `ScrollLearned` Folder in `Skills`. Because `Skills` is a flat bag of names, a jutsu called "ScrollLearned" would collide and it also gets sent to the client as a skill (L317-319).
   - If all 2 skills of the rarity are known, the code gives a duplicate anyway (Parent a second Folder with the same name, after 20 tries).
   - `ScrollLearned` blocks all later scrolls forever (Main L19) unless respec removes it. Check Respec.
   - "Cosmetic" and "Mythic" tables are identical.
   - All scroll names exist in JutsuTools (checked).
9. **SkillTree L145-160 exclusivity** uses name lists. "Strength Of A Hundred" (L251-271) has a O(n*m) loop and blocks learning anything not Medical, clan or Misc. The clan list `clanskills` is rebuilt per click (L162-249). The `uzumakimoves` variable is unused.
10. **`MiscHandler` L310-346:** `Stats.Experience.Value = 0 and ... == ... + 1` is a chain of boolean expressions, not statements. It does nothing (and may set Experience to false/0).
11. **`DevStuff.ErrorLogger.GiveCoolGui :3`** (HANDOFF) grants any skill by name.

## 3. Exploits / trust
- **Good:** learning is fully server-side (remote carries no args), and cast packets come from server-side tool Stats, not the client. The client can only pick which tool to Activate.
- `ServerFunctions.GetMouseInfo(player)` (used for all range checks) is the client's mouse position, queried from the client. Range, `rangeMaxY` and Aim target checks are only as honest as that. Clients can lie about target position, so range limits are spoofable.
- **Webhook URLs hardcoded** in SkillTree L5, Scrolls L3, scroll tools L4. Anyone with Studio/place access can read them. Rotate them and move them to a server-only module/secret.
- The tree script runs per skill for every player and the remote has no rate limit. Spamming just no-ops, but each call does `GetStat` x7 and the clanskills build. Add a debounce.
- Skills folders are per-player data values under `ServerStorage` (not replicated), good. But **Respec Scroll** (`Main` L44) sets `SkillPoints = Rank` and `SPR.Activate` L20 sets it to `SpentSkillPoints`: verify nobody can respec repeatedly to re-pick exclusive branches or farm points (Code.lua L91 also adds Rank points per redeem).
- `Cast` for NPCs (`player` is a model): `pStats = BotService.GetStats()`, so bots skip elemental discount checks and rely on shared state.
- `ReplicatedStorage.SkillTreea` copy is client-readable. Hand-coded rules live on the server, fine, but costs and requirements are visible to cheaters (harmless).

## 4. Performance
- 892 Tool templates in JutsuTools, 235 without a `Stats` folder (junk or non-jutsu). `ServerStorage.Jutsus` has 157+ modules. Each cast calls `require` (cached, fine) but `ServerStorage.Jutsus:FindFirstChild(tool.Name.." M2")` runs each M2 cast.
- `AppearanceHandler` (L1610-1695) clones dojutsu/skill tools via a long hand-written chain on every spawn and on every eye change. This runs per character, from a huge script.
- `Handsigns` uses `wait()` loops and a Heartbeat connection per cast (`check`), acceptable, but `wait(cooldown)` threads linger for long cooldowns.
- Every cast does `character.Effects` loop for `HandSignBoost`. Minor.
- SkillTree boot loops over every descendant 5 times and adds ClickDetectors (MaxActivationDistance = huge) to nodes in the replicated tree. Minor but unneeded for server-side only logic.
- Duplicate trees: `Workspace.SkillTreea` and `ReplicatedStorage.SkillTreea` both exist, and `SkillTreeOld`, `HandlerOld`, `BIN.SkillTreeOld`.

## 5. Design weaknesses and recommendations (priority order)
1. **Audit dead nodes.** Make a data table (name, category, cost, tool?, module?) and either build the 31 missing tools / 27 modules or hide those nodes from the tree. Right now players can buy skills that cast nothing. Start with Great Fireball, Fire Annihilation, Great Waterfall, Earth Spikes, Great Earth Rampart, Great Breakthrough (all exist in BIN, so restoring them is cheap).
2. **Wrap `Cast` in pcall** and always reset `CDObject.Value = false` and remove `Casting` on error. Guard nil `maxrange`/`minrange`/`cooldown`, nil `hit`.
3. **Fix duplicate `Frostbite`** (rename one) and move bookkeeping like `ScrollLearned` out of `Skills` into its own folder.
4. **Rotate and centralise webhook URLs**.
5. **Re-validate cost with the final chakra cost** (after element multiplier) and clamp chakra at 0.
6. **Server-validate mouse info** (raycast from the character's camera direction or clamp distance), at least for range-limited moves.
7. **Replace hand-coded exclusivity** (SkillTree L145-271) with data: an `ExclusiveGroup` StringValue on nodes. Also drops the rebuilt clan list.
8. **Decide on elements.** The element gate is commented out (L131-135), so Element1Known/Element2Known and the 0.85/1.0/1.5 chakra rules are the only element identity. Players can learn all five elements, so "Element" is a chakra discount only. Either gate it again or accept it.
9. **Clean up** old trees (`SkillTreeOld`, `HandlerOld`, BIN copies, `Workspace.SkillTreea`), 5 copies of each scroll tool, ~235 Stats-less tools, and 7 duplicate-named tools (Kunais, Kagune, Kagune2, Flak, Grand Rotation, Vacuum Barrage, Dual Kagune).
10. **Scroll pools** are tiny (2 per rarity). Expand them or make tables data-driven. Do not give a duplicate when all are known; refund instead.
11. **Test in-game** Respec/scroll interplay and the clan-locked branches (only checked by `Clan` StringValue equality, L139, which is case/name sensitive: verify the clan names in the tree match the `Clan` stat values for all 35 clans).
12. **Not verified:** actual runtime behaviour (no playtest, read-only), the client Handler (`StarterGui.SkillTree.Handler`), the 26 non-listed clan Specs/Otsutsuki/Akaza folders under `Jutsus`, `JutsuService` in BIN, and `Respec`.
