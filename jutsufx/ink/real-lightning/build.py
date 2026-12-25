# build.py <n> : local test version. ../InkLightning.luau (as installed) with Thunderbolt's part replaced; pictures copied to Studio's content folder under a new name
# (Studio remembers files by name); packed with preview.luau and film.luau as rbxasset://n2r/real/v<n>.rbxmx
# build.py ids : the version to install, with the ids in ids.json
# build.py <n|ids> aftermath : the same with thunder.aftermath.part.luau (smaller bolt + aftermath) -> InkLightning.aftermath[.local].luau, v<n>.rbxmx also holds "now" (the installed bolt); the installed version stays
# build.py <n|ids> family : Thunderbolt with thunder.slope.part.luau, and Forked Bolt, Thunder Needle and Storm Pearl with family.part.luau -> InkLightning.family[.local].luau.
#   Three pictures of its own (OWN); ids needs rpearl, rneedle and rfork in ids.json. What only the old three used is taken out of the head.
import sys, os, glob, json, shutil
from xml.sax.saxutils import escape
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: open(os.path.join(H, p), encoding="utf8").read().replace("\r\n", "\n")
GAME = os.path.join(H, "../../../vfx-models/elemental-3d/real-lightning/both")
PIC = {"rbolt0": "bolt0", "rbolt1": "bolt1", "rbolt2": "bolt2", "rcore0": "core0", "rcore1": "core1", "rember0": "ember0", "rember1": "ember1", "rground": "ground", "rcrown": "crown"}
tag = sys.argv[1]
real = tag == "ids"
family = "family" in sys.argv[2:]
more = family or "aftermath" in sys.argv[2:]
OWN = {"rpearl": "pearl", "rneedle": "needle", "rfork": "fork"}
ids = json.load(open(os.path.join(H, "ids.json"))) if real else {}
url = lambda k: f'"rbxassetid://{ids[k]}"' if real else f'"rbxasset://n2r/real/{(PIC | OWN)[k]}_{tag}.png"'
if real and family and not OWN.keys() <= ids.keys():
    sys.exit("upload pearl.png, needle.png and fork.png (vfx-models/elemental-3d/real-lightning/family) first and put rpearl, rneedle and rfork in ids.json")
part = rd("thunder.slope.part.luau" if family else "thunder.aftermath.part.luau" if more else "thunder.part.luau").replace("--[[PICTURES]]", "{ " + ", ".join(f"{k} = {url(k)}" for k in PIC) + " }")
src = rd("../InkLightning.luau")
a = src.index("\t---------------------------------------------------------------- THUNDERBOLT")
b = src.index("\t---------------------------------------------------------------- FORKED BOLT")
out = src[:a] + part + src[b:]
if family:
    head = src[:a]
    if "local BOLTS" in head:  # not yet installed
        for x, y in (('local Debris', 'return function(View)'), ('\tlocal BOLTS', '\tlocal HIGH'), ('\t-- the yellow ones', '\tlocal function key('), ('\t-- loose arcs', '\t-------')):
            i = head.index(x)
            j = head.find(y, i)
            head = head[:i] + (head[j:] if j > 0 else "")
    out = head + part + rd("family.part.luau").replace("--[[OWN]]", "{ " + ", ".join(f"{k} = {url(k)}" for k in OWN) + " }")
name = "InkLightning" + (".family" if family else ".aftermath" if more else "") + (".luau" if real else ".local.luau")
open(os.path.join(H, name), "w", encoding="utf8", newline="\n").write(out)
print(name, len(out))
if not real:
    for v in glob.glob(os.path.expanduser(r"~\AppData\Local\Roblox\Versions\*\content\n2r")):
        d = os.path.join(v, "real")
        os.makedirs(d, exist_ok=True)
        for f in PIC.values():
            shutil.copy(os.path.join(GAME, f + ".png"), os.path.join(d, f"{f}_{tag}.png"))
        if family:
            for f in OWN.values():
                shutil.copy(os.path.join(GAME, "../family", f + ".png"), os.path.join(d, f"{f}_{tag}.png"))
        items = {"preview": rd("../preview.luau"), "film": rd("family.film.luau" if family else "../lightning-new/film.luau"), "bolt": out}
        if more:
            items["now"] = src
        if family:
            items["check"] = rd("family.check.luau")
        it = "".join(f'<Item class="ModuleScript" referent="R{i}"><Properties><string name="Name">{k}</string><ProtectedString name="Source">{escape(s)}</ProtectedString></Properties></Item>' for i, (k, s) in enumerate(items.items()))
        open(os.path.join(d, f"v{tag}.rbxmx"), "w", encoding="utf8", newline="\n").write('<roblox version="4">' + it + "</roblox>")
        print(d)
