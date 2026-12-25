# The same as pack_code.ps1, for a PC where PowerShell scripts are off. Run it in a normal terminal, not from an app that keeps its own copy of AppData.
# python tools/pack_code.py <name> <file.luau> [more files] -> game:GetObjects("rbxasset://n2r/code/<name>.rbxmx")
import sys, os, glob
from xml.sax.saxutils import escape
name, files = sys.argv[1], sys.argv[2:]
items = "".join(
    f'<Item class="ModuleScript" referent="R{i}"><Properties><string name="Name">{os.path.splitext(os.path.basename(f))[0]}</string>'
    f'<ProtectedString name="Source">{escape(open(f, encoding="utf8").read())}</ProtectedString></Properties></Item>'
    for i, f in enumerate(files, 1))
xml = f'<roblox version="4"><Item class="Folder" referent="R0"><Properties><string name="Name">{name}</string></Properties>{items}</Item></roblox>'
for exe in glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe")):
    d = os.path.join(os.path.dirname(exe), "content", "n2r", "code")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + ".rbxmx")
    open(p, "w", encoding="utf8", newline="\n").write(xml)
    print(p)
