# Sand Village polish (2026-12-24)
Place 98054327347819, saved **v168** (second round; v165 = first round), not published. Undo = v161. Sheet: `progress/villages/sand-polish-2026-12-24.jpg`. Ledger: `world-art/sand/ledger-2026-12-24.csv`. Source: `world-art/sand/sand11.py`.
Originals: `ServerStorage["KuraiSandReplaced_2026-12-23"].polish` (each part has attribute `was`; the 9 `rim` floors keep `sizeWas`, the pass back wall `cfWas`).

- Street: worn end at the gate, follows the round square; outer ring closed there. (`Details.street`, `Details.dais`)
- 9 shop floors: modelled earth edge `skirt`; the cylinder `rim` is still the floor, 34 -> 32.6 wide.
- 108 spice heaps (27 basket sets), 8 water-jar back frames (16 plank Parts out), 37 lamp hooks, 1 hall window frame.
- Rock pass: 40 very thin dark steps (`fade`) over 19 studs instead of 12, black at the back; the gradient lining of v165 is out (backup `rockpass`).
- Street, second round: both long sides worn over the whole length, still 3 parts (backup `street_v165`).
- Roof bridges: they had no way up (roofs at 13-25 studs, painted doors). 7 clay stairs `Details.roofstair` + invisible slopes in `Collision` (attribute `piece`). The walking surface of the small bridge (2873, 24064) lay 4 studs beside it: moved (`cfWas`).
- White Scarf plate was already transparent. No scripts or lighting changed.

Checked: walk calculation (105,688 spots) reaches the hall, clinic, dojo, tea house, shrine, 9 shops and both arrivals; 22,089 floor points without a hole. All 11 bridge parts reached; the two at the fort (2605/2518, 23720) need one normal jump (step of 3-5.5 studs, jump is 7.2). No play test.
Assets: 119991801161051, 126456094600249, 127161275687773, 126216057580032, picture 75039821615718 (last two assets no longer used), 132633524518001 (street + stairs).

Open: from far away the pass can show a light strip while coarse sand loads; look once in play. Training rocks and signal mast stay on the model list. Versions 162-164 were not saved by this agent.
