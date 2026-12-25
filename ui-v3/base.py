"""Shared pieces + headless render for the UI drafts."""
import os, subprocess, sys, pathlib, shutil, tempfile
D = pathlib.Path(__file__).parent; (D/"screens").mkdir(exist_ok=True); (D/"html").mkdir(exist_ok=True)
CH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CSS = """
@font-face{font-family:Acc;src:url(../t/AccanthisADFStd-Regular.otf)}
@font-face{font-family:Sans;src:url(../t/SourceSansPro-Semibold.ttf)}
@font-face{font-family:Roman;src:url(../t/RomanAntique.otf)}
@font-face{font-family:Bal;src:url(../t/Balthazar-Regular.ttf)}
@font-face{font-family:Fon;src:url(../t/Fondamento-Regular.ttf)}
@font-face{font-family:Hand;src:url(../t/Kalam-Regular.ttf)}
@font-face{font-family:Jos;src:url(../t/JosefinSans-Regular.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;overflow:hidden;position:relative;background:#000;-webkit-font-smoothing:antialiased}
.a{position:absolute}.f{position:absolute;inset:0}
.ink{-webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}
"""
def box(x, y, w, h, style="", inner="", cls=""):
    return f'<div class="a {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>'
def txt(x, y, s, style="", w=None):
    return f'<div class="a" style="left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}white-space:{"normal" if w else "nowrap"};{style}">{s}</div>'
def img(x, y, w, src, style=""):
    return f'<img class="a" src="../t/{src}" style="left:{x}px;top:{y}px;width:{w}px;{style}">'
def ink(x, y, w, h, m, col, style=""):
    return f'<div class="a ink" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;-webkit-mask-image:url(../t/{m}.png);mask-image:url(../t/{m}.png);background:{col};{style}"></div>'
def leaf(x, y, s, col, sw=5, style=""):
    return (f'<svg class="a" style="left:{x}px;top:{y}px;{style}" width="{s}" height="{s}" viewBox="0 0 100 100" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M38 96C44 84 49 72 50 60"/><path d="M50 62C24 60 18 34 34 20 46 10 62 8 76 4 80 24 84 58 50 62Z"/><path d="M50 60C54 46 60 34 68 20"/><path d="M55 44L42 36M60 34L52 26M54 47L68 44"/></svg>')
def page(name, body, css=""):
    p = D/"html"/f"{name}.html"; p.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}{css}</style><body>{body}</body>', encoding="utf-8")
    out = D/"screens"/f"{name}.png"; prof = tempfile.mkdtemp(prefix="uiv3_")
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={prof}", "--window-size=1920,1080", "--force-device-scale-factor=1", "--virtual-time-budget=4000", f"--screenshot={out}", p.as_uri()], capture_output=True, timeout=60)
    shutil.rmtree(prof, ignore_errors=True); print(name, out.exists() and out.stat().st_size//1024, "KB")
def sheet(names, out, w=960):
    from PIL import Image
    ims = [Image.open(D/"screens"/f"{n}.png").convert("RGB").resize((w, w*9//16), Image.LANCZOS) for n in names]
    S = Image.new("RGB", (w, len(ims)*(w*9//16+8)), (0, 0, 0))
    for i, m in enumerate(ims): S.paste(m, (0, i*(w*9//16+8)))
    S.save(D/out, quality=90)
