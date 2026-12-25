---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Combat review (read-only; sampled, not exhaustive)

> System page: [[systems/combat]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]
Sampled: StarterPack.Combat V2 (client), Combat V2.{Light,Heavy,Block,Sub,Push} server scripts, CombatFunctions.Fist.{Light,Block,Sub}, DamageService (~1500 lines, grep-skimmed), Shared.CanAttack, Grip.Grip.Script. Weapon copies were compared by size only, not diffed.

## 1. How it works today
- Client `StarterPack.Combat V2` (LocalScript): M1 -> `Light:FireServer()`, M2 -> `Heavy` (swapped if `mixKeys`), F hold -> `Block(true/false)`, R -> `Sub`, E -> `Push`. Remotes come from the held tool's `Wep` folder, else from the script itself (L30-48, 50-64, 105-119, 149-170, 175-211).
- Server per-remote stub, e.g. `StarterPack.Combat V2.Light.Script:3-6`, calls `ServerScriptService.Services.CombatFunctions.<Weapon>.Light(player)`.
- There are about 68 weapon folders in CombatFunctions, each with Light and Block, some with Heavy and Sub. `Light` is 14-20 KB and almost identical across copies (Katana 19150, Kunai 16860, Fist 20614 chars). `Block` is about 1.5 KB, or 3.6 KB for fist styles. `AirComboVel.Script` is the same 347 chars in every folder. OldFist is a byte-identical duplicate of Fist.
- Fist.Light (path `...CombatFunctions.Fist.Light`):
  - L26 `shared.CanAttack` gate. It blocks on effect folders named Attacking/Block/Stunned/Ragdolled/Executable/Carryingg/Hydrification/NoAttack (`ReplicatedStorage.Shared.CanAttack`).
  - L50-194 air counter. L203-498 air combo. L504-758 ground combo.
  - A ground swing runs: `Attacking`/`Speed`/`Jump` Debris tags (L569-621), `wait(0.2)`, then a Heartbeat hitbox connection for 0.2s (L637-758). The hitbox is `AttackService.HitBox(char, cf*(0,0,-3), 3.25)`, with a per-swing `TaggedChars` table.
  - Hit 5 of the combo is the finisher with Fling and 85 knockback (L670-676). `hit.Value` resets after 1s.
  - Each hit calls `DamageService.damage(character, victim, packet)` (L726).
- Block (`Fist.Block`): creates `Block`, `Speed -8` and `Jump` effect values on the server (L14-46). `Block=false` removes any child that has a "Block" subfolder (L97-101).
- Sub (`Fist.Sub:5-57`): adds `Sub` (0.5s), `SubCD` (6s), `Dodge` (0.25s) and `JutsuDodge` (0.5s). DamageService then turns Dodge into `iFrame` (DamageService ~L542-592).
- DamageService (`ServerScriptService.Services.DamageService`, `module.damage` L21): reads the packet, checks iFrame/SuperArmor/Block/Dodge/JIFrame in order, then applies damage with `hum.Health = clamp(...)` (L211). Block handling is L960-1011. Lifesteal-style `Health +=` is at L1039-1043 and L1094.
- Grip (`StarterPack.Grip.Grip.Script:117`): on the server, finds a Ragdolled+Executable character within 6 studs, seats it, plays the grip animation, and `BreakJoints` on the victim when the animation stops (L389-406).
- Loot and Carry are separate tool scripts (Grip.Loot.Script:9, Grip.Carry.Script:10), not read in detail.

## 2. Bugs
1. **Early `return` inside Heartbeat loops aborts the whole target scan.** Fist.Light L109, L110, L117, L342, and the same pattern in every copy. One airborne enemy that is already KnockedUp, or is below the attacker, stops hits on all other targets for that frame. In the air combo, a non-KnockedUp enemy in range makes the loop return, so the combo whiffs even if a valid target is next in the list.
2. **Operator precedence.** Fist.Light L27: `(not puppetMaster and Freefall or Jumping) or ForceAir`. The Jumping state sets `inAir` even for a puppet user, so the grounded combo is skipped when the user is only jumping. Parenthesise it.
3. **Precedence in Grip.** Grip.Script L209: `Rinnegan or Rinnegan and not Tool`. The "no tool" check only applies to the right eye. L219: `Katana or Samurai Katana and IsA(Tool) or Black Rod or Ice Sword and IsA(Tool)`. The IsA checks only bind to some branches.
4. **Dangling `Ray`/`FindPartOnRay`.** These are deprecated. The air-counter ray at L114 ignores `workspace.Alive` and only passes `character`, so the hit part can be another player or NPC. If it hits none, the attack silently returns.
5. **Orphaned state on early return or error.** Grip creates Seat, Stunned, Speed, Jump and Gripping, then relies on `ExeAnimation.Stopped`, three Changed/ChildAdded connections and Debris. If the animation never fires `Stopped` (character removed, animation fails to load, `v.Humanoid:WaitForChild("Animator")` times out), the attacker stays Stunned with Speed -999999999999.
6. **Grip L180** indexes `v.Effects` and `v.HumanoidRootPart` for every child of Alive. A child with no Effects (a dummy or puppet model) throws an error, and the whole grip fails for everyone.
7. **Sub cooldown is checked in two places with different lists.** The client (L182) also checks NoSub, ChinoikeGenjutsu and SharinganGenjutsu. The server (`Fist.Sub:19`) does not. Those genjutsu states can be bypassed with a modified client. This is also a trust issue.
8. **Block is held by a `repeat wait() until not IsKeyDown(F)` loop** (client L164). When the character dies or the tool is removed, the loop and `blocking` state can desync. `blockCD = true` is never reset until the key is released.
9. **`Light` waits (`wait(0.2)`, `wait(0.1)`) inside the OnServerEvent handler.** `CanAttack` is re-read afterwards for Stunned only (L625). A stun that lands during the wait is honoured, but Block/Ragdolled applied in the window are not.
10. **`Players[character.Owner.Value]`** (Fist.Light L12) throws if the owner left. It should use FindFirstChild.
11. **`character.Torso` is used in the swing sound (L70, L317, L628).** R15 rigs have no Torso, so this errors for any non-R6 rig.
12. **Dead code**: `Kakashi Copy`, `SelfDamage`, `OldFist`, `Combat V1`, `Carry.ScriptOLD`, `TagHumanoidBACKUP`/`TagHumanoidNpc`. These may still run.

## 3. Exploits / trust
- **Webhook URL hardcoded in plain text** (Grip.Script L479 and L561, `webhook.lewisakura.moe/...`). Server scripts are not visible to clients, but the URL is in any shared place file or version history. Rotate it and move it to a secrets or config store.
- **No server-side rate limit or distance/target validation** on Light/Heavy/Block/Sub/Push remotes. The only gating is the effect tags (`Attacking`, `Stunned`, ...), which are server-owned. This is acceptable, but:
  - Block(true/false) can be spammed. Each call loads an animation and creates 3 Instances plus 3 folders.
  - Push, Grip, Carry and Loot have no visible cooldown or range checks on the server, apart from the 6-stud check in Grip.
  - A spoofed `Push` fired in a loop is a cheap server cost.
- **Grip trusts the client to initiate it, but the server picks the victim** (nearest Executable within 6). That is fine. However L181 `Hunting.Value == v and string.find(stats.Title.Value,"kage")` can be bypassed by client-owned values if `Hunting` is a client-writable instance. This was not checked.
- **Remote name lookup uses the held tool's `Wep` folder, which the client can read and fire.** A cheater can fire any weapon's remote on any tool they hold. Server scripts should verify that the equipped tool matches the weapon module they run (`Light.Script` for Katana runs the Katana module regardless of what is actually equipped, if the tool's remote is reachable).
- **`mixKeys`, `FreezeInput` and `Honey Dipper` checks are client-only.** The server still checks via `CanAttack`, so impact is low.
- **The R-key Sub effects are client-initiated with only a 6s server cooldown.** That is acceptable. The client-side animation and FOV are purely visual.
- Knockback `BodyVelocity` is created by the server and parented to the target. If the target is a player, the client has network ownership and can simply delete it, so knockback can be ignored by exploiters. Anti-knockback is unfixable without server-authoritative movement.
- Damage is computed server-side from packets. Clients do not send damage. The hitbox is server-side, based on server positions. This is the good part.

## 4. Performance
- About 68 near-copy Light modules at about 15 KB each and 68 Block modules, plus Heavy/Sub copies: roughly 1.2 MB of duplicated source. Every balance or bug fix must be made 68 times.
- Every swing connects a Heartbeat handler that iterates all of `workspace.Alive` (and does `FindFirstChild` and `.Magnitude` calls on each) for 0.1-0.2s. The ground path calls `AttackService.HitBox` each frame, which probably does overlap queries each frame.
- `wait()`, `spawn()` and `delay()` are used everywhere (deprecated, throttled). Dozens of `spawn(function() wait(...) ...)` per swing are used for cleanup and `TrueBlock`.
- `game.Debris:AddItem` is used for all timing flags. It is cheap, but `_G.AddItem` is a second path, and the two are not guaranteed to behave the same.
- Each swing creates 4-8 Instances under Effects. These replicate to all clients, which drives network traffic.
- `DamageService` is a ~1500-line function with many `wait(...)` and `repeat wait(0.1)` loops for burn/bleed/etc. These loops hold a thread for several seconds per hit and are probably not cancelled when the victim dies.
- `_G.HitBy` is global and unbounded (DamageService L10), which is a possible slow memory growth if it is not cleaned.
- Two nearly identical Input.Dash/Sprint remotes also exist. These are not combat but share the same trust pattern.

## 5. Design weaknesses and recommendations
Weaknesses:
- State machine encoded as magic-named Folder/BoolValue children in `character.Effects` (Attacking, Stunned, KnockedUp, NoAir, SubCD...). Every system reads and writes them with ad-hoc FindFirstChild checks, so ordering bugs (items 1, 9) are easy.
- The combat modules are copy-paste per weapon, with differences hidden inside 15 KB blobs.
- Client and server both implement the same gating rules (CanAttack, Sub blacklist), so they drift (item 7).
- Packet fields are untyped and unvalidated (`damage = 5`, `stun`, `speedset`...).

Quick wins (hours):
1. Rotate the webhook URL (Grip L479/L561) and move it out of source.
2. Add a per-player server cooldown table (os.clock) on Light/Heavy/Block/Push/Sub/Grip/Loot/Carry.
3. Change the Heartbeat `return` to `continue` (L109, L110, L117, L342 and all copies). This can be a find/replace across weapons.
4. Fix operator precedence (Fist.Light L27, Grip L209/L219). Use FindFirstChild for Owner (L12).
5. Make Sub server check match the client list. Add a `character.Humanoid.Health > 0` check at the top of every remote handler.
6. Delete or disable dead copies (OldFist, Kakashi Copy, Combat V1, BACKUP/Npc TagHumanoid, ScriptOLD) after confirming nothing requires them.
7. Replace `wait/spawn/delay` with `task.wait/spawn/delay` mechanically.

Medium (days):
8. Collapse the 68 Light modules into one `WeaponCombat` module with a config table per weapon (damage, stun, range, anim names, swing sound, knockback, finisher type). Keep special weapons (Puppet, Crow Puppet, Taekwondo, Scythe2) as overrides. Diff the copies first to find the real differences.
9. Do the same for Block (1.5 KB x 68; fist styles 3.6 KB).
10. Replace per-swing Heartbeat scans with a single `workspace:GetPartBoundsInBox` / OverlapParams query per frame over only characters, or one shared hitbox scheduler for all active swings.
11. Break `DamageService.damage` into pipeline steps (validate -> iframes -> block/parry -> apply -> status effects) and make status ticks cancellable on death.

Big projects:
12. Server-authoritative state machine (single Attributes-based or table-based state per character) replacing Effects folders, with typed packets.
13. Move cheater-sensitive movement (dash, sprint, knockback) to server authority, or add sanity checks on position deltas.
