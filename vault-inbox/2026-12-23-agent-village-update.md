# Villages brought up to date with main (2026-12-23)

Pictures: `world-art/village-update-2026-12-23/` (leaf-, mist-, sand-). Method: `tools/village_update.luau` (list, swap, rest).

| | Leaf | Mist | Sand |
|---|---|---|---|
| Saved | v159 | v100 | v129 |
| Packages swapped | 37 | 38 + KuraiLoading (was missing) | 38 |
| Equal to main (own fingerprint, 85) | 85 | 85 | 85 |
| Compile errors | 0 | 0 | 0 |

- **Also in:** KuraiMove, KuraiNPCMove, KuraiUnstick, KuraiNPCPeople + baked Ground; old dialogue off; PlaceRole = village, CharacterCreator true, NPCSystem false.
- **Kept per village:** own Rock.Rock; Leaf also its own Location. Village-only package changes were older lines, main's newer ones taken.
- **Barber (HAIRCUT):** Roblox returns "HairAccessory" without a space; stands now accept both (tag KuraiBarber). Main v989 (6), Leaf (1), Mist (6). Sand has no stand.
- **Sand:** `Shops.Sand["White Scarf | $1500"].Head` transparent (was 0).
- **Backups:** `ServerStorage.KuraiCombatOld`, tags `_village_`, `_move_`, `_barber_` + `2026-12-23`. Jutsus, JutsuTools, Assets: the older package version is the backup.
- **Played in all three:** HUD, menu, wardrobe, clothing, katana sprint, dash, 5 cuts, respawn; no script errors. Mist also: loading screen, swimming out at 2 spots without jumping, shop plate, barber click.

**Open**
- Sand: click on the White Scarf plate did not register with the sword in hand; sheathed worked in Mist. Cause not proven.
- Barber: full visit by a player with hair not tested (hair lines run by hand in Mist, hair shows).
- Mist has one road out, to Leaf; no gate straight to Sand (coordinator: not needed now).
- Sound 6670282148 not approved; many ContentId lines; client warning "Infinite yield ... Humanoid" in Mist and Sand.
- Not tested: travel, mission board, campfire, dragging the rock, second player, changing outfit.