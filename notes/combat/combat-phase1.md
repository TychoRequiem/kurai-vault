---
tags: [combat]
date: 2026-12-20
---
# Posture combat, phase 1 (CombatCore)

**Built in Studio on 2026-12-20 and tested in solo playtests. Not published.** Spec: `notes/combat/combat-design-draft.md`, including the section "Deepwoken-style parry". Every edit is marked `-- KuraiCombat 2026-12-20`. Replaced code is kept in `ServerStorage.KuraiCombatOld`.

## Architecture

```
client F press/release ──► Combat V2.Block remote ──► CombatGuard ──► CombatFunctions.<W>.Block ──► Moves.block
client M1 / M2 / E      ──► Light / Heavy / Push   ──► CombatGuard ──► thin module ──► Moves.light / heavy / push
Moves.* hitbox ──► DamageService.damage(attacker, victim, packet)
DamageService ──► CombatCore.onHit(...)  (one pcall hook before the block section)
      returns: clean | blocked (+posture) | parried | behind | dropKnockback | breakGuard
CombatCore ──► character attributes Posture / PostureMax / PostureBroken ──► KuraiPostureBar (local player only)
CombatCore.parryFeedback ──► ReplicatedStorage.KuraiCombatFX.Event:FireAllClients("Parry", ...) ──► KuraiCombatFXClient
```

| Instance | What it does |
|---|---|
| `ServerScriptService.Services.CombatCore` | Server-owned posture state for each character, published as attributes. Handles block and parry tracking (it watches `Effects.Block`), the guard cone, posture break, regen, per-cast caps, friendly fire, `applyPush` and the parry feedback. It does not require DamageService, so there is no circular require. |
| `CombatCore.Config` | All tuning numbers, one per line with comments. Includes guardConeDegrees 120, parryLockout 0.5, parryStagger 0.4, breakStun 1.2, blockSlowdown false, the boss settings and the jutsu caps. Per-jutsu overrides go in `jutsuOverrides[nametag or projectilename]` with the fields blockable, parryable, posturePerHit, blockCapFrac and parriedPosture. |
| `CombatCore.WeaponStats` | Per-weapon table: `Default`, `Fist`, `Katana`, `Black Rod`, `Executioner's Blade`, plus the aliases Mercury Rod → Black Rod and Shibuki → Executioner's Blade. `resolve(character, module)` takes the held tool's entry first, then the module's entry, then Fist. Hooks: `preSwing`, `onSwing`, `hitbox`, `packet`. |
| `CombatCore.Moves` | `light`, `heavy`, `block` and `push`, shared by every migrated weapon. All of them take `playerOrCharacter`, so NPC AIs, clones and puppets still work. |
| `CombatCore.Sounds` | Swing sounds (existing ids). |
| `CombatFunctions.{Fist, Katana, Black Rod, Executioner's Blade}.{Light, Heavy, Block}` | Thin modules that call Moves. The old scripts are in `ServerStorage.KuraiCombatOld.<name>`. `Fist.Sub` is unchanged. |
| `DamageService` | L8 requires CombatCore. One hook sits before `local byak`: it applies the friendly-fire multiplier, can override blockable, can set `behind` for hits outside the cone, and can return early on a parry. After the trueblock section, a hit that fills the bar calls `breakPosture`. |
| `StarterPack.Combat V2` (client) | F sends Block(true) on press and Block(false) on release or death. The old `repeat wait()` poll is gone. |
| `StarterPack.Combat V2.Push.Script` | Now calls `Moves.push` (push breaks block). |
| `StarterPlayer.StarterCharacterScripts.KuraiPostureBar` | Vertical BillboardGui on the HumanoidRootPart, AlwaysOnTop, created in PlayerGui so only its owner sees it. Uses the TOG HungerBack bar style with an orange fill (255,136,28), which turns red when broken. It shows while posture > 0, while blocking or while broken, and hides 1 s after posture reaches 0. |
| `ReplicatedStorage.KuraiCombatFX` + `StarterPlayerScripts.KuraiCombatFXClient` | Parry VFX and sound on the client, culled beyond 250 studs. |

### Rules as built
- **Posture only changes from block, parry and push.** Clean hits never change it.
  - Blocked M1: the weapon's `posture.m1` (Fist 8).
  - Blocked 5th hit: `posture.finisher` (Fist 20), and the knockback is dropped.
  - Blocked M2: `posture.heavy` (Fist 30).
  - Push against a block: 35, plus a shove.
- **Parry window:** the first `parryWindow` seconds (0.2) of each F press.
  - A press with no hit inside the window counts as a missed parry: 0.5 s of no-parry lockout. A hold during the lockout still blocks.
  - A successful parry re-arms immediately.
- **Successful melee parry:**
  - The defender takes no damage and plays the counter animation.
  - The attacker takes `posture.parried` (Fist 25), their swing animation is cancelled, and they get Stunned plus Recoil for 0.4 s. This is the free counter.
  - M1 while holding F drops the guard and swings, so the counter comes out at once.
- **M2** (`parryable=false`) can't be parried. Inside the window it is treated as a normal block.
- **Guard cone:** 120° in front of the defender's HumanoidRootPart. Hits from the side or back land clean even while blocking (block and parry both). There are no feints, and blocking does not slow movement (`blockSlowdown=false` removes Speed values from every weapon's block). Jump stays locked while blocking.
- **Posture break:** the block is removed. GuardBroken, Stunned and the Blockbreak animation and sound play for 1.2 s, then posture resets to 0.
- **Regen:** starts 1.5 s after the last gain. 14/s × (0.5 + hp fraction), × 0.35 while blocking. Bosses regen ×2 and have a 250 bar.
  - Bosses are marked with the `PostureBoss` attribute, or by name pattern ("tails").
- **Jutsu while blocking:**
  - posture = clamp(dmg × 0.6, 2, 10) per hit, capped at 40% of max per cast.
  - Parrying a jutsu: each hit inside the window is parried. The caster takes 8 posture per hit, capped at 50% per cast. There is no stagger.
  - What counts as one cast: `packet.castId`, otherwise nametag/projectilename/element+type, with gaps under 1 s.
- **Friendly fire:** squadmates deal 50% damage and 50% posture.

### Parry feedback (owner requirement)
| | Normal block hit | Successful parry |
|---|---|---|
| Defender animation | weapon Block anim (unchanged) | `KunaiCounter` (Fist), `KatanaCounter` (Katana, Black Rod), `SameCounter` (Executioner's Blade). Action2 priority, 0.45 s |
| Attacker animation | swing continues | swing cancelled, plays `Recoil` |
| Sound | existing BlockSound / SwordBlock | `PARRY1` (rbxassetid://4516507328, from Kenpachi's assets) + `Clash` (135436314) |
| VFX | existing block spark | burst of 6 spark emitters cloned from `ServerStorage.Assets.Kenpachi.Sword.Blade`, a warm PointLight flash, and a 0.2 s white Highlight on the parrier |

All of these assets were already in the game. **Owner to confirm** the anims and sound choices.
- Alternatives found: `ServerStorage.Assets["Stored Assets1"].RootPart` has `Counter` (428635139), `BladeClash`, `ClashStart` and Sparks/Block emitters.

## How to migrate a weapon (step by step)
1. Find the module: open the tool's `Wep.Light.Script` and read which `CombatFunctions.<Module>` it requires. Tool names and module names are not 1:1 (see the special cases below).
2. Read the old `CombatFunctions.<Module>.Light` and `.Block` and note these values:
   - animation prefix (e.g. `Katana` → Katana0..4)
   - `typee` / element
   - damage, stun, speed and speedset per hit
   - hitbox offset and size
   - recover and finisher times
   - the block anim and the Block value ("Sharp"/"Blunt")
   - any special effects
3. Add a WeaponStats entry named after the module. Only list values that differ from `Default`:
   - `anims` (light/heavy/block/parry)
   - `typee`, `blockType`
   - `damage`, `stun`, `posture` (m1/finisher/heavy/parried)
   - `swing`, `hitbox`, `knockback`, `parryWindow`, `blockPostureMult`
   - for M2, pick the X4 or X2 swing at 0.6–0.8 speed
   - add `WeaponStats.aliases["Tool Name"] = "<Module>"` for every tool that routes to it
4. Port special effects into hooks (see `Katana` → FlameAmplification and VacuumBlade):
   - `hooks.onSwing(ctx)` for VFX
   - `hooks.hitbox(ctx, offset, size)` returns a new offset and size
   - `hooks.packet(ctx, packet, victim)` for status effects
5. Move the old `Light` and `Block` ModuleScripts to `ServerStorage.KuraiCombatOld.<Module>` (do not delete them).
6. Create the thin modules `Light`, `Heavy` and `Block` in `CombatFunctions.<Module>`. Copy the Katana ones and change the name string.
7. Test in a solo playtest:
   - Put the tool in the dummy (`ServerStorage.TestDummyMan`, set MaxHealth 500) or in a spawned dummy.
   - Call `require(CombatFunctions.<Module>).Light(dummyA)` against `dummyB` in these cases: clean, blocked, parried (block 0.1 s after the swing starts), from behind while blocking, and M2.
   - Check HP, the `Posture` attribute and the animations. Read the console.

## Tests (solo playtests; both runs stopped)
Server-side calls between two dummies, plus real client input on the player (F hold, M1 clicks, E, R).

| Test | Result |
|---|---|
| 5 clean Fist M1: 4 dmg each, posture stays 0 | PASS |
| Blocked M1 after the window: posture +8, no damage | PASS |
| Parry M1: no damage; attacker +25 posture, swing anim stopped, Recoil, stunned and clear after about 0.4 s; defender KunaiCounter; client got the `Parry` FX event | PASS |
| M2 inside the parry window: blocked (+30), not parried | PASS |
| Re-press within 0.5 s of a missed parry: blocks but can't parry | PASS |
| Re-press right after a successful parry: window re-armed | PASS |
| Hit at 90° to the side while blocking: clean 4 dmg. Hit at 50° off-centre: blocked, +8 | PASS |
| No Speed value while blocking (only the Jump lock) | PASS |
| M1 while holding block: block released, counter hit lands (4) | PASS |
| Push (real E key) against a block: +35 | PASS |
| Blocked hit at 95 posture: break, GuardBroken and Stunned, block removed; reset after 1.3 s | PASS |
| Regen 50 → 31.8 over 1 s after the delay | PASS |
| Katana / Black Rod / Executioner's Blade: M1 6/6/6, M2 9/8/12, blocked M1 posture 9/7/12, correct anims | PASS |
| Unmigrated Kunai (old script): damage 5, blocked → legacy 8 posture, parried → attacker +25 and stunned | PASS |
| Jutsu: 20 blocked hits capped at 40. 5 blocked hits = 0 HP lost, +30. Rhythm parry of 6 hits = caster +48 (cap 50). `blockable=false` override = damage goes through | PASS |
| Real F hold on the player: server Block present, 4 M1 blocked (0 dmg, +32), attributes update on the client, bar fill 0.6 at 60 | PASS |
| Real R (Sub) still works (SubCD set) | PASS |
| Posture bar on screen | **Not verified visually.** The bar exists, is enabled, has the right size (12×160 px) and fills correctly, but the MCP screen capture does not draw BillboardGuis (a plain test billboard did not show either). Check it by eye in the playtest. |
| 5th-hit knockback | Does not move TestDummyMan with either the new or the old code. This was already the case before this work. Check on a real player. |

Console: no errors from the new code.
- One pre-existing bug was found and **left alone**:
  - **Where:** `DamageService` L80, `game.ServerStorage.PlayerData:FindFirstChild(fromPlayer)`.
  - **Problem:** it passes a Player instead of a name. That logs "argument #1 expects a string" on every hit by a player, and it always returns nil.
  - **Effect:** the Orochimaru poison immunity never applies. Damage still goes through.
  - **Fix:** `FindFirstChild(fromPlayer.Name)`, with a `FindFirstChild("Morph")` guard. That fix changes gameplay, so it needs the owner's OK.
- Other console noise: animations 6874304658 and 6874410340 fail to load (permission). These are not ours.

## Deviations from the spec, and why
- **Jutsu parry:** posture damage to the caster only, no stagger. Cancelling a cast mid-jutsu would need changes to each jutsu.
- **Unmigrated weapons:** a heuristic decides what counts as legacy melee (Tai/Sharp element, Blunt/Sharp type, no nametag or projectile). These weapons get 8/20 block posture and 25 parried posture. A weapon that doesn't fit the heuristic is treated as a jutsu.
- **Casts without `castId`:** inferred from the nametag or projectile name with a 1 s gap. Jutsu scripts can later pass `castId`, `posture`, `parryable` and `blockable` in the packet. No jutsu scripts were edited.
- **M1 while blocking** now drops the guard and swings (Deepwoken-style counter). Before, the client sent Light and then Block(false).
- **Jump** stays locked while blocking. Only the movement slowdown was removed.
- **Bar visibility:** the bar hides when posture is 0 and you're not blocking, so it isn't on screen all the time.
- **Fist M2** uses Heavy0–4 following the M1 counter. Weapon M2 uses that weapon's 4th or 2nd swing, slowed down. Weapons without a WeaponStats entry fall back to the Fist heavy stats (as before).
- **Guard cone** uses the attacker's position. For projectiles fired from the side, the cone check uses where the caster is standing, not where the projectile came from.
- **Staff tool** (`ServerStorage.JutsuTools.Staff`) has its own embedded Combat V2 whose remotes are not guarded. It was not touched.

## Playtest list (needs 2 players)
- Friendly fire: squadmates take 50% damage and 50% posture.
- The posture bar is visible only to its owner, never to other players.
- Check the bar by eye: size, position, orange fill, hiding.
- 5th-hit knockback on a real player (the anti-infinite-combo push).
- How the 0.2 s parry window feels with real latency (Config `parryWindow`).
- How the 120° cone feels.
- Parry visuals and sound as seen by the attacker, the parrier and a bystander.
- Parry anim/sound choices: owner to confirm.
- Boss posture: needs a `PostureBoss` attribute on boss models, or more name patterns.
- NPC AIs and puppets on the new Fist: they block, M1 and break.

## Weapons left to migrate
All `CombatFunctions` modules except Fist, Katana, Black Rod and Executioner's Blade. Until they are migrated, they run on their old scripts with the legacy posture rules. Special cases:
- **Puppet, Crow Puppet:** have their own Heavy, Sub and Block. Moves.light already handles `Owner` and PuppetModel.
- **Taekwondo, Strong Fist and the other style modules:** Block is about 3.6 KB with specials. Port those as hooks.
- **Scythe2; Kagune / Kagune2:** duplicate names.
- **Gentle Fist:** several styles route through it.
- **OldFist:** a dead copy. Ignore it.
- **Staff:** embedded remotes (see above).
- **Tool-name routing:**
  - Katana ← Cleaver, Gunbai, Kenpachi's Zanpakuto, Blowgun, Shichiseiken copies
  - Kunai ← Raijin Kunai, Ragnarok
  - Kiba Blades ← Chakra Longswords
  - some copies use `CombatFunctions[script.Parent.Parent.Parent.Name]`
  - Add `WeaponStats.aliases` entries for each.
