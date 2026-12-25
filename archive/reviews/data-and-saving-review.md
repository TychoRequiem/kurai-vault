---
tags: [review]
status: snapshot
updated: 2026-12-19
---
# Review: data saving + remotes that write saved data

> System page: [[systems/data-and-saving]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

Read-only review. Studio `08fd587a`, Edit datamodel. Nothing was changed or played.
Not fully audited: the ~50+ other `OnServerEvent` handlers (grep stops at 50). Also not read: `ServerStorage.Aero.Modules.Data` internals (`ForServer`, used by economy and bingo).

## 1. How it works
- **`ServerScriptService.DataStore.PlayerData`** (667 lines). One record per player, key `User_<UserId>`, store `KuraiPlayerData`. Value is `{Data, Meta{Lock, SaveCount...}}`.
  - Join: `getProfile` (:403) runs `loadProfile` (:193). One `UpdateAsync` reads the record and stamps `Meta.Lock = {JobId, Time}` (:209-232). It waits up to 17x4s for another server's lock (:44-45). It force-takes the lock after that, or at once if the lock is older than 30 min.
  - New player: a second `UpdateAsync` creates the record, with a race retry (:250-289).
  - All requests go through `request()` (:127): max 4 in flight, waits for the request budget, 6 retries with backoff.
  - Save: `saveProfile` (:322) builds the payload via BeforeSave and `sanitize`. It keeps the last good value for fields that can't be stored. `UpdateAsync` aborts if the lock now belongs to another JobId (:355-358, kicks the player).
  - Leave: `PlayerRemoving` (:585) retries the save with lock release for up to 55s (`LeaveSaveTimeout`).
  - Autosave: every 30s tick, saves a profile if it is dirty and 300s old, or if its lock is 600s old (:617-635).
  - Shutdown: `BindToClose` (:637) clears InCombat, then saves everyone with release, waiting up to `ShutdownTimeout` = 25s.
  - Studio: no writes unless `ServerStorage.SaveInStudio` is true (:59-61).
- **`DataStore.Handler`** (~2400 lines) creates `ServerStorage.PlayerData/<name>` value folders from `PlayerData(key, player)` views.
  - Every Value `Changed` calls `valueStore:Set` (:401-405). Table values (Hotbar, skills) re-serialise the whole folder on every child change (:462-510).
  - `GetRawDataOffline` uses `PlayerData.GetOfflineData`, a plain read (:2407).
- **Economy:** `PlayerInteraction.Economy.EconomyManager` uses Aero `Data.ForServer()` for village values (Bank, taxes, stock, relations). Each change calls `PublishAsync("ECONOMY_VALUE_UPDATE")` and then `serverData:Set` (:189-200).
- **Bingo:** `PlayerInteraction.BingoBook.BingoDataHandler` stores the `Bounties3` table through Aero Data. It uses MessagingService `BINGO_TABLE_UPDATE` (:130, :162).
- **`PlayerInteraction.Servers`:** counts servers over MessagingService `SERVER_UPDATE`, with a cap of 3.
- **Dead legacy:** `ServerStorage.BIN.Datastore` (old per-stat SetAsync) sits in ServerStorage, so it never runs. `ClanInfo` creates a `GlobalDataStore` it never uses (:5). `FarsAutopd` is disabled.

## 2. Bugs
1. **`EconomyManager:279-286`: the `Wipe` value uses `villageKey..otherKeys.Enemies`.**
   - It shares a data store key with `Enemies`. Any change to `Wipe` overwrites the saved `Enemies` JSON, and the reverse.
   - Fix: give it its own `WipeKuraiTheReturn1` key. Check first whether `Wipe` is used at all.
2. **`EconomyManager:189-199`: `PublishAsync` runs unprotected before `serverData:Set`.**
   - A messaging error or rate limit throws, so the data store write is skipped and the value is not saved.
   - Fix: `pcall` the publish, or do the Set first.
3. **`BingoDataHandler:124-141`: `saveData` can hang for good.**
   - `saving = true`, then an unprotected `PublishAsync`. If it throws, `saving` stays true and every later `saveData` spins forever on `repeat wait() until not saving`. Bounties then stop saving.
   - Fix: `pcall` it and reset `saving`.
4. **`BingoDataHandler:162-182` and `:59-72`: a server echoes its own update.**
   - MessagingService delivers to the publisher too. Each save triggers `ClearAllChildren`, a rebuild, and a 4s `dontSave` window. Edits made in that window are not saved, and the bounty list flickers.
   - Fix: add a `JobId` to the message and ignore your own.
5. **`BingoDataHandler:120`: the `Get` result's success flag is ignored.**
   - On a failed read, `tblVal` is an error string and `pairs` throws, so the script dies. There is no loadFailed guard like the economy has.
6. **`ClanInfo.chooseClan` (:32-45) and `Handler:302`: random clan and ChakraFlow.**
   - A new player's random defaults are only written back via `Dirty` when a value is nil (`PlayerData:442`). That works, but a failed or "released" profile silently drops `Set` (:456). Only an issue when the load fails.
7. **`Servers:7`: `http:GetAsync("http://ip-api.com/json/")` is unprotected.**
   - A failure or the 45/min rate limit throws and kills the script. That also skips the BindToClose "Delete" publish.
   - It sends the server's IP to a third party over plain HTTP.
8. **`Servers:21-34` and `:84-117`: the server counter is inflated by crashes.**
   - `num` only goes down on a "Delete" message. If a server crashes or hits a hard timeout without one, the count stays high.
   - When `num > 3`, `Servers:63-79` kicks every player on the new server with "Only 3 servers allowed". The same counter-reset race happens after "Shut Down All Servers".
9. **`UpdateBind` (PlayerInteraction.HotbarSaving:58-62): `char:FindFirstChild` runs before the nil check.**
   - It errors if the player has no character in `workspace.Alive`.
10. **`PlayerData:608-612`: the profile table entry is removed 40s after leaving.**
    - A rejoin within that time works, because profiles are keyed by the Player instance. Fine.
11. **`PlayerData:342-344`: `Dirty` is set false before the request and restored on failure.**
    - A change made during the in-flight save sets Dirty again, so it is not lost. Fine.
12. **`PlayerData:50` vs the Roblox limit: `ShutdownTimeout` is 25s.**
    - With a full server (4 concurrent requests, the budget, 6 retries each) not everyone may finish. Players who miss it lose up to 5 min of progress. The lock goes stale after 30 min, so the next server force-loads their old data.

## 3. Exploits / trust problems (highest first)
1. **`UpdateBind` (HotbarSaving:58-92) lets the client write any string StringValue under its PlayerData folder.**
   - `DataSlot = plrdata:FindFirstChild(Slot, true)` takes a client-chosen name and searches all descendants.
   - `DataSlot.Value = Key` (:81) runs with a client-chosen `Key`. `InvalidKeys` only blocks a few key letters.
   - `FireServer("Village"/"Title"/"Clan"/"Name"..., "Hokage", "SaveBind")` can overwrite saved string stats. That is rank, village and clan spoofing.
   - Fix: a whitelist of `EightSlot`, `NineSlot`, `ZeroSlot`; require `type(Key) == "string"`, with a length cap and a real-key whitelist.
2. **`StarterGui.Main.HealthBar.Main.Money.Button.MainHandler.Drop.Script:2-8` and `ToEco.Script:2-11` never validate `Amount`.**
   - A negative `Amount` passes `Currency < Amount` and then does `Currency - (-N)`. That mints unlimited saved money. `ToEco` with a negative amount also drains the village bank.
   - A non-number errors. NaN passes, and `sanitize` then drops NaN on save.
   - There is no rate limit on the drop.
   - Fix: `typeof == "number"`, finite, `Amount >= 1`, `math.floor`, a max, and a cooldown.
3. **`Training:51-54`: the `won` flag comes from the client and has no rate limit.**
   - Each `FireServer(true)` adds 7.3 HandsignExperience, up to the 4000 cap. Hand-sign xp can be maxed in seconds.
4. **`HotbarSaving:15-23`: `position` is validated and `toolName` is not.**
   - Any string, of any length, goes into the saved hotbar. A huge string pushes the record toward the 4MB limit. Then every save fails, the player's progress is lost, and the failed saves retry for 6 rounds.
   - Also, `Kick("no exploits")` on a bad slot is easy to abuse for griefing only if `position` can be spoofed for others, which it can't.
   - Fix: check that `toolName` is a string, at most 50 chars, and exists in the player's inventory or tool list.
5. **Webhook URLs are hardcoded in script source:** `Handler:10-11`, `EconomyManager:10, :65, :745`.
   - Any place copy, or a leaked `.rbxl`, exposes them. Rotate them and move them to ServerStorage or a Secret.
6. **`Handler:2279`, `MiscHandler` and others reach `ServerScriptService.DataStore.Handler.ClanInfo` from StarterCharacterScripts (client).**
   - ServerScriptService doesn't replicate, so those lookups fail or nil on the client. Not an exploit, but dead or broken code.

## 4. Performance / throttling
- **Join:** 1 `UpdateAsync` (2 for a new player) per player, versus the old 4 or more. No `GetSortedAsync` any more. Good.
- **Server start (`EconomyManager:206-312`):** for each of 11 villages it does about 10 value Gets plus one per shop item (`script.Items`, with a spawn each). With maybe 30+ items, that is several hundred `GetAsync` calls in a burst. It goes through Aero Data, so check whether it has its own throttle. Rogue and Akatsuki keys over 49 chars are skipped with no request (good).
  - The old save-per-change path was not throttled in the code I read. Consider batching the whole village into a single key.
- **Economy save rate:** every `Value` change (Bank per purchase/mission, item stock per sale) calls `serverData:Set` plus a `PublishAsync`. The messaging limit is about 600/min plus 240 per player. Busy shops can hit the limits. Debounce 5 to 10s and coalesce.
- **Bingo:** each bounty change publishes the full table. Debounce it.
- **Player saves:** 1 write per 5 min per dirty player, plus a lock refresh every 10 min even if clean. A 40-player server is about 10 writes/min against a budget of 60 + 10 per player. Fine. The 1s stagger is good.
- **Handler `saveData`:** every `Changed` event on a hotbar slot or skill re-serialises the whole table folder and does `deepCopy`. Cheap per call, but it is O(n) work per Value change. It could batch with `task.defer` or mark Dirty only.
- **`request()` holds an inFlight slot while waiting for the budget (:133-136).** One starved budget type blocks the other request types. Minor.
- **`PlayerData:322-330`: `saveProfile` busy-polls with `task.wait(0.1)`.** Fine.
- **Rollback:** the old OrderedBackups are gone. Recovery is only through data store version history (30 days). A bad `Set` is saved on the next autosave. Consider writing `Meta.Backup` or a periodic extra key.

## 5. Recommendations (priority order)
1. **Lock down `UpdateBind`** (exploit 3.1): whitelist the 3 slot names, string and length checks.
2. **Validate Amount in Drop and ToEco** (3.2) and rate-limit them. Check the other money remotes and the `Bag` pickup script.
3. **Server-side the handsign training** (3.3): count wins on the server, add a cooldown and a time check.
4. **Clamp `toolName`** in `HotbarSaving` (3.4); add a 4MB guard in `buildPayload` that rejects an oversized key and keeps the previous value.
5. **`pcall` all `PublishAsync` calls** in EconomyManager and Bingo, and fix the stuck `saving` flag (2.2, 2.3). Add a `JobId` echo filter to Bingo (2.4).
6. **Fix the `Wipe`/`Enemies` key clash** (2.1) after checking what `Wipe` is used for.
7. **Make `Servers` safe:** `pcall` the http call, or drop it. Or remove the 3-server kick (it can lock everyone out after a crash). Don't send IPs to ip-api over HTTP.
8. **Move webhook URLs out of the scripts** and rotate them.
9. **Shutdown:** the budget is 30s total for BindToClose; consider raising `ShutdownTimeout` to 28 and skipping profiles that are not dirty (the leave-save has already run).
10. **Test items from the open list:** leave and rejoin the same server, the lock takeover after killing a server, and publishing with Shut Down All Servers (an old server still holding a lock would hit `lostLock` and kick players).
