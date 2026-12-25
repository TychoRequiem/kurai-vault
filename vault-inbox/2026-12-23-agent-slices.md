# Katana slices, sword run, end of the dash (2026-12-23)

Main only, saved, not published. Clip, old left, new right: `animations-r6/katana-slices-2026-12-23.mp4` (dash and sword run: old = what Sand runs now).

- **Grip:** the handle no longer turns in the fist. Blade 90 degrees to the forearm in every frame of idle, run, cuts and transitions; the arm and body turn it.
- **Cuts:** 1 down to the left, 2 flat to the right, 3 flat to the left with a lunge, 4 up to the right, 5 hop and long cut down to the left. No stab. Contact time and length unchanged. Heavy and parry counter follow the same rule.
- **Running cut:** on. It returns to the sprint while W is held.
- **Dash:** main's ground dash was already straight; the turn aside is in Sand's old `DashW`. New in Input: a forward air dash keeps its stride until landing (longest 0.6 s).

| Tip along the blade / across it at contact | Before | After |
|---|---|---|
| Cut 1, 2, 3 | .52/.69, .01/.97, .55/.40 | .07/1.00, -.39/.92, .02/.99 |
| Cut 4, 5 | .44/.84, .72/.70 | -.48/.88, .06/1.00 |
| Heavy, counter, running cut | .55/.75, .20/.65, .15/.98 | .03/1.00, -.19/.96, -.08/.83 |

Plus = stab, minus = pulling cut.

**Undo:** 14 clips in `ReplicatedStorage.DefaultAnims`: put attribute `OldIdSlices` back into AnimationId. Only the running cut off: attribute `RunCutOld` = true. Input: `ServerStorage.KuraiCombatOld.Input_slices_2026-12-23` (tag KuraiSlices).
**Packages changed:** DefaultAnims, Input. CombatCore and Animate were not touched.
**Playtest (one, saving off):** sprint, ground dash, air dash, running cut, five cuts with the katana; dashes also without. No script errors seen from these parts.
**Not played:** block, heavy, counter, A/S/D dashes (simulated only), hits on an opponent, other players' view.
**Open:** `KatanaAir0-4`, `KDrawCut`, `KSpinSlash` still turn the handle. Other swords on these cuts touch leg, head or ground by up to 0.13 studs.
Source: `animations-r6/anims/slices.py`, `check/slices-all.luau`, `check/dash-ends.luau`, `runcut/`.
