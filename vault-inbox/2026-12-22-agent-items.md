# Item models remade (2026-12-22)

Sheet: `world-art/props/items-2026-12-22.jpg`. Judged in Edit, not play-tested. No script edited.

## In (main place)
- Scrolls (respec, gates, eyeball, slug, rare, earth, heaven, findable, mission), open Weapon Scroll, senbon, smoke and flash bomb, explosive seal, 3 empty seal plates, chakra paper, onigiri, ramen, spoon, pickaxe, 6 ores and bars, fishing rod and float, pouches 1 to 4, weights.
- New: Tool `ServerStorage.Tools.Fish`. The Fishing Rod script (line 111) cloned it, but it did not exist.
- Grip changed on purpose: Chakra Paper 0.07 outward (arm poked through; old value in attribute `GripBeforeItems`). All other grips and sizes as they were; bombs are 0.79 and 0.92 high instead of 0.82.
- `ReplicatedStorage.KuraiItemLooks`: one display mesh per item for icons, also for throwables whose Tool has no parts (attribute `Items` = item names, `KunaiExplosive` = tagged kunai).

## Kunai and shuriken: in (2026-12-23, main v899)
22 models swapped with `world-art/props/items_swap_kunai.luau` logic; size, tip direction and welds unchanged. `Assets.Throw.Shuriken` is now a MeshPart (was a Part). Seen as stills on a StarterCharacter copy in Kunai1, Kunai3, KunaiRun and ThrowQuick; still to check moving: one hold and one throw (animation agent).
**The kunai players hold and throw is `Assets.VillageKunais.<village>`, not `Equip.OldKunai`** (no script uses that one). The part colour tints the grip cloth.

## Added 2026-12-23 (main v903)
- Loose eye (`EyeTemplate`, both folders): was a plain white ball, now an eye with iris, veins and nerve. Same look for every eye type. Grip 0.13 outward (old value in `GripBeforeItems`).
- Sealed Beast plate (both folders): the three pictures in its Script are now SpecialMeshes with the same names, so the script puts the matching wooden plate on. No script edited.
- Shop plates in main (`Workspace.Shops`): Leaf and Cloud looked at, they float in empty air without a building. Nothing to dress there; the others were not looked at.

## Leaf
Shop counter `goods_c`: flat kunai and white scroll stack replaced by real items (model `items`); cloth thicker to hide old handles in the timber mesh. A rebuild of `goods_c` from the build script would undo this.

## Undo
Main: version 861 is before the first swap, the version before 899 is before the kunai swap (now 903). Leaf: version 44 (now 45). Old looks were not kept.

## Asset ids (group 10611047)
Models: ninja 107272878627873, goods 81938248852816, work 74067458804054, plates 118595985990396, village kunai 90377035086764, eye 104485236090391. Source: `world-art/props/items_*.py`.

## Packages needing a new version
ServerStorage: Assets, Tools, JutsuTools, Jutsus, Missions. Not packages: Scroll, ConquestRewards, Ramen, KuraiItemLooks; copy those by hand to other places.

## Check in the playtest
| Do | Should see | If not |
|---|---|---|
| Hold each scroll, seal plate, spoon, pickaxe, ore, fish | sits in the fist, nothing floating | Tool `Grip`, `Handle` |
| Eat onigiri and ramen | whole item visible, steam above the bowl, gone after eating | `Food.*.Script`, welds `Union`, `Bowl` |
| Use chakra paper (each nature) | burns dark, soaks, crumbles; wind: two torn halves fall | `Chakra Paper.Script`, `Handle1`, `Handle2` |
| Throw senbon, smoke bomb, flash bomb; place a seal | flies point first, smoke and sound as before | `ServerStorage.Throwables.*` |
| Fish until you catch one | float on the water, line to the rod tip, a Fish in the backpack | `Fishing Rod.Script` 111, 143 |
| Buy pouches 1 to 4, wear weights | on the hip, leg, arm and both legs | `Assets.Pouches`, `Weighted Gear.Script` |
| Drop and pick up a scroll; find a world scroll | can be clicked, particles | `PlayerInteraction.Position` 69 |
| Use a spoon on a knocked player, or an eyeball scroll; seal a beast | an eye in the hand; the plate with the matching sign | `EyeTemplate.Handle`, `Sealed Beast.Script` children |
| Hold, throw kunai, tagged kunai, shuriken in two villages | grip colour per village, trail from the blade, tag tied to the ring | `Kunai.Equip`, `Throwables.Kunais` |

## Open
- Not remade: Weapon Scroll M2 and Raijin kunai (jutsu effects), glowing Blade Storm knife. Kept: skill scroll, gourd, katana.
- No model or item behind the shop plates Dango and Rice.
- Unused, not deleted: vials, `HammerTool`, `Missions.Scroll.Scrollo`, `VillageKunais.Model`, all three `OldKunai`.
- Weak spots: thin light lines along the battens on the back of the seal plates; small stretch marks on the back of pouch 3; ramen bowl 1,950 triangles.
- 23:10: two of my captures ran during the UI agent's camera turn and moved the camera. UI should look at its shots from that minute.
