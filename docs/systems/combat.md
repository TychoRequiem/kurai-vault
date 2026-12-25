---
tags: [system]
status: current
updated: 2026-12-20
---
# Combat

> Status: Works, but with several open bugs, no server rate limits and ~68 copy-pasted weapon scripts. Last updated 2026-12-20. Source: [[reviews/combat-review]].
>
> **Newer than this page:** [[combat-patch-locked]] · [[combat-phase1]] · [[combat-tuning-1]] · [[combat-guard]] · [[qc-combat]]

## What it does
Players punch or swing weapons (M1 light, M2 heavy), block (hold F), use a sub move (R) and push (E). Damage and hitboxes are worked out on the server, so clients never send damage. Gripping (executing) a downed player is also part of combat.

## How it works
| Piece | Where | Role |
|---|---|---|
| Client input | `StarterPack.Combat V2` (LocalScript) L30-211 | M1/M2/F/R/E fire remotes from the held tool's `Wep` folder |
| Server stubs | `StarterPack.Combat V2.{Light,Heavy,Block,Sub,Push}.Script` | Call the matching weapon function |
| Weapon logic | `ServerScriptService.Services.CombatFunctions.<Weapon>.Light/Block/Sub` | ~68 near-identical copies (Light 14-20 KB each) |
| Attack gate | `ReplicatedStorage.Shared.CanAttack` | Blocks attacks while Attacking/Block/Stunned/Ragdolled/Executable/Carryingg/Hydrification/NoAttack tags exist |
| Fist combo | `CombatFunctions.Fist.Light` L26-758 | Air counter L50-194, air combo L203-498, ground combo L504-758; hit 5 is a finisher (85 knockback, L670-676) |
| Damage | `ServerScriptService.Services.DamageService` `damage` L21 (~1500 lines) | Checks iFrame/SuperArmor/Block/Dodge, then applies damage L211; block L960-1011 |
| Sub move | `CombatFunctions.Fist.Sub` L5-57 | Dodge frames, 6 s cooldown |
| Grip (execute) | `StarterPack.Grip.Grip.Script` L117, L389-406 | Seats a downed target within 6 studs, then kills it |
| Loot / Carry | `StarterPack.Grip.Loot.Script`:9, `Carry.Script`:10 | Not read in detail |

Combat state is stored as named folders/values under `character.Effects` (Attacking, Stunned, KnockedUp, SubCD...). Hitboxes are server-side.

## Data it uses
- `character.Effects` tag folders (state machine, see above).
- Damage "packets" (damage, stun, speedset...) — untyped and unchecked.
- Lives2 is reduced by Grip kills (see [[death-and-lives]]).

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Discord webhook URL in plain text, `Grip.Script` L479, L561 | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`; rotate in Discord) |
| 2 | No server cooldown/range checks on Light/Heavy/Block/Sub/Push/Grip/Loot/Carry (Block spam creates instances) | P0 | Open |
| 3 | Client can fire any held weapon's remote; server doesn't confirm the equipped tool matches | P0 | Open |
| 4 | Sub cooldown: server `Fist.Sub`:19 skips the NoSub/genjutsu checks the client does (L182) | P0 | Open |
| 5 | Knockback can be deleted by the player (network ownership); unfixable without server-authority movement | P0 | Won't fix (needs P2 rework) |
| 6 | Early `return` in Heartbeat loops (`Fist.Light` L109, L110, L117, L342, all copies) makes the swing miss other targets | P1 | Open |
| 7 | Precedence bug `Fist.Light` L27 skips ground combo when only jumping; Grip L209/L219 same | P1 | Open |
| 8 | Grip can leave attacker stuck Stunned (Speed -999999999999) if animation never stops (L389-406) | P1 | Open |
| 9 | Grip L180 errors on any model without `Effects` (dummy/puppet), failing the grip for all | P1 | Open |
| 10 | `Fist.Light` L12 errors if owner left; L70/L317/L628 use `Torso` (R6 only) | P1 | Open |
| 11 | Block F-hold loop (client L164) can desync on death; Light checks `CanAttack` only for Stunned after its waits (L625) | P1 | Open |
| 12 | Air-counter ray (`Fist.Light` L114) ignores `workspace.Alive`; deprecated `FindPartOnRay` | P1 | Open |
| 13 | Dead code (Kakashi Copy, SelfDamage, OldFist, Combat V1, Carry.ScriptOLD, TagHumanoidBACKUP/Npc) may still run | P1 | Open |
| 14 | 68 duplicated weapon scripts (~1.2 MB); status ticks in DamageService not cancelled on death; `_G.HitBy` unbounded (L10) | P2 | Open |
| 15 | State machine as magic-named folders; client and server gating drift apart | P2 | Open |

## Overhaul: questions for the owner
- Should all weapons share one config-driven combat script (damage, stun, range, anims per weapon)?
- Which special weapons (Puppet, Crow Puppet, Taekwondo, Scythe2) must keep their own behaviour?
- Should squadmates be protected from friendly fire by default? (See [[squads-and-social]].)
- Is anti-knockback cheating acceptable, or should dash/sprint/knockback become server-controlled?
- Can dead copies (OldFist, Combat V1, etc.) be deleted?

## Not reviewed yet
Weapon copies (compared by size only, not diffed), most of DamageService (grep-skimmed), Loot and Carry scripts, whether `Hunting` is client-writable (Grip L181), and the Input Dash/Sprint remotes.

## Related
[[jutsu]] · [[death-and-lives]] · [[squads-and-social]] · [[admin-and-security]]

See also: review [[reviews/combat-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
