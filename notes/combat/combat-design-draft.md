---
date: 2026-12-20
tags: [overhaul, design, combat]
status: draft
updated: 2026-12-20
---
# Combat design: posture (DRAFT, not approved)

The owner's decisions, 2026-12-20. **Nothing in the game has changed yet.** Numbers marked *(proposed)* are starting values to tune in playtests.

## Goal
Replace the current 5-hit stun combat with **posture combat**. Fights are won by pressure, blocking, parrying and reading the opponent, not air combos. **No new animations.** Everything reuses what's in `ReplicatedStorage.DefaultAnims` and the weapons' own sets.

## Removed
- **Air combos, air counter and knock-ups** (`Fist.Light` air-counter and air-combo branches, and the `Air0-4`, `Aircounter` and `<Weapon>Air0-4` uses). Not well received by players.

## Posture
- Every player has a posture meter (*proposed* 100).
- **What fills it: only blocking and getting parried.**
  - Hits you block. A blocked heavy (M2) fills much more than a blocked M1.
  - Being pushed while blocking (large).
  - Getting your attack parried (big chunk).
  - **Clean hits you take do not touch posture**, only HP.
- **Recovery:** regen starts ~1.5 s *(proposed)* after you last blocked or got parried. It's slower while holding block and faster at high HP.
- **Break (meter full) = stagger only:**
  - The guard breaks and the player plays `Blockbreak`.
  - Short stun, ~1.2 s *(proposed)*. No bonus damage and no knock.
  - Posture resets to empty afterwards.

## Attacks and defence
| Input | Behaviour |
|---|---|
| M1 | **Keeps the 5-hit string** (Hit0-4 / weapon X0-4 animations). **The 5th-hit knockback stays** when a full combo lands: it sends the target away so nobody can be M1'd forever. A **blocked** 5th hit does no knockback; it does extra posture damage instead. |
| M2 | **Unparryable heavy.** Slower wind-up, big posture damage on block, normal HP damage on hit. It can't be parried: dodge it or take the posture. A short wind-up cue on the attacker (*proposed*: existing Heavy0-4 animation plus a brief flash) so it can be read. |
| F (hold) | **One button for both.** The **first 0.2 s after pressing F is the parry window**; after that, the same hold is a normal block. Parry: the attacker takes a big posture chunk and a brief stagger (existing `Recoil` / `KatanaCounter`-style animations). Block: stops HP damage but takes posture. Parry doesn't work on M2 (a heavy landing in the window is just blocked). To stop F-spamming, re-pressing F within ~0.5 s *(proposed)* of letting go after a **missed** parry gives a block with no parry window. A successful parry re-arms straight away (see Jutsu). |
| E | **Push breaks block.** A blocking target takes heavy posture damage and is pushed back. |
| R | **Sub keeps i-frames** and its 6 s cooldown, as now. It is the answer to unparryable heavies. |

Unchanged: the existing knocked system (Executable), grip, carry and loot.

**Friendly fire:** on, at **50% damage** between squadmates. Posture from blocking a squadmate is halved too *(proposed)*.

**Deepwoken-style parry (owner, 2026-12-20):**
- A missed parry starts the parry cooldown (the 0.5 s lockout); a successful parry re-arms right away.
- **Block and parry only work from the front** (*proposed* ~120° cone in front of the defender). Hits from behind or the sides go through as clean hits.
- **On a successful parry** the attacker's swing is cancelled and they recoil for a short ~0.4 s *(proposed)*. That gives the parrier a free counter hit, on top of the posture damage.
- No feints, and no slowdown while blocking.

**Parry feedback (owner, 2026-12-20):** a successful parry must look and sound clearly different from a block: its own VFX, a different animation (existing counter/recoil animations) and its own sound.

## Jutsu (multi-hit included)
- **Blockable per jutsu:** each jutsu has a flag in its stats. Big ultimates can be marked unblockable, so they must be dodged with Sub.
- **Blocking a jutsu** costs a little posture per hit, **capped per cast** (*proposed*: one cast can add at most 40% of the bar). A single barrage can't break a guard on its own.
- **Parrying is per hit:** every hit of a multi-hit jutsu is its own parry check.
  - The anti-spam rule only applies after a **missed** parry (pressing F with no hit landing in the window).
  - A **successful** parry lets you parry again straight away: release F and press it again for the next hit.
  - So a player who presses F in rhythm with each hit can parry the whole barrage. Mistimed presses fall back to a normal (capped) block.
  - The caster's posture from being parried is also capped per cast (*proposed*: 50% of the bar), so parrying one barrage perfectly can't instantly break the caster.
- **Melee works the same way:** a successful parry also re-arms instantly, so all 5 hits of an M1 string can be parried in rhythm.

## Weapons
- **One shared, config-driven combat system** replaces the ~68 copy-pasted weapon scripts (also roadmap Phase 2).
- **Stats per weapon:** damage, posture damage (M1 / 5th hit / M2), swing speed, range/hitbox, parry window, block posture multiplier.
- Each weapon keeps its own animations.
- Weapons get a real M2. Today M2 with a weapon falls back to the fist heavy.

## Posture bar UI
- **Only you see your own bar.** Opponents read the fight.
- **Placement:** like the owner's rhythm GUI reference (`rhythmgui.rbxm`): a `BillboardGui` on the HumanoidRootPart, `AlwaysOnTop`, with a vertical bar beside the character (frame on the right half, clipped fill bar inside).
- **Style:** the same art as Kurai's health bar (`StarterGui.Main.TOGHud`, TOG art), with an **orange** fill.
- Shows only to the local player (created on the client, never replicated to others).

## How it would be built (later, after approval)
1. Server: a posture value per character, as an attribute on the character so the client can read its own. The server alone changes it.
2. Server: a new `CombatCore` module with the hit, block, parry and posture rules and a weapon stats table. The existing Light/Block remotes and CombatGuard stay as the entry points.
3. Move weapons over to the stats table in batches, then delete the old copies.
4. Client: the posture bar. F stays one hold input; the server times the parry window from the block start.
5. Playtest with two players. Tune the *(proposed)* numbers.

## NPCs and bosses
- NPCs and bosses use posture with the same rules. Bosses get a bigger bar and faster regen *(proposed)*. Breaking a boss's posture is a stagger window.

## Special weapons
- Puppet, Crow Puppet, Taekwondo and Scythe2 get a stats entry like every other weapon (damage, posture, speed, range, parry window), **and keep their unique moves** on top.

## Open questions for the owner
- None left for the first version. Numbers marked *(proposed)* get tuned in playtests.
