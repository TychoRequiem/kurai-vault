---
tags: [review]
status: snapshot
updated: 2026-12-20
---
# Stats & Progression review (read-only; partial - grep + MiscHandler L170-360, L770-1000 only)

> System page: [[systems/progression]] · All reviews: [[reviews/summary]] · Plan: [[overhaul/roadmap]]

## 1. How it works
- Core logic lives in StarterPlayer.StarterCharacterScripts.MiscHandler (touches ServerStorage, so it must run server-side despite the location). `statsUpdated()` (L185-989) fires on Experience/HandsignExperience .Changed (L992-994).
- rankExp (L192) = min(Spent+1,24)*30 + (40+Spent*1.2)*Spent; Rogue x1.3 (L201).
- Rank-up (L790-845): needs cooldown `os.time()-LastRankUp > 10800*multi` (multi 0 / .5 at rank>=8 / 1 at >=10 / 4 at >=14, L206-218), newExp>=rankExp and `isready`. Gives Rank+1, SkillPoints+1, SpentSkillPoints+1, webhook, VFX (wait(1.5) inside handler).
- Gates: rank>=14 requires title not Academy/Genin/Chunin (L225); rank>=20 needs more (L228); rank 24 locked (L232). XP capped via math.min(exp,2372) (L191).
- Scaling: MaxHealth = 145 + Exp*0.1985 (L860); Chakra max = (150+Rank*26.5)*1.5 (L862-863); TaiBoost = Exp/937.5*.75, HandSignBoost = HandsignExp/31250 (L856-857). Title bonuses L865-897, clan/skill bonuses L900-985.
- Other: AppearanceHandler (StarterCharacterScripts) L78/112/137-154 has exp fix/reset formulas; Workspace.EXPTHINGY / HANDSIGNEXP are leaderboard-ish name displays. Age used in HAIRCUT (>=45) and ExperimentTube (success 1-age/90). I did NOT locate the age ticker / old-age death / training minigame XP code (grep for Age.Value hit only consumers; not investigated further).

## 2. Bugs
- MiscHandler L309-348: legacy rank 14-24 block is dead/garbled: `Stats.Experience.Value = 0 and ... == ... and ...` evaluates to a boolean expression, so it assigns `false`/`true`... Experience.Value = false would error or be ignored; it never sets rank. Only playLevelUpEffects() runs, so at rank>=14 with exp>= 2000..3000 the VFX plays on EVERY statsUpdated call (spam) and, depending on the type error, may throw and abort the rest of statsUpdated (health/chakra not updated). This is the most likely cause of the "breakage past 2,000 XP / rank 14+". Fix: delete the block (the generic rank-up at L790 already handles it).
- L191 `math.min(exp, 2372)` caps newExp, but rankExp at high spent ranks exceeds it? rankExp(Spent=13)=14*30+(40+15.6)*13=1143; (Spent=23)=24*30+(40+27.6)*23=2275; so all <=2372 ok, but the cap silently stalls anything above (designed?).
- L876 title check "Chuunin" but title string is "Chunin" (L225, ChuninExams L454): Chunin bonus (+80 HP/+200 chakra) NEVER applies. Fix spelling.
- L879 `find(...,"Jounin")` matches "Special Jounin" first, so the Special Jounin branch (L882) is unreachable. Also L360 uses "Jonin" - verify actual title spelling. Also "kage" find (L870) before others; "Genin" find is fine.
- L225-235: `elseif` chain: for rank>=20 with Genin etc. the first branch (rank>=14) already matches, so the rank>=20 Special Jounin condition is only reached if title is not in the first list; rank 24 branch only reached for jounin+ titles. Logic is order-dependent; Jonin/Jounin spelling mismatch could also block.
- L190 vs L194: `local LocalPlayer` declared at L259 AFTER being used at L194/L197/L795 in statsUpdated (earlier references resolve to a global/upvalue defined outside). Verify; if nil, the nan-fix webhook errors.
- L196 nan reset sets Exp = rankExp/2, destroying legitimate progress; nan check occurs only after `math.min(nan...)`.
- L248 rank 24 forces Experience back to 1000 whenever <=1000 (fine) but triggers .Changed re-entrancy -> statsUpdated recursion.
- L305-306 local `rank` shadows the global `rank =` (L205 assigns a global - leaks).
- L863/L862 chakra: MaxValue multiplied by 1.5 AFTER setting, but each statsUpdated resets it so ok; Uzumaki multiplier (L967) applies after flat additions.
- L1311/L1317 etc: MiscHandlerBROKEN duplicate script still in StarterCharacterScripts (L188-229 show older Chunin auto-title code). If enabled it double-processes everything.

## 3. Exploits / trust
- Hard-coded Discord webhook URLs in plain script (L183, plus rankUrl/AppearanceHandler url): anyone with place edit/leak can spam/abuse; rotate and move to server-only module/secret. (Redacted here.)
- Scripts under StarterCharacterScripts are cloned to the client; if MiscHandler is actually a LocalScript, all XP/rank/HP/chakra logic is exploitable (clients can write Stats values and set MaxHealth). Confirm RunContext=Server; AppearanceHandler L78-154 (exp set/fix) likewise must be server-side.
- Experience is a plain NumberValue under ServerStorage.PlayerData: safe only if no RemoteEvent lets clients add XP. Training minigames/XP remotes not audited - needs check (look for FireServer handlers that add Experience without server timing).
- Rank cooldown is os.time()-based and stored in LastRankUp; multi is 0 below rank 8, so ranks 1-7 can be bought instantly by farming XP.
- Hard cap 2372 prevents unbounded XP but also means exp-derived stats (HP up to ~615, tai boost 1.9) are bounded; fine.

## 4. Performance
- statsUpdated rebuilds everything (clones accessories e.g. Cloud collar L772, Kakuzu mask L918-943, Rock head L980) on EVERY Experience change; XP ticks from minigames cause repeated clones/welds, `wait(1.5)` yields, Wallet Swipe tool duplicated per call (L942), SpeedBoost NumberValue duplicated per call (L906) -> instance leaks.
- Level-up VFX clones 7 emitters per rank-up from ServerStorage (acceptable) but the dead L309 block triggers them continuously.
- Two copies (MiscHandler + MiscHandlerBROKEN) double memory/connection cost if both enabled.

## 5. Design weaknesses & recommendations (priority)
1. Delete/replace L309-349 dead block (likely cause of rank14+/2000XP breakage). Single rank table {rank -> expNeeded, cooldownHours, requiredTitle}.
2. Fix "Chuunin"->"Chunin" (L876) and Jounin/Special Jounin ordering (use exact title match via table of bonuses).
3. Split statsUpdated: separate derived-stat recompute (HP/chakra) from one-time effects (accessories, tools, morph); make them idempotent (check existing before clone).
4. Verify MiscHandler/AppearanceHandler run server-side; audit XP remotes; move webhook URLs to a server module, rotate leaked webhooks.
5. Remove MiscHandlerBROKEN and commented legacy code.
6. Declare locals (`local rank`, LocalPlayer ordering). Use ranks as lookup tables, not 11 if/elseif.
7. Not reviewed (needs follow-up): age ticker (1y/4 days), old-age penalties/death, training minigame XP sources, 24 rank names/F- to SS++ UI.
