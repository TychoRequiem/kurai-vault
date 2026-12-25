---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Sweep (read-only, Studio scan of all scripts except known-intentional)

> System page: [[systems/admin-and-security]] · All reviews: [[reviews/summary]]

## Backdoors
No new backdoor found. No hits for: >=8 decimal/hex escapes, 40+ space runs followed by code, getfenv/setfenv/loadstring (outside known items), require(<number>) (only the removed-comment in ServerScriptService.globvariables:1321), GetObjects, MessageOut, base64 blobs, blank/Vaccine/Fire/Spread script names. No active HttpService PostAsync outside ServerStorage.Webhooks: ServerScriptService.DevStuff.ErrorLogger:18 is inside a `--[[ ]]` comment block.
- INFO ServerScriptService.ChuninExams:483 / JouninExams:483 - TeleportService:Teleport to places 11990496473 / 6498421918. Likely your own exam places; confirm you own them.
- INFO LoadAsset(v) in AppearanceHandler:933/973, HAIRCUT scripts (WS.Map.Model, WS.Model, WS.HAIRCUT), StoredBodyTemplate.AppearanceHandler:405 - loads hair/hat ids from data. Low risk unless the id is client-controlled (not checked).
- INFO Hard-coded UserIds: StarterCharacterScripts.AppearanceHandler:904/1590 (8404869, gives FacePlate accessory), MiscHandler:130 (781066, UchihaReflex bool). Cosmetic and client-side; no admin power. MiscHandler:599 Name=="xx"/"x" and several Name=="" checks are harmless dead-ish checks.
- INFO Scripts parented in parts/accessories (TagHumanoid Sand/Snow/Water Sub, ExplosiveTag, KabutoArm/Head/Torso, .welds Cape capeIdle/Test of ~210 chars, KageChair Seat, HANDSIGNEXP/EXPTHINGY Head) are small and match normal tool/effect use; not examined line by line. Cape "Test" and capeIdle (ServerStorage..welds) are worth a 10-second look.

## Bugs
- HIGH ServerStorage.Tools["Wallet Swipe"].Script:60-62 - OnServerEvent(player, amount) adds/subtracts Currency by the client's `amount` with no typeof/range/cap check. Negative or huge amount steals or mints Ryo. The Connect is also made inside a function, so handlers stack. Fix: tonumber + math.clamp(amount,0,estats.Currency.Value), ignore the client value and use the server-known carried amount, connect once, and disconnect afterwards.
- MED Heuristic pass found no other client-amount writers to Currency in Server scripts besides the (already fixed) Drop/ToEco handlers.
