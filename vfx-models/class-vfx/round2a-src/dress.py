"""python dress.py: clothes of the film characters (game templates over a skin colour)"""
import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); T="C:/Users/matvo/Documents/Claude Game/world-art/clothing/templates/"
def dress(name,shirt,pants,skin):
    base=Image.new("RGBA",(585,559),tuple(skin)+(255,)); sh=Image.open(T+shirt+"_shirt.png").convert("RGBA"); pa=Image.open(T+pants+"_pants.png").convert("RGBA"); lo=Image.alpha_composite(base,pa); up=Image.alpha_composite(base,sh); up.paste(Image.alpha_composite(lo,sh).crop((0,0,585,272)),(0,0)); up.convert("RGB").save(f"{HERE}/out/{name}_up.png"); lo.convert("RGB").save(f"{HERE}/out/{name}_lo.png")
dress("hero","fighter_leaf","fighter_leaf",(232,190,158)); dress("foe","fighter_stone","fighter_stone",(196,142,108)); dress("foe2","fighter_sand","fighter_sand",(214,166,128))
