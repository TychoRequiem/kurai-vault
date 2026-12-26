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
| `sneak-peeks/` | Replace the five in `progress/discord/`, which carry the KURAI plate; texts stay in `progress/discord/captions.md` (peek 2 is now the lantern street instead of the gate) |

- **Out:** steel KURAI plate, K mark, the headband with K, village signs. Emoji `kurai_mark` and `kurai_plate` in `branding/discord/emoji/` are logos too: don't use.
- **Clothing sneak peek (owner: "proper sneakpeek for the clothing"):** `sneak-peeks/peek-3-new-outfits.mp4`, 15 s, 7 MB, no sound; still `.jpg`. Seven approved outfits walking and one sprint in slow motion, with the real moving cloth: Leaf 43, 44, 45, Sand 11, 12, 48, 50. Headbands taken off (they carry the village sign). Filmed in main's Edit on an empty test ground, stage removed, clock and camera back, nothing saved by me. The header and the teaser use the same group.
- **Shown:** Leaf and Sand, the seven outfits above, Fireball, Thunderbolt; Earth Wall only in the sneak peeks. Not Mist, Stone or Cloud.
- **All from our own Studio captures;** cropped and colours calmed. The figure of the icon stands before a blurred lantern street.
- **Weak:** the Leaf street is from 22 December, the trees behind it changed since. The teaser lost its street walk (source file gone) and has no sound.
- **Again:** `src/brand.py`, `src/peeks.py`, `src/sheet.py`; film: `src/clothes.py` with `src/framelog.py` (needs the filmed frames; the Studio stage followed `ClothMotionFilm.luau` with more figures and is not kept). Old set untouched in `branding/discord/` and `progress/discord/`.