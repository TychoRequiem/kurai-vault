# PvP moves, tests on a dummy (Helper P, 2026-12-24)
**State:** numbers of all sixteen checked (`vfx-models/pvp-moves/MOVES.md`, below the table). 8 Stone Kick-up tested and filmed in main's Studio; waits for the owner's answer before the rest. Nothing uploaded, nothing saved, nothing left in the place.

| Move | State |
|---|---|
| 8 Stone Kick-up | `progress/pvp-moves/08-stone-kick-up.mp4` and `-strip.jpg`; `roblox/stone_kickup/build.md` |
| 1 Skipping Stone | pebble mesh and test module ready (`SkippingStone.luau`); compiles, never run |
| 3 Wire Snap | weight and coil meshes and test module ready (`WireSnap.luau`); compiles, never run |
| 7 Thunder Step | test module ready (`ThunderStep.luau`), uses the game's own lightning pictures; compiles, never run |
| others | numbers only |

## Test results
**8 Stone Kick-up.** Hit: still 20 and 30, sideways 10, 20, 30, away 10. Miss: away 20 (7.8 studs short: out of reach), still 40 (out of reach). A dummy that answers 0.25 s after the cracks: stops, miss by 6.5; turns back, miss by 16.4; dashes, miss by 16.9.

## How a test works (`vfx-models/pvp-moves/studio/`)
- `Harness.luau`: yard at (3000, 800, 3000), caster in the game's clothes, straw R6 dummy with health, one test clock in steps of 1/120 s that can run slower than real time. The dummy moves by itself; a hit counts only if `GetPartBoundsInBox` finds its real parts.
- One module per move (`start`, `step`, `draw`, `shake`). `pack.ps1` puts code and meshes in Studio's content folder (no upload).
- Film: `film.ps1 <folder> <seconds>` in the background, then the tests at 7x slower; `cut.py` makes the film at real speed and the strip. The crop fits the Studio window as it stands now.
- Load: `game:GetObjects("rbxasset://n2r/code/kurai_pvp.rbxmx")[1]`, `H.open(look)`, `H.test(move, { kind = "still" | "side" | "away", dist, slow, length, react })`, `H.close()` puts camera, clock and gui back. Hold `tools/studio-main.lock`.

## Next step
After the owner's yes on move 8: take the Studio lock, `pack.ps1`, then per move the three tests and the slow one, look, improve (up to three rounds), film, `build.md`. Then groups B, C, D. If the owner wants changes to the way of testing, change `Harness.luau` once: all moves use it.
- `_G.PvpLoad` and `_G.PvpFilm` (loader and film list) live only in Studio's memory; they load the module, set `about` from `About.luau` by `Name`, call `H.open` and run the list.
- Meshes come from Studio's content folder on this PC. Before a move goes into the game they must be uploaded to the group.
- MOVES.md was changed by two at once on 24 December; the list "Checked by numbers" was lost once and put back.