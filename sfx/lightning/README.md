# Lightning: real recordings (proposal, not installed)
**`real/` is for previews only, never upload.** In the game the sounds play by their Creator Store asset id.

All from the Roblox Creator Store, creator **ProSoundEffects** ("Courtesy of Pro Sound Effects"), free. The store names no recordist.

| Asset id | Title | Store text | Length | Used for |
|---|---|---|---|---|
| 9119992547 | Tesla Coil 1 | arcs, zaps, sparks, stuttering bursts | 3.90 | hand (Thunderbolt, Fork, Needle), arcs after Thunderbolt |
| 9119993024 | Tesla Coil 2 | stuttered buzzing, alternating current | 20.37 | Storm Pearl, hand and flight |
| 9120016241 | Thunder Cracks Big Rumbling Blasts Booming 4 | cracks, booming, striking down, rain at tail | 11.77 | thunder, hits on the body, body of the burst |
| 9116279146 | Lightning Flashes Quick Electrical Bursts 48 | searing, crackle, hiss | 1.23 | Thunderbolt's crack |
| 9116275293 | same, 3 | same | 0.96 | Forked Bolt's zap: two strikes in one recording |
| 9116279339 | same, 52 | same | 0.72 | Thunder Needle's snap |
| 9116274241 | same, 33 | same | 2.07 | Storm Pearl's burst |

- `sounds.json`: every setting; `clip.py <folder>` builds `progress/jutsu/lightning-sound.mp4` from it.
- `real/`: name = short name, asset id, second in the recording where the file starts. Mono samples read in Studio with `AudioPlayer:GetWaveformAsync` (at most 0.1 s per call, longer calls come back short), so nothing was played aloud. Check: the Fireball hit read this way equals the recording in `sfx/fireball/real/` (correlation 0.998, level 0.999).
- Titles with "Synth Thunder" were skipped: those are synthetic.

## Lightning Cloak (26 December, in main): real arcs, Pro Sound Effects, neon transformer
| Asset id | Title | Length | Name in the code |
|---|---|---|---|
| 9114237976 | Electric Arcing 1 (short soft arcing on steel) | 19.00 | arcSteel |
| 9114236059 | Electric Arcing 2 (soft flaring arcs) | 9.72 | arcA |
| 9114237487 | Electric Arcing 4 (zaps, sparks) | 3.43 | arcB |
| 9114237693 | Electric Arcing 5 | 1.78 | arcC |
| 9114237705 | Electric Arcing 6 | 1.58 | arcD |

Where the snaps are: list `ARCS` in `jutsufx/ink/InkClans.luau`. What made the old spark sound like a game: one 0.05 s clip again and again at random pitches.
