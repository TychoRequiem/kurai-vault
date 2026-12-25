# Agent workflow check, 22 December, 22:00 to 23:50 (read-only)

## Top findings
- **The render slot is stuck now.** `menu_scene.py` (Blender since 23:37:39, old `-t 4`): 3.0 GB private, only 33 MB in RAM, about 685 CPU seconds, no log line since 23:38. It is paged out. Six jobs were behind it at 23:48, and `tools\heavy.ps1` gives up after 25 minutes of waiting (masks export queued 23:35 fails about 00:00).
- **Usage will not quite reach the 02:00 reset.** 61% at 23:50; 45% at 23:07, about 20 points an hour or more. Projected 100% about 01:30 to 01:45 (estimate).
- **Long animation recordings hold up the main place.** Other agents' Studio calls end just after ANIM's recording ends.

## Time per agent (minutes, from the logs; parallel calls merged)
| Agent | Window | Render call blocking | Sleep/poll | Studio calls 45 s+ | Other tools | Model | Idle | Render queue wait* | Calls ≈180 s | Usage share** |
|---|---|---|---|---|---|---|---|---|---|---|
| Leaf | 76 | 12 | 3 | 3 | 28 | 30 | 0 | 14 | 6 | 11% |
| Sand | 91 | 14 | 17 | 6 | 19 | 36 | 0 | 10 | 5 | 13% |
| Mist | 70 | 8 | 2 | 1 | 30 | 30 | 0 | 24 | 5 | 7% |
| Anim | 110 | 3 | 13 | 57 (own recordings) | 14 | 22 | 0 | 8 | 8 | 9% |
| UI | 101 | 3 | 0 | 20 | 23 | 54 | 0 | 0 | 14 | 17% |
| Clothing | 110 | 14 | 25 | 14 | 18 | 38 | 0 | 9 | 11 | 12% |
| Items | 84 | 5 | 0 | 9 | 13 | 24 | 34 | 2 | 3 | 8% |
| NPC | 110 | 0 | 0 | 7 | 16 | 38 | 48 | 0 | 0 | 11% |

\* Rebuilt from job start and end times, background jobs included, so approximate; overlaps other columns. Total 67 min; render time itself 41 min. 57 jobs that ran under 60 s waited 49 min between them.
\** Weighted tokens (input 1, cache write 1.25, cache read 0.1, output 5; my weighting, not the plan's formula). Coordinator 13%. Total 58M: cache reads 53%, writes 24%, output 24%.
- 180 s is the PowerShell limit: a foreground render is moved to the background then. Other ≈180 s entries are calls sent in the same batch.
- Camera "busy" replies were only 7. The real cost is waiting inside one Studio call (UI: `p.free(280)`) and calls queued behind long ones.
- Redone or thrown away: human-face masks (rejected 23:15), Leaf rock kit, main menu scene and Mist plan sent back. Identical long commands rarely repeated (20 in all). 168 calls were cancelled by incoming messages and had to be judged again.
- Never-wait rule, first 5 minutes: Sand, Anim and Clothing started new jobs in the background. Sand (23:45:54, 170 s) and Anim (23:49:38) still wrote wait loops; both were cut off by a message. Too short to judge.
- Graphics card: 100%, 3.5 of 4 GB, 87 °C. The menu render (Cycles, 3440x1440, 130 samples) is on it; Leaf, Mist and items use EEVEE, which also uses it. 1.0 to 1.3 GB RAM free; the four Studios hold 28 GB private memory.

## Proposals, by expected gain
1. **Unstick the render now.** UI agent: stop its `render.ps1` job (`TaskStop`; it also queues a second full render, `b.log`). While iterating, set `ui-v3\menu3d\menu_scene.py` line 44 to 1720x720 and line 45 to 64 samples; render 3440x1440 once, last, when no other job waits. Gain: frees the slot for 6 jobs; avoids two 10+ min stalls. Risk: loses the current render.
2. **Cap render time and queue patience.** `tools\gentle_blender.ps1`: replace `$p.WaitForExit()` with `if (-not $p.WaitForExit(600000)) { $p.Kill(); "killed after 10 min"; exit 4 }`. `tools\heavy.ps1`: `FromMinutes(25)` to `FromMinutes(60)`, and before a Blender job wait for 1.2 GB free instead of 0.6 (it still starts after 10 min). Gain: no job holds everyone. Risk: a real long render is killed (split it). Scripts already waiting keep the old values.
3. **Short recordings.** Board and Anim agent: "In the main place one `execute_luau` or capture runs at most 60 s: one move per call, pause between calls, set `KuraiCam` before each. Never wait for the camera inside Luau longer than 10 s (`p.free(10)`); if busy, do other work." Evidence: 21 Anim calls of 60 s+ (64 min, six over the 240 s turn; only 2 touched `KuraiCam`). During them, others' plain calls ran median 4.7 s v. 2.9, p90 26 v. 15, over 60 s 6% v. 1%. Slow UI, Clothing, NPC, Items calls overlapped them 41 agent-minutes. Gain: most of that. Risk: more calls, slightly more usage.
4. **Fit usage into the window.** Coordinator: at 80% let NPC and Items finish, then start nothing new for them until 02:00; keep Leaf, Sand, Mist, UI. Gain: about 15 to 20% of burn (their share), enough to cover the gap (estimate). Risk: inspection and NPC checks move after 02:00. The 02:00 to 07:00 window has the same problem at this rate.
5. **Smaller contexts.** For each new task start a fresh agent with a short brief instead of messaging one near 360k (median request 240k, compaction at 366k, 22 compactions). Add to briefs: "one screenshot per check, not a set; read line ranges." Use Sonnet for read-only inspections and contact-sheet checks only; keep Opus for building. Gain: maybe 10 to 20% usage (guess). Risk: a fresh agent can miss a rule; the brief must name the board.
6. **Make never-wait concrete.** Board text: "Every `heavy.ps1` call has `run_in_background: true`. No `Start-Sleep` or `while` loop waiting for a render; you are told when it ends. Cutting, sheets, crops use `light`." Evidence: sleep/poll Clothing 25, Sand 17, Anim 13 min. Gain: up to about 30 min agent-time per hour across the three (estimate). Risk: low.
7. **One render job per agent, previews small.** Put all pieces in one Blender run (already on the board) and preview at half size. Evidence: Mist waited 24 min in the queue and one `nature.py` run held it 4.5 min; Clothing sent `mask*.py` 10+ times in small jobs. Gain: fewer waits and Blender start-ups. Risk: one error costs a whole batch.

## Leave as is
- One render slot (a second would page worse), the separate `light` lane, 10 threads on cores 4 to 15.
- The camera turn rule itself, and one playtest per round.
- The 5-minute check: 9 checks since 23:09 cost about 0.56M of 58M.
- Parallel tool calls (2.2 to 2.8 per message).
