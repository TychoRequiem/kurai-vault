---
tags: [social-and-admin]
date: 2026-12-20
---
# Owner decisions (2026-12-20, later)

## Apply to `docs/overhaul/decisions.md` → Made
| Date | Decision |
|---|---|
| 2026-12-20 | Chakra Control training rewards balanced with the other trainings. |
| 2026-12-20 | Delete dead code: old Chinoike genjutsu (OldKageSpecs, `SelfDamage`) and the `REROLL` branch in Dialouge Server Thing. |
| 2026-12-20 | Bounty: a target who leaves mid-hunt = mission success for the hunters. |
| 2026-12-20 | ~~A hunted player who leaves counts as a death~~ replaced same day: it turned out a hunted player who leaves is already fully wiped on rejoin (`DataStore.Handler` ~L2168, shared `Hunted` flag for bounty/Anbu/Akatsuki). The owner chose to **keep the full wipe**. |
| 2026-12-20 | Dead code: the old Chinoike genjutsu is live (it runs Ketsuryugan "Blood Dragon Attack"), so it stays. REROLL: waiting on the owner after the explanation below. |

## Design topic opened: permadeath
The owner wants a permadeath feature but isn't sure it should be constant. Grip kills currently don't cost a life (the `Lives2` decrement is stubbed in Grip.Script ~L466-493 and Handler ~L2217). Decide during the death-and-lives overhaul.
| 2026-12-20 | Zone display names for the new regions: placeholders, the owner may rename. |

## Still open (owner)
- Jutsu range cap of 400 studs (`MAX_RANGE` in `Functions.GetMouseInfo`): right for Tailed Beast Bomb / Lightning Judgement?
- Adonis vs. ModGui admin mismatch: `11100life` (ModGui only), `xKinG1342` (Adonis only).
