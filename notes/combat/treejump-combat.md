---
tags: [combat]
date: 2026-12-20
---
# Tree jumping off while combat-tagged (2026-12-20)

Owner: "tree jumping ability needs to be directly tied to combat tag". Tree jumping is now disabled while `Effects.Combat` (the IN COMBAT tag) exists.
- Client `StarterCharacterScripts.Input` (tree raycast block, ~line 718): it also checks `Combat`. Before, it only checked `Combat2`, `SteelProc` and `Hydrification`.
- Server `Input.TreeJump.Script`: it ignores the request when the character is combat-tagged, so no TPSafe, stun or sounds are granted.
- Wall jumps and ziplines are unchanged.
- Playtest: "in combat → can't tree jump; when the tag drops → tree jumping works again".
