---
tags: [sand, map, qc]
date: 2026-12-23
---
# Sand, round three

![[world-art/sand/sand-round3-2026-12-23.jpg]]

Place 98054327347819, saved as version 103, not published. Per point: `world-art/sand/inspection2-2026-12-23.csv` (columns fixed + looked at again).

- **Fixed:** the 7 rows and the "Academy" column on the outside board. Trim fits the beehive domes; soft sand slopes along the cliff foot.
- **Built:** gate square: second shade with seat, second tent, packs, jars, wind fences, wheel tracks. Outside: way station with shade, trough and cart; a caravan of three carts. All in `Sand.GateCamp`, attribute `r3`. No camels: no camel or horse model exists.
- **Undo:** `ServerStorage.KuraiSandReplaced_2026-12-23` (terrain copies carry their corner in the name). New texture 113640100958145 (`world-art/sand/tex/cart_tracks.py`).
- **Checks after the last edit:** parts 7,174 (was 7,048, +1.8%); 88 goals reachable from spawn, 0 missed; no usable spot under the sand; 3,170 edge rays, 26 open, the same ones as before (gate opening, and over the gate wall from y 325 up); floating: only 6 `stairtrim`, old window trim set in the stairs. Roofs and floors of the interiors were checked before the last sand edits.

## Playtest (04:53, one)
Saving and travel gates off, both back on, lock removed. Test character set to Sand on the server for the session.
- **Shops: still the OLD ones** (one click = one purchase, no window), so "walk away with the window open" and Esc do not apply; a click from 24 studs does nothing. Refused with 0 ryo in 8 shops (shop 2 not proven: the item clicked was sold out).
- **Bought:** ramen 6x in shop 1 and 4x in shop 5 (limit 10), kunais 4x (then full), kunai, weights, rod, chakra paper, explosive kunais, pouches 1 and 2; money right each time. Refused with a reason: vest and pouches 3 and 4 (rank), gourd (clan), second paper, 11th ramen, poisoned kunais (pouch full).
- **Missions:** squad of 1, board F, 4 heaps swept, completed: +18 ryo (60 minus Sand's 70% mission tax) and +40 experience. Rank E on both boards refuses an Academy Student.
- **Training:** Parkour costs 100, start and end reached, finished in 57 s (faster walking speed than normal).
- **Campfire** at the training yard heals about twice as fast as standing still. Health jumped to full in earlier tests because of the test attribute `KuraiInfinite` (`ClassService` 506-509).
- **Dash and wall jump** at the cliff 2875,24215: stays inside; you can stand on a ledge of the invisible edge about 10 above the sand.
- **Not there in Sand:** barber, furnace; `MineStuff.Sand.Furnaces` is empty.

## Script faults (nothing changed)
- White Scarf (`Shops.Sand["White Scarf | $1500"].Script` line 43): `Assets.Accessories.TobiramaScarf` is missing. The sale stops, no money taken, and the scarf stays dead until the server restarts. `Accessories` is also missing from the player data (line 47).
- `EconomyManager` 516-529: with a full stack of 20 kunais the shop says "Bought" but gives nothing and takes nothing.
- Fishing Rod, `FishingGui.Frame.Frame.Handler` line 3: `BarMain` is missing.
- `MissionQueueSystem` 354: compares the village with the name of the training, so the village rule on the training board never works.
- `BingoDataHandler` 76 and 135 still write to the live store from Studio when notoriety changes (did not change in this test). `Aero.Modules.Data` 718 does its `dss_api_check` write at every Studio start.
- Sound 6670282148 is not approved; rice balls and shurikens still have no shop item.

## Not proven
A purchase in shop 2 (spoon sold out, gourd is clan only, paper already owned) and shop 9 (ramen limit reached); buying five of one kind only fits ramen and kunais, the rest is limited to one; katana (already owned); Rock, Chakra and Kunai training; missions E, D, C; campfire at the gate; edge by hand in other places; frame rate. Webhook scripts named in WORKBOARD were not blocked during the test.