---
tags: [testing, guide]
updated: 2026-12-20
---
# Test guide: everything in the closed test build

Tick boxes as you go. 👥 = needs a second player. If something breaks: **F9** → screenshot the red lines, and write *what you pressed → what happened → what you expected*.

## Chat commands (test build)
- `/infinite` – toggle infinite health + chakra (ON by default; turn OFF to test PvP damage). Cooldowns are NOT affected.
- `/nocd` – toggle no cooldowns (OFF by default).
- `/class <Name> [Subclass]` – switch class (case-insensitive: Taijutsu, Kenjutsu, Ninjutsu, Genjutsu, Medical, Fuinjutsu), e.g. `/class kenjutsu HeavyBlade`.
- `/classes` – list classes and subclasses. Replies show in your F9 client console.
- Everyone also gets all 5 elements, any jutsu form, and up to 8 modifiers per build/jutsu.

## Owner console commands (F9 → Server tab → command line)
Replace `NAME` with the player's username.
- **Max all class stats:**
  `local d=game.ServerStorage.PlayerData.NAME for _,n in {"HealthStat","ChakraStat","Strength","Dexterity","NinjutsuStat","HandsignSpeed"} do d[n].Value=100 end`
  (set `=0` to reset; set one stat by name to test it alone). Health/Chakra changes apply on the next respawn.
- **See everyone's effects** (for "stuck" bugs):
  `for _,p in game.Players:GetPlayers() do local e=p.Character and p.Character:FindFirstChild("Effects") local t={} if e then for _,c in e:GetChildren() do table.insert(t,c.Name) end end print(p.Name,"|",table.concat(t,", ")) end`
- **Health check:** `for _,p in game.Players:GetPlayers() do local h=p.Character and p.Character:FindFirstChildOfClass("Humanoid") if h then print(p.Name,h.Health,h.MaxHealth,h.WalkSpeed) end end`

---

## 1. Joining and spawning
- [ ] Press Play: the screen stays black until you're standing on ground (no void flash).
- [ ] F9 shows `[KuraiTest] auto-grant <id> -> true true 22` and a line *"You understand something new…"* appears.
- [ ] **Rejoin where you left:** walk somewhere far from your village, wait ~5 s, leave, rejoin → you spawn there.
- [ ] Die, respawn → village spawn.
- [ ] **Combat log:** get IN COMBAT, leave, rejoin → village spawn, half Ryo, −100 XP, most items gone.

## 2. Elements (Chakra Paper)
- [ ] Before any paper: every jutsu sign gives a red shake (`wrong`).
- [ ] Buy **Chakra Paper** at your village shop, use it → the paper burns (Fire), gets wet (Water), crumbles (Earth), tears (Wind) or sparks (Lightning).
- [ ] That element's jutsu now work; others still refused.
- [ ] 2nd paper → second element. 3rd paper → repeats one of the two.

## 3. Training screen (K) — building G/V/C moves
- [ ] **K** opens it anywhere (test build). Not in combat (refuses / closes when combat starts).
- [ ] Pick 1 Action + Modifiers per slot → **Practise**. Clashing combo (Strike + Heavy + Quick) → greyed, *"Those do not fit together."*
- [ ] **Set aside** clears a slot. Close with K / Esc / **Rise**. Mouse is free (also with shift lock).
- Suggested: **G** Launch · **V** Strike + Heavy · **C** Charge + Crush.

## 4. Taijutsu moves (empty hands)
**Z** = handsign mode, then **G / V / C**. Cooldown tile appears bottom-left.
- [ ] Every Action once: Strike, Kick, Charge, Launch, Sweep, Grab, Counter, Air Strike, Quake, Blink, Anchor.
- [ ] Every Modifier once: Heavy, Quick, Rising, Diving, Spin, Flurry, Chakra Burst, Wall-splat (into a wall), Crush, Afterimage, Absorb.
- [ ] **Check each animation looks right** (picked blind; couldn't be seen in Studio).
- [ ] Out of chakra → *"Not enough chakra"*; on cooldown → *"Not ready yet"*.
- [ ] **Air combo:** Launch an enemy, spam M1 (~2 s window — too short?).
- [ ] Air Strike / Diving in the air; on the ground Air Strike refunds chakra.
- [ ] **Afterimage:** decoy appears; hitting it pops it, **no red `HitBy` errors** in F9 (fixed).
- [ ] **Dash-cancel:** after the 3rd unarmed M1 press Q.
- [ ] 👥 Counter (get hit during it), air counter, Crush vs someone parrying, Grab, Anchor pull.
- [ ] 👥 Afterwards check nobody keeps floating (`ForceAir` left over was seen once).

## 5. Jutsu (handsigns)
**Z**, then signs **1–6** (61–66 = 6 then 1–6), then **M1** fires at the mouse. Order: **Nature → Form → (Modifier)**.

| Key | Nature | Form | Modifier |
|---|---|---|---|
| 1 | Fire | Ball | Large |
| 2 | Wind | Stream | Fast |
| 3 | Lightning | Wave* | Multiple |
| 4 | Earth | Spear* | Homing |
| 5 | Water | Wall | Charged (hold M1) |
| 61–65 | | Dome*, Clone*, Armour*, Barrage*, Trap* | Lingering, Delayed, Piercing, Explosive, Split |

\* Ninjutsu class only. Taijutsu: Ball / Stream / Wall, 1 modifier. **`/class Ninjutsu`** in chat = all forms + 2 modifiers + free first sign; **`/class Taijutsu`** to switch back.

- [ ] Flick `Z 1 M1` · Fireball `Z 1 1 M1` · Big fireball `Z 1 1 1 M1` · Stream `Z 1 2 M1`.
- [ ] Each of your elements with Ball: burn (Fire), longer range (Wind), stun (Lightning), stagger (Earth), knockback + slow (Water).
- [ ] Wrong sign → red shake, resets free. Same jutsu twice fast → *"Not ready yet"*. Hit while signing → mode drops.
- [ ] Outside Z mode, keys 1–6 use the hotbar normally.
- [ ] **Walls (new look):** `Z <element> 5 M1`. Rock-like segments burst out of the ground with debris and sound, then crumble into chunks after ~10 s. Earth = ground-coloured, Water = blue glass, Fire = lava + flames, Lightning = glowing blue, Wind = shimmer. Walls block projectiles; hit one with an advantaged element → it breaks faster.
- [ ] 👥 Jutsu clashes (Water beats Fire, etc.).
- [ ] Ninjutsu forms (after `/class Ninjutsu`): Wave, Spear, Dome (6 1), Clone, Armour, Barrage, Trap.

## 5b. Other classes (new, unpublished until your next publish)
`/class Kenjutsu` · `/class Ninjutsu` · `/class Genjutsu` · `/class Medical` · `/class Fuinjutsu` (`/class Taijutsu` to go back). Build moves on **K**, use with **Z → G/V/C**. Each class's moves + test list: `notes/classes/plans/plan-kit-<class>.md`.
**How to test one class:** `/class <name>` → press **K** → put an Action (+ modifiers) on G, V and C → **Practise** → close → **Z** then **G / V / C**. Swap the build on K to cover every action and modifier. Turn `/infinite` off on the target player for damage tests; `/nocd` to chain casts quickly. Watch for: wrong animation, floaty/stuck movement after a move, effects that never clear (use the effects console command above).

**Kenjutsu** (equip the Katana)
- [ ] Draw Cut + Quick hits; unarmed Draw Cut fizzles and gives half the chakra back.
- [ ] 👥 Thrust + Guard Break into a block: big posture hit. Cleave goes through a block.
- [ ] 👥 Spin Slash + Wide + Bleed on 2 players: both hit, bleed ticks ~4 s.
- [ ] 👥 Draw Cut + Feint into a block cancels; Draw Cut + Double hits twice.
- [ ] 👥 Wire Trap binds a walking player once; Volley throws 5 kunai (6 with Tool Master).
- [ ] 👥 Riposte / Disarm against someone attacking you.

**Ninjutsu**
- [ ] Body Flicker toward a wall stops in front of it, smoke at both ends; + Heavy ~35 studs, + Quick ~20.
- [ ] 👥 Chakra Pulse + Wide pushes 2 players out; + Infused with Fire burns them.
- [ ] 👥 Chakra Shield soaks hits (~80) and **blocks a jutsu while you move**.

**Medical** (👥 2 players in one squad + 1 enemy)
- [ ] Mystic Palm on a hurt squadmate heals over 2 s; on an enemy it heals you instead. Never above max HP.
- [ ] Mystic Palm + Area + Lingering heals you + squadmate over 5 s.
- [ ] Chakra Scalpel + Quick + Numbing into a block: chip damage, target slowed.
- [ ] Chakra Transfer: you −60 chakra, squadmate +60.
- [ ] Poison Mist + Toxic Scalpel: poison ticks, max 3 stacks; Purify clears it (ticks stop).
- [ ] Revive a knocked squadmate.

**Genjutsu** (👥 2 players)
- [ ] Glare while facing them: blur + reversed WASD 2 s; from behind: nothing (chakra spent).
- [ ] Blackout + Lingering: 6 s dark; hitting them ends it early.
- [ ] Hallucination then Bind: frozen 2 s; 3 presses of **X** break it; Bind without a light genjutsu fails.
- [ ] Torment + Deep needs 5 X presses; Drain heals you; no freeze over 2.5 s.
- [ ] Re-casting right after a break is blocked for 3 s.

**Fuinjutsu**
- [ ] Seal Tag on a wall, walk into it: explodes once; 6th tag removes the 1st.
- [ ] Seal Tag + Hidden + Delayed: invisible, explodes after 2 s.
- [ ] 👥 Binding Seal + Chain + Area: two players rooted ≤2.5 s but can still attack.
- [ ] 👥 Chakra Seal: their Z → G/V/C and jutsu fail ~3 s; Release frees them.
- [ ] 👥 Barrier dome vs a jutsu: blocked / Reflect sends it back / Absorb then Release fires it.
- [ ] Die as the caster: all your tags, wards and barrier disappear.

**Subclasses:** repeat a few moves per subclass (`/classes` lists them; `/class kenjutsu HeavyBlade`) and check the passive (e.g. Heavy Blade finisher breaks guard, Blade Dancer faster after a parry).
- [ ] **M** opens the player menu, Esc closes it, the old skill tree no longer opens.

## 6. Handsign speed & stats
- [ ] At **HandsignSpeed 0**: about academy speed (0.35 s per sign).
- [ ] Set **HandsignSpeed 100** (console above), re-enter Z: signs go almost instantly (0.05 s). Try 50 (≈0.18 s).
- [ ] Changing the stat while in Z mode applies from the next sign.
- [ ] **Strength** 0 vs 100: Taijutsu move damage changes (Swift Fist subclass uses Dexterity).
- [ ] **NinjutsuStat** 0 vs 100: jutsu damage / cost change.
- [ ] **HealthStat / ChakraStat** 100, respawn: max HP / chakra higher.
- Rank caps are switched off for the test build, so any value 0–100 works.

## 7. Combat patch (Fists, Katana, Black Rod, Executioner's Blade)
**M1** light · **M2** heavy · **E** push · **F** block (tap as a hit lands = parry).
- [ ] Posture bar fills when blocking; a full blocked string from 0 leaves you ~95/100.
- [ ] Push (E) into a block: whoosh, heavy-hit sound, smoke/spark burst.
- [ ] 👥 While being comboed, F is **parry-only**: timed F stops the combo; mistimed drops guard, 0.5 s lockout.
- [ ] Combos stun ~0.15 s longer than before — feel right?
- [ ] No animation overlaps / frozen poses (special blocks after a stunning hit = known gap).
- [ ] Tree jumping disabled while IN COMBAT.

## 8. Other fixes
- [ ] **Sprint with admin `:god`** now works (was freezing on double-tap W).
- [ ] **IN COMBAT tag** on the HUD: black text, red fill drains with the timer, refills when hit.
- [ ] **Katana:** one sheath; equip shows the blade, unequip puts it back; same after respawning.
- [ ] **Campfire rest:** E at a campfire → sitting animation only, no ragdoll; moving/jumping/hit ends it.
- [ ] **Clothing:** village outfits (Whirlpool red/white); old characters remapped once.
- [ ] 👥 **Squad ping:** in a squad hold Y (icons cycle), release → squadmate sees marker + sound; cursor returns to normal.
- [ ] **Admin SAFE SHUTDOWN** (F2 → Server tab): 15 s countdown, everyone kicked with data saved. **Do this last.**

---
> Before opening to the public: remove every `TESTING` code block/line and set `ReplicatedStorage.KuraiFlags.TestGrantOpen` to false (see [[HANDOFF]]).
