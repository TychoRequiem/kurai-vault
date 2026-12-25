---
tags: [classes]
date: 2026-12-20
---
# Slice playtest: Taijutsu + jutsu + UI (2026-12-20)

One Studio playtest (switch on via Studio). Player TychoRequiem. No script edits, no fixes made. Playtest stopped; all values were runtime-only (reset to empty before stop).

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Join, no Kurai errors | PASS | Console has no Kurai*/KuraiClassUI lines, before or after the whole run (only asset-permission / Adonis noise). `PlayerGui.KuraiClassUI` built Sequence, Cooldowns, JutsuCooldowns, Thought, Training(hidden) |
| 2 | No class before DevGrant | PASS | `GetClassInfo` class=nil, 0 parts; Training hidden; sequence container empty (0 visible elements) |
| 3 | DevGrant Taijutsu + Learned | PASS | class=Taijutsu, 22 parts, 22 `Learned` signals; Thought label shows "You understand something new. Quick." (visible, no popup GUI) |
| 4 | Training gate / SetBuild / K | PASS | Away: `KuraiCanTrain` false, SetBuild -> `not at a training place`. Teleported next to a campfire: true. SetBuild G=Tai_Launch, V=Tai_Strike+Tai_Heavy, C=Tai_Charge+Tai_Quick all ok. K opens Training (visible), K closes. Capture taken |
| 5 | Casting G | PASS | Z: `Seq true`, tile visible; G: `Seq true class G` -> `Res true` -> `Seq false`; chakra 250 -> 225; `KuraiCD_G` set, `KuraiCDLen_G`=9; `CD_G` tile in Cooldowns (shows 8.2 s); mode nil after cast |
| 6 | Air | PASS (counter untested) | Launch: dummy NoAir+KnockedUp, me AirCombo+ForceAir. Real `Combat V2.Light` remote x4 within 0.5 s: anims Air0, Air1 played, 3 of 4 hits landed (HP -4 each), air state ended after ~2 s. Air counter not tried |
| 7 | Jutsu | PASS (gap inconclusive) | Real keys Z,1,1 + M1 down/up: Res true, dummy HP -15, `KuraiCD_Jutsu_Fire_Ball` (4 s) + `KuraiCD_Jutsu` (0.4 s) set, bar `CD_Jutsu_Fire_Ball` in JutsuCooldowns. Repeat -> `cooldown` refused. 4,5 via remotes -> `KuraiCD_Jutsu_Earth_Wall`, 14x9x2 wall made (KuraiJutsuFx). 0.4 s gap not shown: next sign was refused `too fast` (sign delay >= 0.35 s) |
| 8 | Interrupt / hotbar | PASS | Added Stunned mid-signing: server mode nil, client `Seq false`. In mode, 1 = sign (no tool equipped); out of mode, 1 equips Katana |
| 9 | Dash-cancel | PARTIAL | Unarmed 5-hit string set `KuraiDashCancelUntil` (+0.77 s ahead around hit 3). Whether Q actually cancels the swing was not tried |
| 10 | HUD capture with cooldown | PASS | G tile "8.2" bottom-left, no overlap with HP/chakra bars, hotbar, Squad, ADMIN button |

## Bugs / findings
- None crash-level. Nothing blocked the test.
- Tuning flag: air state lasts only ~2 s after Launch; a human needs M1 inside that window (tool latency made it hard; used the remote).
- Chakra: 250 start (after the stats change), Launch -25. Chakra ~236 at start of later tests: regen works.
- Sign delay applies to a Taijutsu player's first sign too (`too fast` if pressed within 0.35 s of the previous sign), so Z then 1 immediately may be refused if sign was recent. By design, but the UI shows no text for it.
- Test method limits: I used the `Sign`/`Release` remotes for the repeat, gap, and wall tests because Studio input latency (~1-3 s per call) exceeds the 4 s and 0.4 s timings. M1 for the jutsu and Z/G/1/K came from real key and mouse input.
- RevealedNatures: DevGrant sets `KuraiDevAllNatures`, so the Fire/Earth-only restriction was NOT tested. I wrote `["Fire","Earth"]` to RevealedNatures and reset it to `[]` afterwards (play-session value only).

## Fixes made
None.

## Owner should try by hand
- Launch, then M1 chain with your own timing; Air counter on a real attacker (not tested).
- Counter, Steadfast, Crush vs live parry, Wall-splat on a wall, Strong Fist posture (all untested, per taijutsu note).
- Q dash-cancel after the 3rd unarmed hit (flag set, effect not seen).
- Without DevGrant: a non-granted player's 66-form refusal, unrevealed nature refusal.
- Fast Z, 1, 1, M1 then Z, 4, 5 to feel the 0.4 s gap; Ninjutsu class (first sign free) is where it can be hit.
- K screen with shift lock/first person (cursor free?), look in motion (learned line over bright scenery).
- Animation picks: many DefaultAnims fail to load in Studio (permission), so Launch/Air0/Air1 visuals need a live-server eye-check.
