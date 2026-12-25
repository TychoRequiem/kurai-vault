"""frames of tools/film.ps1 + the log of ClothMotionFilm.luau -> film and contact sheet.
python tofilm.py <frames dir> <tag in the Studio log> <out.mp4> [crop w:h:x:y] [fps]
The log: print("CLOTHFILM <tag> 1 ms|2 ms|...") in Studio; read from the newest Roblox log that has the tag."""
import glob, os, re, subprocess, sys
frames, tag, out = sys.argv[1:4]
crop = sys.argv[4] if len(sys.argv) > 4 else '1188:668:118:200'
fps = sys.argv[5] if len(sys.argv) > 5 else '30'
log = []
for f in sorted(glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Roblox\logs\*Studio*')), key=os.path.getmtime, reverse=True)[:6]:
    t = open(f, errors='ignore').read()
    parts = re.findall(r'CLOTHFILM ' + re.escape(tag) + r' ([^\r\n]+)', t)
    if parts:
        seen = []
        for p in parts:
            for x in p.split('|'):
                a = x.split()
                if len(a) >= 2 and (a[0].isdigit() or a[0] == 'end') and (a[0], int(a[1])) not in seen: seen.append((a[0], int(a[1])))
        log = seen
        break
assert log, 'no log for ' + tag
shots = sorted(int(os.path.splitext(f)[0]) for f in os.listdir(frames) if f.endswith('.jpg'))
lst, missing = [], []
for (n, ms), (_, end) in zip(log, log[1:]):
    mine = [s for s in shots if ms + 90 <= s < end - 5]  # a shot is named by the moment it began; the picture is of a little later
    if mine: lst.append(mine[-1])
    else: missing.append(n)
print(len(log) - 1, 'pictures,', len(lst), 'found, missing', missing[:40], len(missing))
txt = os.path.join(os.path.dirname(os.path.abspath(frames)), tag + '.txt')
with open(txt, 'w') as f:
    for s in lst: f.write("file '%s'\nduration %.5f\n" % (os.path.join(frames, '%d.jpg' % s).replace('\\', '/'), 1 / float(fps)))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', txt, '-vf', f'crop={crop},scale=1280:720:flags=lanczos,fps={fps}', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
