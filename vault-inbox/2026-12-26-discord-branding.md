# Discord branding without logos (2026-12-26)

**Owner (literal):** "i want better discord branding without the logos, keep it clean and only showcasing what we have".

![[progress/discord-branding/contact-sheet.jpg]]

All in `progress/discord-branding/`. Nothing uploaded; waits for the owner's yes.

| File | Where in Discord |
|---|---|
| `server-icon-512.png` | Server Settings, server icon |
| `server-banner-960x540.png` | Server Settings, server banner (needs boost level 2) |
| `invite-background-1920x1080.jpg` | Server Settings, invite background (needs boost level 1) |
| `header-welcome`, `-villages`, `-outfits`, `-jutsu` (1600x500) | First message in that channel, picture only |
| `sneak-peeks/` | Replace the five in `progress/discord/`, which carry the KURAI plate; texts stay in `progress/discord/captions.md` (peek 2 is now the lantern street instead of the gate, peek 3 the four outfit rows) |

- **Out:** steel KURAI plate, K mark, the headband with K, village signs. Emoji `kurai_mark` and `kurai_plate` in `branding/discord/emoji/` are logos too: don't use.
- **Clothing sneak peeks: calm rows on a dark wall** (owner, on the first line-up: "i want these kind of sneaks"). `sneak-peeks/peek-outfits-leaf-1`, `-leaf-2`, `-sand-1`, `-sand-2` (2400x750), all 24 approved outfits in number order. Photographed new in main's Edit, front view, headbands and the belt sign of Leaf 46 off; stage removed, nothing saved by me. **New village approved: add its looks to `src/rows_stage.luau`, run it as its first lines say, film with `src/shoot.ps1`, then `src/rows.py`.** The walking film the owner did not choose is in `extra/`.
- **Village sneak peeks** (owner: "sneaks of leaf and sand village pls use existing content"): ten in `sneak-peeks/villages/`, five per village, only from pictures that existed; sheet `village-peeks-sheet.jpg`, again with `src/village_peeks.py`. Sand 3 and 4 are from 22 December. Not posted. `leaf-6-whole-village.jpg` (2560x1440, new, 26 December): six captures from one spot joined, `src/leaf_overview.py src/leaf-overview-tiles`; numbers for camera and view are in the script (clock 8.7, haze halved, all put back).
- **Shown:** Leaf and Sand, their 24 outfits, Fireball, Thunderbolt; Earth Wall only in the sneak peeks. Not Mist, Stone or Cloud.
- **All from our own Studio captures;** cropped and colours calmed. The figure of the icon stands before a blurred lantern street.
- **Weak:** the Leaf street is from 22 December, the trees behind it changed since. The teaser lost its street walk (source file gone) and has no sound.
- **Again:** `src/brand.py`, `src/peeks.py`, `src/sheet.py`; film: `src/clothes.py` with `src/framelog.py` (needs the filmed frames; the Studio stage followed `ClothMotionFilm.luau` with more figures and is not kept). Old set untouched in `branding/discord/` and `progress/discord/`.