---
tags: [review]
status: snapshot
updated: 2026-12-19
---
# Economy review (read-only)

> System page: [[systems/economy]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

Note: line numbers are from script_read. Roblox paths are abbreviated: SSS = ServerScriptService.

## 1. How it works
- Ryo = `ServerStorage.PlayerData.<name>.Currency`. It is saved by the DataStore.Handler / PlayerData module.
- Village economy: `SSS.PlayerInteraction.Economy.EconomyManager` (778 lines).
  - Per village it creates values under `ReplicatedStorage.EconomyInfo.Villages.<v>`: ShopTax, MissionTax, MineLevel, Bank, Anbu, Enemies, Allies, Warred, Wipe, Cooldowns, AnbuHitStatus and Items/<item> (stock, default 20). (lines 206-310)
  - Each value is loaded via `_G.AeroServer.Modules.Data` (store `global`).
  - Every change does `serverData:Set` and a MessagingService publish `ECONOMY_VALUE_UPDATE`. Publishing is skipped in Studio. (189-200)
- Shops: it replaces the `Workspace.Shops.<village>` parts with `ShopTemplate` clones (312-590).
  - Price = SellPrice + ShopTax%. The tax goes to the village Bank and to the buyer's `PaidToEco` if they belong to that village.
  - Rogue and Akatsuki have 999 stock and are not saved. Akatsuki items cost 0.
- Missions: `_G.MissionWon` pays Ryo and gives Bank tax (595-717). `_G.MissionLost` takes mission XP (719).
- Wars: `_G.AddWarXP` transfers half the loser's bank and stock (756-774).
- Ore: `Workspace.Sell Ore.Script`, plus copies in `MineStuff.Mist.Craft`. It pays 25/40/55/70/85 minus tax, and the tax goes to the Bank.
- Codes: `SSS.Code` is chat-based. `!code SORyo` gives 2500 Ryo, once per `UsedCodes` entry.
- Wallet Swipe: `StarterPack.Grip.Grip.Script:515-534`.
  - With the skill, the gripper takes ALL of the victim's Ryo.
  - Without it, the gripper gets 1/4 and the victim keeps 1/3.
- Merchant event: `SSS.GlobalEvents.Events.Merchant`, spawned by `EventSpawnHandler` every 1200-1600 s.
- Developer products have 3 ProcessReceipt scripts: `SSS.ThingsForBean:8`, `SSS.DevStuff.DeveloperProducts:25`, and `SSS.Dialouge Server Thing`. The last one is disabled, and a second copy of it is live.
- Style trainers: the dialog text says 5,000 Ryo (`ReplicatedStorage.NPC Dialogs.*:67`).
- White Scarf shops: `Workspace.Shops.*.White Scarf | $1500.Script`. HANDOFF says these are already disabled and exit with a warning.

## 2. Bugs
1. **Ryo menu Drop and Send To Eco are dead.**
   - `StarterGui.Main.HealthBar.Main.Money.Button.MainHandler:31,53` fire RemoteEvents `Drop` / `ToEco`. These are children of the LocalScript itself, inside StarterGui.
   - No server script listens to them. I grepped `ToEco` and `Drop.OnServerEvent`, and found nothing.
   - The buttons play the cash sound and do nothing. Ryo is never removed, and no ECO value is added.
   - Client-side rules: Drop is limited to 25-1000 with a 4 s cooldown, and Send To Eco to 25-450 with a 420 s cooldown. Line 44 has a hard-coded username `"no"` that raises the cap by 9999.
   - Negative amounts are blocked client-side only. If a server handler is ever added it must re-check the amount.
   - Line 39 calls `tonumber(amount)` BEFORE the digit check. Typing text makes `string.sub(nil)` error. The other order is correct in Drop.
2. **Developer products: competing ProcessReceipt assignments.**
   - Two live scripts assign `MarketplaceService.ProcessReceipt`, and only one survives, depending on execution order.
   - `ThingsForBean` handles 1752233704 (clan wipe) and 1740356250 (Edo Tensei). It returns Granted for ANY product id.
   - `DeveloperProducts` handles 1155746969, 1219431882, 1273983048, 1226991600, 1268449508, 1268453801, 1272740725 and 1272741863.
   - Whichever loses, its products fail or are silently granted without the item.
   - Both can only be revived by merging them into one handler.
3. **DeveloperProducts returns nothing for 3 products.**
   - Gene change (1155746969), Wipe (1219431882) and HardCode (1226991600) fall through the `if` and the function returns nil. Roblox treats this as not granted, so the receipt is retried at every join and the item is re-granted each time.
   - It does not check `receiptInfo.PurchaseId`, so there is no duplicate protection at all.
   - `getPlayer` can return nil. The next line, `play.PlayerGui`, then errors, and the purchase is never confirmed.
   - Lines 38-40, 46, 51 and others use `Players:GetPlayerByUserId` without a nil check. Players who left will error and the receipt is retried.
   - Line 53 uses `PlayerData:FindFirstChild(player.Name)` and then calls `skills:GetChildren()` and destroys them.
   - Random reroll product 1272740725 calls `math.random` before `math.randomseed` (lines 197 and 200). This is cosmetic.
   - Line 133 of the clan reroll has an operator-precedence bug: `a or b or c and d`.
4. **Dialouge Server Thing (live copy).** `Event.OnServerEvent` handles "REROLL" by prompting product 1738752937. This id is handled only by the DISABLED copy, so a player who buys it gets nothing, and the receipt is returned as Granted by ThingsForBean. Also `wipeModule.DataResetWithReroll` runs right after the prompt call, not after a purchase.
5. **EconomyManager line 283: the `Wipe` value uses the key `villageKey..otherKeys.Enemies`.** It shares a data store key with Enemies. Whichever sets last overwrites the other. Enemies data can be corrupted by Wipe writes. It should use its own key (no-one has noticed since it needs a separate key such as `WipeKuraiTheReturn1`).
6. **MissionWon (595-717).**
   - `pay`, `tax`, `village` and `partyLeader` are shared across the party. `tax` is mutated per member (654-659), so it carries over to the next member and the Bank gets the last value (714).
   - `data.Currency.Value + pay-tax` pays the members, but the Bank gets only one `tax`, not one per member.
   - `MissionReward[b]` nil for an unknown mission causes an arithmetic error, and the pay is lost.
   - `partyLeader` can be nil, so `partyLeader.Name` at 715 errors if the leader left.
   - Many `game.ServerStorage.PlayerData[v.Name]` lookups throw if a member left.
7. **Shop purchase flow (EconomyManager 402-425).** The Gourd branch has no `return`. It deducts money, then falls through into the normal path (457-471), which clones the Tool and calls `deductMoney()` again. The player is double charged and stock is removed twice.
8. **Sell Ore.** The `hasore` variable in the click handler is always nil: `hasdaore` returns nothing (lines 44-56, 82).
   - The "Go get ore!" branch never runs, and clicking without ore shows "All Ores Sold".
   - Only ONE of each ore type is sold, because `FindFirstChild` finds one. Players must click repeatedly.
   - Only the Backpack is checked, so a held tool is ignored.
   - Line 71 compares `villageowns.Value < buystats.Village.Value` with `<`. This is only valid if both are numbers, but the Village value is a string. If this errors, the whole sell stops.
   - `Sell` uses the player's own village taxes for the bank, so Rogue works only if `Villages.Rogue.Bank` exists. It does.
9. **Merchant event is completely broken.**
   - It requires `SSS.DataHandling.DataManager`, `SSS.ItemSpawning`, `SSS.MerchantWeapons` and `ServerStorage.Assets["Travelling Merchant"]`. None exist.
   - `eyes`, `chosedeyes` and `LogModule` are undefined globals.
   - `EventSpawnHandler` calls `require(Event).spawn()` with no pcall, inside the only spawn loop. The first time it picks the Merchant (the ONLY event), it errors and the loop dies. In effect no global events ever run.
10. **Gourd and Chakra Paper.** The shop checks that `Element1Known` is true for Chakra Paper. A missing check for Academy students could be intentional.
11. **`SSS.Code:217-236`.** `Chatted` is connected on every CharacterAdded (a new connection per respawn). The `UsedCodes` folder is created before rewards, so multiple connections do not double-grant. Rewards for `!code SORank` add Rank without checking the cap (the `<24` check applies to the whole block but not to SkillPoints). The booster list `{"1,"}` matches no username, so booster codes are dead.
12. **ThingsForBean EdoTensei.** `PlayerData:WaitForChild(plr.Name)` can hang forever. It sets Lives2 = 4 and then calls LoadCharacter (which kills the player's current position). Not tested.
13. **EconomyManager line 563.** `v.Name` refers to the destroyed shop part. It works because the Name still reads, but it is fragile.
14. **Shop prompts.** `clickable = false` is set, and errors between 368 and 570 (for example a missing Backpack) leave the shop unclickable forever for everyone.

## 3. Exploits / trust problems
- **Secrets in source:** 5 hard-coded webhook URLs, with tokens, in `EconomyManager:10,65,745`, `DeveloperProducts:17` and `Grip.Script:561`. Anyone with place edit rights can read them. The StarterPack Grip script is client-visible: anything inside `StarterPack` is replicated to the client's Backpack, so the `Grip.Script` source is exposed to exploiters if it is a LocalScript. Rotate these webhooks.
- **Free wipe:** the client can fire `DialougeEvent:FireServer("DataReset")` and the server calls `wipeModule.DataReset(Player)` without any check (`Dialouge Server Thing:6-9`). It is self-harm only, but a good grief vector via social engineering. The "Hagoromo" dialog also uses it.
- **Free purchase prompts:** "RESPAWN" and "REROLL" let a client spam product prompts.
- **Codes:** `!code SORyo` is guarded per profile, but the code strings are in source and in chat. If a profile wipes, the codes can be reused (the `UsedCodes` folder is wiped with it).
- **Wallet Swipe** takes 100% of the victim's Ryo, and the victim loses Ryo equal to the gain. It is a sink-neutral transfer that can leave newcomers with no money. There is no cap and no check that the victim was in combat. Server-authoritative, so it is not a technical exploit, but a design concern.
- **Shop checks are server-side**, which is good. They use the server price, village and rank, so there is no client price control. Stock is shared across players, so one player can empty it.
- **Item cloning:** `ShopTemplate` price and stock are read from the server only.
- **No receipt de-duplication** (see bug 3). Without storing PurchaseId, a data store failure in the middle of a grant could double-grant (for example a clan reroll).

## 4. Performance / data stores
- Each village value does a Get on server start (about 290 reads, now gated to 4 in flight per HANDOFF section 2). Start-up is slow: items appear after the gated loads finish, which may take well over 60 s when the store is throttled. Shop parts stay in their original state until then.
- Every Bank / stock / tax change causes one `serverData:Set` and one `PublishAsync`.
  - There is no batching or debounce. During busy shopping or ore selling it can exceed the MessagingService limit (about 150 + 60 per player per minute) and the Set queue.
  - Failed publishes are not caught (`PublishAsync` is not pcall-ed, line 192), so a throttle error can stop the Set below it from running.
- Last-write-wins sync: two servers editing the same value overwrite each other. Bank deposits from two servers can be lost.
- Fix idea (from HANDOFF): one record per village with `UpdateAsync`, merging deltas rather than absolute values.
- Rogue/Akatsuki keys over 49 chars are never saved. Also item keys such as `<village>KuraiTheReturn1Empty Eight Triagrams Seal1` can exceed 49 chars for Waterfall/Whirlpool, so they never save.
- `Sell Ore.Script` is copied into several places in Workspace, and each copy runs separately. The `Workspace.Shops.<village>` White Scarf scripts are also copies.

## 5. Design weaknesses and recommendations (priority)
1. **P0:** merge the receipt handlers into ONE ProcessReceipt, with PurchaseId dedupe stored in the player profile, nil checks and an explicit return for every product. Return NotProcessedYet if the player left or the profile is not loaded.
2. **P0:** fix `EventSpawnHandler` (pcall plus skip missing events) and either rebuild the Merchant or delete it. Right now the event system is dead.
3. **P0:** rotate and remove the hard-coded webhook URLs (use a server-only module or secret).
4. **P1:** implement server listeners for Drop and Send To Eco, or remove the buttons. Server-validate the amount (integer, >= 25, <= balance, rate limit). Remove the hard-coded username cap `"no"`.
5. **P1:** give `Wipe` its own key (line 283). Debounce and batch the economy writes. Wrap PublishAsync and Set in pcall.
6. **P1:** fix the Gourd double charge, the Sell Ore `hasore` check and the one-of-each limit. Fix the per-member tax in MissionWon.
7. **P2:** gate "DataReset" behind a confirmation on the server (and a debounce).
8. **P2:** design: Ryo sources are missions, ore, codes and grips. The sinks are shop tax and trainers (5,000). There is no cap or inflation control. Wallet Swipe at 100% is harsh. The shared stock of 20 per item can be drained by a single player. Consider per-player limits and a restock timer (I found none).
9. **P2:** collapse the Sell Ore copies into one module and remove the legacy `EconomyGuiOld`, `EconomyGui1` and `ShopTemplate.Script` (disabled).

Not verified: runtime behaviour (no playtests per the rules), the `Aero.Modules.Data` internals, trainers' server-side purchase code (not located), the MineLevel economy and the AnbuHit flow.
