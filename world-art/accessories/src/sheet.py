# contact sheets from the check pictures: python sheet.py <out.jpg> <columns> <cell width> Name[:view] ...   ("all" = every piece)
import sys
from PIL import Image, ImageDraw, ImageFont
C = r'C:\Users\matvo\Documents\Claude Game\world-art\accessories\checks'
SETS = {
 'acc_r0': 'SideFox SideHawk SideWolf HoodUp', 'acc_r1': 'Muffler Cowl HalfMask JawWrap BandCap',
 'acc_r2': 'Kerchief RopeCollar LongScarf ShortCape StrawHat ShoulderCape', 'acc_r3': 'GogglesUp RoundGlasses SlitVisor Eyepatch FilterMask FangMask',
 'acc_r4': 'MedicineChest Umbrella ShinGuard KneePad ThighWrap HandWrap', 'acc_k1': 'BrowGuard BandTilt BandThigh HairSticks FlowerPin FeatherPin SteelMask CordCirclet BeadNecklace FangNecklace StoneNecklace',
 'acc_k2': 'ScrollRack BigScroll Gourd TravelPack ToolRoll BackPouch', 'acc_k3': 'SteelPlates FingerlessGlove LeatherPauldron RollPad ArmScroll LeatherGlove KunaiHolster', 'acc_k4': 'TwinPouches ToolBelt HipScrolls BambooFlask PaperTags BellCharm CoinString'}
NAMES = dict(SideFox='Fox side mask', SideHawk='Hawk side mask', SideWolf='Wolf side mask', HoodUp='Hood', HalfMask='Face cloth', JawWrap='Jaw wraps', BandCap='Head wrap band', RopeCollar='Rope collar', LongScarf='Long scarf', ShortCape='Short cape', StrawHat='Straw hat (rogue)', ShoulderCape='Shoulder cape', GogglesUp='Goggles', RoundGlasses='Round glasses', SlitVisor='Slit visor', FilterMask='Filter mask', FangMask='Fang mask', MedicineChest='Medicine chest', ShinGuard='Shin guards', KneePad='Knee pads', ThighWrap='Thigh wrap', HandWrap='Hand wraps', BrowGuard='Brow guard', BandTilt='Tilted band', BandThigh='Thigh band', HairSticks='Hair sticks', FlowerPin='Flower pin', FeatherPin='Feather pin', SteelMask='Steel mask', CordCirclet='Cord circlet', BeadNecklace='Prayer beads', FangNecklace='Fang necklace', StoneNecklace='Stone necklace', ScrollRack='Scroll rack', BigScroll='Big scroll', TravelPack='Travel pack', ToolRoll='Tool roll', BackPouch='Back pouch', SteelPlates='Steel shoulders', FingerlessGlove='Fingerless gloves', LeatherPauldron='Leather shoulder', RollPad='Rolled pads', ArmScroll='Arm scrolls', LeatherGlove='Leather gloves', KunaiHolster='Kunai holster', TwinPouches='Twin pouches', ToolBelt='Tool belt', HipScrolls='Hip scrolls', BambooFlask='Bamboo flask', PaperTags='Paper tags', BellCharm='Bells', CoinString='Coin string')
BACK = 'LongScarf ShortCape MedicineChest Umbrella ScrollRack BigScroll Gourd TravelPack ToolRoll BackPouch HipScrolls BambooFlask HairSticks KunaiHolster ShoulderCape'.split()
SIDE = 'SideFox SideHawk SideWolf SteelPlates FingerlessGlove RollPad ArmScroll LeatherGlove HandWrap'.split()
def cell(name, view=None):
    for s, l in SETS.items():
        l = l.split()
        if name in l:
            i = l.index(name); im = Image.open(f'{C}\\{s}.png').convert('RGB'); v = view if view is not None else 2 if name in BACK else 1 if name in SIDE else 0
            x, y = (i % 6) * 480, (i // 6) * 1560 + v * 520; return im.crop((x, y, x + 480, y + 520))
def sheet(out, cols, w, items):
    h = round(w * 520 / 480); f = ImageFont.truetype('segoeui.ttf', max(14, w // 17)); T = h + w // 11; im = Image.new('RGB', (cols * w, -(-len(items) // cols) * T), '#26282d'); d = ImageDraw.Draw(im)
    for i, it in enumerate(items):
        n, _, v = it.partition(':'); x, y = i % cols * w, i // cols * T; im.paste(cell(n, int(v) if v else None).resize((w, h), Image.LANCZOS), (x, y)); d.text((x + w // 2, y + h + 1), NAMES.get(n, n), font=f, fill='#ddd6c6', anchor='ma')
    im.save(out, quality=88); print(out, im.size, len(items))
if __name__ == '__main__':
    a = sys.argv[4:]; sheet(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), [n for l in SETS.values() for n in l.split()] if a == ['all'] else a)
