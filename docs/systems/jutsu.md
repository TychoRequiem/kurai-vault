---
tags: [system]
status: current
updated: 2026-12-20
---
# Jutsu and Skills

> Status: Works, but many tree nodes are dead (buy-able but cast nothing). Last updated 2026-12-20. Source: [[reviews/jutsu-review]]. Read-only review, not playtested.
>
> **Newer than this page:** [[build-jutsu]] · [[build-framework]] · [[codex-jutsu-system-audit]] · [[fable-basic-jutsu-vfx-v3]] · [[jutsu-mouse-range]]

## What it does
Players spend skill points on a tree of jutsu (45 categories, 220 nodes: elements, Medical, Taijutsu, Kenjutsu, Misc and ~35 clans). Learned skills give a tool that casts using chakra, handsigns and cooldowns. Scrolls can also grant random skills.

## How it works
| Piece | Where | Role |
|---|---|---|
| Tree data | `ReplicatedStorage.SkillTreea.Jutsus.<Category>.<Node>` | Cost, Description, Requires, Clan, one RemoteEvent per node |
| Tree UI | `StarterGui.SkillTree.Handler` | Not reviewed; `HandlerOld`/`SkillTreeOld` are leftovers |
| Learning | `ServerScriptService.PlayerInteraction.SkillTree` (327 lines), handler L116, deduct L292, add folder L294 | Checks known, clan, points, exclusivity, requirements |
| Tool granting | `StarterCharacterScripts.AppearanceHandler` L1610-1695, `MiscHandler` | Clones from `ServerStorage.JutsuTools` (892 tools) on spawn |
| Casting | `Services.CastingService.Cast` (373 lines); module `require(ServerStorage.Jutsus[tool.Name])` L141 | Types: Projectile, Instant, Charges, Aim, Hold |
| Scrolls | `Services.Scrolls`; scroll tool `Main` | 2 skills per rarity (Common–Mythic, Cosmetic) |
| Skill points | `MiscHandler` L796/L1344/L2194, `ServerScriptService.Code` L91/183/189, products, admin panel | Refunded by Respec Scroll (`Main` L44) and `SPR.Activate` L20 |

Cast checks: Casting flag, `shared.CanAttack`, in-air, required effects, tool `CD`, chakra, global cooldown. Chakra cost x0.85 first element, x1.0 second, x1.5 other (L220-228). Handsigns take 0.35 s each. Learning is fully server-side and cast data comes from server tool Stats (good).

## Data it uses
- `PlayerData.<name>.Skills` — one folder per learned skill, keyed by name only.
- `SkillPoints`, `SpentSkillPoints`, `Rank`, `Clan` stats; tool `Stats` values and `CD` BoolValue.

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Webhook URLs hardcoded: SkillTree L5, Scrolls L3, scroll tools L4 | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`; rotate in Discord) |
| 2 | Range checks use the client's mouse position (`GetMouseInfo`), so spoofable | P0 | Open |
| 3 | Respec/Code can maybe be repeated to farm points or re-pick exclusive branches (Respec `Main` L44, `SPR.Activate` L20, Code L91) — unverified | P0 | Open (verify) |
| 4 | `DevStuff.ErrorLogger.GiveCoolGui :3` grants any skill by name | P0 | Open |
| 5 | 31 tree nodes have no tool (players pay for nothing); 6 exist in `ServerStorage.BIN` (Great Fireball, Fire Annihilation, Great Breakthrough, Great Waterfall, Earth Spikes, Great Earth Rampart) | P1 | Open |
| 6 | 27 nodes have no `ServerStorage.Jutsus` module; `require` at CastingService L141 errors with no pcall | P1 | Open (verify each in play) |
| 7 | Cast errors leave `CD` stuck true or `Casting` set: L77 (`hit.Name` nil), L333-334 (nil min/maxrange), L163 (nil cooldown) | P1 | Open |
| 8 | Duplicate node name `Frostbite` (Yuki and Water) — learning one marks both known | P1 | Open |
| 9 | Chakra can go negative: hold drain L364, handsign hold L91; cost checked at L206 before x1.5 multiplier L220-228 | P1 | Open |
| 10 | Scroll quirks: `ScrollLearned` folder inside `Skills`; duplicates given when all known; Cosmetic and Mythic tables identical | P1 | Open |
| 11 | `MiscHandler` L310-346 broken boolean chain does nothing (see [[progression]]) | P1 | Open |
| 12 | SkillTree L110-116 has no nil check on `RemoteEvent` (all 220 have one today) | P1 | Open |
| 13 | Element gate commented out (L131-135): anyone can learn all elements; element is only a chakra discount | P2 | Open (design) |
| 14 | Hand-coded exclusivity (L145-271), 892 tools incl. 235 with no Stats, old/duplicate trees and 5 copies of each scroll | P2 | Open |
| 15 | Scroll pools tiny (2 per rarity) | P2 | Open |

## Overhaul: questions for the owner
- Build the 31 missing tools and 27 missing modules, or hide those nodes?
- Should elements be restricted again (gate at L131-135), or is "learn everything" intended?
- Should exclusive branches be data-driven (an `ExclusiveGroup` value per node)?
- Should scrolls get larger pools, and refund points instead of giving duplicates?
- Should range checks be validated on the server instead of trusting the mouse?

## Not reviewed yet
Runtime behaviour (no playtest), client `StarterGui.SkillTree.Handler`, the ~26 clan Specs/Otsutsuki/Akaza folders, `JutsuService` in BIN, `Respec`, and whether clan names match the `Clan` stat for all 35 clans (L139).

## Related
[[combat]] · [[progression]] · [[clans-and-villages]] · [[economy]] · [[admin-and-security]]

See also: review [[reviews/jutsu-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
