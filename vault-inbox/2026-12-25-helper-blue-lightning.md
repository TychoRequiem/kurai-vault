# Lightning blue (KuraiBlueBolt), 25 December 2026

**Done in main, saved as v1224. Waits for the owner's yes. Not in the package, not in Leaf, no test run.** Picture: `progress/jutsu/lightning-blue.jpg`.

- **Changed:** `ReplicatedStorage.Kurai.InkLightning` (disk copy `jutsufx/ink/InkLightning.luau` is the same): 11 new pictures, lamps and flashes, the two beams of Thunder Needle. Timing, sizes, sounds and the transparency of every picture are unchanged.
- **Colours (as seen on screen), table `BLUE` at the top:** core 226,241,255; body 20,88,255; edge 8,38,190; light 110,165,255. The pictures carry them already (palettes `LINE` and `BALL` in `vfx-models/elemental-3d/bolt_src.py`, run with the word `blue` -> `ingame/boltsrc-blue`, uploaded sizes in `up/`; without that word it still makes the yellow ones).
- **One thing besides colour:** the outer beam of Thunder Needle is now solid (transparency 0.35 -> 0, LightEmission 0.3 -> 0); in blue it vanished against the day sky.
- **New ids (group), also on `ServerStorage.KuraiInkIds` as `<name>_blue`:** bolt0 125996386044177, bolt1 134554312765735, bolt2 99980137482309, bolt3 119344490780905, boltGhost 135237798150137, boltBurst 107978254736278, boltArc 118575445919458, boltPop 111702978959642, boltFront 95849816226535, boltSide 103981806571824, boltQuarter 116721335129441. The yellow ids stand in a comment above the list.
- **Undo:** `ServerStorage.KuraiCombatOld.InkLightning_yellow_2026-12-25`; on disk `jutsufx/ink/InkLightning_yellow_2026-12-25.luau.bak` and `bolt_src.py.yellow_2026-12-25.bak`.
- **Tool:** `jutsufx/ink/test_board_lightning.luau`: all four jutsu frozen in one picture, by day or night.

**Looked at:** all four in the editor, day and night, from the installed version (2 rounds). The night pictures have a dark wall behind them, because the horizon that high up stays bright.
**Not checked:** a real test run, other players' view, Storm Pearl from behind and at an angle, the small arcs that announce Thunderbolt (they hardly show in the editor), next to a water jutsu.
**Open:**
- Forked Bolt's thin side strokes are paler against a bright sky than the yellow ones were.
- 11 first-round pictures went to the owner's own account by mistake (Studio's `upload_image` does not use the group). Not used anywhere, may be deleted: 106152039629933, 111236164301442, 93260837816570, 111221083280650, 115435857389224, 90979447988310, 83065542861535, 112298269884231, 117661555808883, 130283547927676, 99321113283670.
- Found, not mine: a stuck orange lamp of an old fireball preview in `workspace.Terrain` at (0, 298.9, 24068.4) and many empty test attachments around y 3000. Left as they were.
- `vfx-models/pvp-moves/studio/ThunderStep.luau` still names the yellow bolt ids; passed on to the PvP helper.