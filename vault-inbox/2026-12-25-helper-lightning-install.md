# New Thunderbolt look INSTALLED in main (KuraiRealLightning), 25 December 2026
Picture from real casts: `progress/jutsu/thunderbolt-installed.jpg`. Approved by the owner on `lightning-both.mp4`. **Place not saved by me; not in Leaf or a package, not published.**

- **Changed:** `ReplicatedStorage.Kurai.InkLightning`, only Thunderbolt's part (13,828 -> 19,613 characters). Live source and disk file were equal before. `jutsufx/ink/InkLightning.luau` is equal to main again.
- **Undo:** put the source of `ServerStorage.KuraiCombatOld.InkLightning_reallightning_2026-12-25` back; on disk `jutsufx/ink/InkLightning_before-reallightning_2026-12-25.luau.bak`.
- `build.py` still works: it replaces the Thunderbolt part between the same two headings.
- **Pictures** (group 10611047, all approved, `real-lightning/ids.json`): rbolt0 83273988809908, rbolt1 123965779966984, rbolt2 77176908231786, rcore0 136319944088477, rcore1 115427687280455, rember0 117946637950122, rember1 109897813716501, rground 110261162381426, rcrown 111850123282574.

**Test run in main** (temporary floor and dummy at -50, 293, 24156; gone with the run)
| Move | Casts | Damage (book) | Beside the aim point |
|---|---|---|---|
| Thunderbolt | 36 | 18 (18) in all 21 aimed at the dummy | hit at 5, 6.5, 7.5; no hit at 8.5 and 10 |
| Storm Pearl, Forked Bolt, Thunder Needle | 3 each | 14 (14) every time | not tested |

- No error from InkLightning on client or server. Effects folder 156 before and after, no bolt left behind. All nine pictures load.
- Ground discharge, seen from above with markers at 7 studs: inside the ring. The picture's furthest tips reach 7.2 by measurement.
- Settings before -> test -> after: SaveInStudio true, false, true; TravelServer on, off, on; PlaceRole Menu, Leaf, Menu.

**Open**
- No film: Studio draws only 9 pictures a second while it is not the front window. So real-time smoothness and frame rate were not judged. For a film Studio must be in front.
- Errors that are not from this script: sound 6670282148 "Asset is not approved for the requester"; "Http requests can only be executed by game server".
- Not checked: other players' view, slopes, roofs, buildings, the villages, the sound by ear, the saved player record itself.
- Later jobs: thunder sounds; the other moves in this look.

---
# Second test run: smaller Thunderbolt with aftermath (25,526 characters), installed by the coordinator
Picture: `progress/jutsu/thunderbolt-small-installed.jpg` (12 moments; all real casts except "five strikes"). Script not changed by me. Live source and disk file equal. Not saved, not published.

- **Errors:** none from InkLightning on client or server. Others in the log: sound 6670282148 not approved, "Http requests can only be executed by game server", and once on the server "DataStoreService: AccessForbidden ... GetAsync, Data Store: global".
- **Damage and hit area:** 18 every time it hit; beside the aim point hit at 5 and 7.5, no hit at 8.5 and 10, as before. Storm Pearl, Forked Bolt, Thunder Needle: one cast each, 14.
- **Aftermath:** 10 arcs and 4 stones with trails in every cast on flat ground; smoke there but very faint. Last object gone 1.66 to 1.80 s after the strike (measured at 9 pictures a second, so 0.1 s either way).
- **Nothing stays:** effects folder 156 before and after. Five real casts in a row took 12 s and did not overlap; so also five strike messages 0.25 s apart over the game's own remote: peak 371, back to 156. In a row the dummy is pushed 1.5 to 3 studs per hit, so the fifth cast on the same spot misses it (9.5 studs away).
- **Broken off** (stunned between release and strike), 3 times: no strike, no stones, no damage, folder back to 156.

**Uneven ground: faults, only in the looks** (stone height = middle of the stone above the real ground; flat ground 0.10 to 0.23)
| Place | Stones | Arcs partly under the surface |
|---|---|---|
| Slope 20 degrees, 3 casts | 11 of 12 fine or up to 0.4 too high, 1 sunk 0.2 | 17 of 30 |
| Slope 35 degrees, 3 casts | 5 of 12 fine, 4 float (0.5 to 1.4), 3 sunk (1.3, 1.5, 9) | 19 of 30 |
| Wall 2.5 studs away, 3 casts | 4 of 12 end inside the wall | 9 of 30 |
| Step of 1.2, 2 casts | all 8 fine | 9 of 20 |
| Step of 3, 2 casts | 3 of 8 end inside the block | 8 of 20 |

- On 35 degrees the upper half of the ground discharge is under the ground, with a straight cut edge. On 20 degrees it looks fine. What is inside a wall is hidden, so it reads as arcs that stop at the wall.
- **Causes:** arcs and discharge are laid out level at the height of the strike point. Stones: height looked up once at an estimated landing place, never more than 1.5 above the strike point; `Kit.flatOn` looks from only 3 studs up, so on a steep rise it starts under the surface.
- **Older rule, not this effect:** the server looks for the ground from 8 studs above the caster. On a target 12.8 higher the strike landed on the floor under the slope.

Settings before -> test -> after: SaveInStudio true, false, true; TravelServer on, off, on; PlaceRole Menu, Leaf, Menu.
**Not checked:** real-time smoothness (Studio in the background: 9 pictures a second), other players, real terrain and buildings, a thin wall seen from behind, roofs, sound by ear, the saved player record.
