---
tags: [system]
status: current
updated: 2026-12-20
---
# Stats and Progression

> Status: Works partially; a broken block likely causes the breakage past ~2,000 XP / rank 14. Last updated 2026-12-20. Source: [[reviews/progression-review]]. Partial review (grep + MiscHandler L170-360, L770-1000).
>
> **Newer than this page:** [[build-stats]] · [[build-classdata]] · [[build-player-menu]] · [[hunts-training-cleanup]]

## What it does
Players earn Experience and HandsignExperience, spend them on rank-ups (Rank gives +1 SkillPoint), and gain health, chakra and tai boosts from XP, rank, titles, clan and skills.

## How it works
| Piece | Where | Role |
|---|---|---|
| Stat engine | `StarterPlayer.StarterCharacterScripts.MiscHandler` `statsUpdated()` L185-989 | Runs on Experience/HandsignExperience change (L992-994). Must run server-side (touches ServerStorage) |
| XP needed | MiscHandler L192 | `min(Spent+1,24)*30 + (40+Spent*1.2)*Spent`; Rogue x1.3 (L201) |
| Rank-up | L790-845 | Needs cooldown, enough XP and `isready`; gives Rank+1, SkillPoints+1, SpentSkillPoints+1, webhook, VFX |
| Cooldown | L206-218 | `os.time()-LastRankUp > 10800*multi`; multi 0 below rank 8, .5 at 8+, 1 at 10+, 4 at 14+ |
| Gates | L225-232 | Rank 14+ needs a title above Academy/Genin/Chunin; rank 20+ needs more; rank 24 locked |
| Scaling | L856-863 | MaxHealth = 145 + Exp*0.1985; Chakra = (150+Rank*26.5)*1.5; TaiBoost = Exp/937.5*.75; HandSignBoost = HandsignExp/31250 |
| Bonuses | L865-985 | Titles L865-897, clan/skill L900-985 |
| Exp fix/reset | `AppearanceHandler` L78, L112, L137-154 | Fix and reset formulas |
| Displays | `Workspace.EXPTHINGY`, `HANDSIGNEXP` | Leaderboard-style name displays |

XP is capped at 2372 (L191); every rankExp value is under this cap.

## Data it uses
- `ServerStorage.PlayerData` values: Experience, HandsignExperience, Rank, SkillPoints, SpentSkillPoints, LastRankUp, Title, Age.
- Age is used for HAIRCUT (>=45) and ExperimentTube success (1-age/90).

## Known issues
| # | Issue | Priority | Status |
|---|---|---|---|
| 1 | Webhook URLs in plain script (L183, rankUrl, AppearanceHandler url) | P0 | Fixed 2026-12-20 (moved to `ServerStorage.Webhooks`; rotate in Discord) |
| 2 | Unconfirmed whether MiscHandler/AppearanceHandler are server-side; if client, all XP/HP/chakra is cheatable | P0 | Not an issue: both are server Scripts (checked 2026-12-20) |
| 3 | XP minigame remotes never audited; Handsign training server check added (won only, 1 win per 0.6 s, 60 per session; minigame itself unverifiable) | P0 | Fixed 2026-12-20 (Handsign); Sage Meditation same pattern still Open |
| 4 | Ranks 1-7 have no cooldown (multi 0), so they can be bought instantly by farming | P0 | Open |
| 5 | Dead/garbled rank 14-24 block, MiscHandler L309-348: replays level-up VFX on every update and may abort health/chakra updates | P1 | Open |
| 6 | Title "Chuunin" (L876) vs "Chunin" elsewhere: Chunin bonus (+80 HP/+200 chakra) never applies | P1 | Open |
| 7 | "Jounin" find (L879) matches "Special Jounin" first, so L882 is unreachable; "Jonin" spelling at L360 unverified | P1 | Open |
| 8 | L225-235 rank-gate `elseif` chain is order-dependent | P1 | Open |
| 9 | `LocalPlayer` declared at L259 but used at L194/L197/L795; unclear if it resolves | P1 | Open (verify) |
| 10 | NaN reset (L196) sets Exp to rankExp/2, wiping real progress | P1 | Open |
| 11 | L248 rank-24 Experience reset can re-enter `statsUpdated` | P1 | Open |
| 12 | L205 leaks a global `rank`; L305-306 shadows it | P1 | Open |
| 13 | `MiscHandlerBROKEN` duplicate still in StarterCharacterScripts | P1 | Open |
| 14 | `statsUpdated` re-clones accessories/tools every XP change (Cloud collar L772, Kakuzu mask L918-943, Rock head L980, Wallet Swipe L942, SpeedBoost L906), causing instance leaks | P1 | Open |
| 15 | Rank table as 11 if/elseif; split derived stats from one-time effects | P2 | Open |

## Overhaul: questions for the owner
- Should early ranks (1-7) get a cooldown, or is fast early progress intended?
- Is the 2372 XP cap intended, and should it rise?
- Do you want one rank table (XP needed, cooldown, required title)?
- Which title names are correct (Chunin, Jounin, Jonin, Special Jounin)?
- Should the 24 rank names (F- to SS++) be reworked? Not reviewed.

## Not reviewed yet
Age ticker (1 year per 4 days), old-age penalties/death, training minigame XP sources, the 24 rank names and UI.

## Related
[[jutsu]] · [[economy]] · [[clans-and-villages]] · [[death-and-lives]] · [[data-and-saving]] · [[admin-and-security]]

See also: review [[reviews/progression-review]] · [[overhaul/roadmap]] · [[overhaul/decisions]] · [[Home]]
