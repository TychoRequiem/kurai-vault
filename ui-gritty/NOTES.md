# Gritty UI: steel, cloth, paper

Steel = what is happening now. Paper = what you read. Cloth = what ties them together. Everything else stays off the screen.

**Palette**
- Near-black `#0B0B0D`, cloth `#17181B`, steel grey (baked), paper (baked)
- Blood red `#8A1713`, low health `#5C0D0B`: health and danger only
- Chakra blue `#3A6580`. Posture `#B08A3E`. Tarnished gold `#8F7440`, gold text `#D9B469`
- Ink `#1D1612`, red ink `#6B0F0C`, text on cloth `#C9C2B3`, text over the world `#DDD4C0`

**Fonts (Roblox library)**
- Accanthis ADF Std: names, titles, buttons, written text
- Source Sans Pro: SemiBold for numbers and keys, Regular for small print

**Textures** (`assets/`, each 1024 px or less; purposes in `BUILD.md`)
- HUD: plate, plate_heat, plate_blood, strap, posture_rail, bar_fill, cast_strip, signs_ink, marks_cut, coin
- Panels: sheet, sheet_plain, sheet_wide, hanging, board, paper_strip, stat_bar, plate_small
- Objects: slip_blank, slip_fire, seal, nail, item_kunai, item_katana, item_rice, item_bandage, item_scroll, item_tag
- Soft shadows: vignette, soft
- Pictures in quarters: title_1-4, fallen_1-4

**9-slice**
- Only `plate_small` (768x264): 110 px left and right, 80 px top and bottom. `SliceCenter = Rect(110,80,658,184)`
- Everything else keeps its aspect ratio, because torn edges and dents smear when stretched

**Rules**
- Text and bar levels are live UI on top of the textures; nothing readable is baked in except the title lettering
- No icons, badges or glows. Items are named, or shown as the real object
- `work/approved/` holds the pictures the owner approved (HUD plate, load menu, player menu)
