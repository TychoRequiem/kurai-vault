---
tags: [combat]
date: 2026-12-20
---
# Duplicate "IN COMBAT" tag (2026-12-20)

The owner saw two indicators while in combat: the big red banner at the top ("IN COMBAT / Don't leave.", `StarterGui.Main.Combat`, driven by the LocalScript `test`) and the small HUD status tag at the bottom (`Main.TOGHud.Status.Combat`, driven by `TOGHud.Extras`).

Fix (`KuraiUI 2026-12-20` in `Main.Combat.test`): in plain combat the big banner now stays hidden, and only the HUD tag shows. The banner is kept for hunts ("YOU ARE BEING HUNTED", Sound/Akatsuki texts and hunt music). A leftover `print("visible true")` was also removed. `Main.Combat.LocalScript` is an old disabled copy.

## Health HUD +25%
`StarterGui.Main.TOGHud.UIScale` changed from 0.8 to **1.0** (25% larger). The old value is kept in the attribute `KuraiUI_PrevScale`. The HUD is anchored bottom-centre, so it grows up and outwards. Check on a phone that it doesn't cover the hotbar or other UI.

Playtest: "in combat = only the small HUD tag; being hunted = the big banner shows".
