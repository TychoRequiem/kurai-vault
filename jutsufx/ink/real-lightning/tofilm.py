# tofilm.py <framesdir> <out.mp4> "<label>|ms0 strike hold slow" ... : takes of ../lightning-new/film.luau -> each at real speed (twice), then five times slower
# env CROP=x,y,w,h (Studio window laid out differently), END=seconds after the strike (thunderbolt-aftermath: END 1.65; camera T.film: eye 5,9,6 to 0,9,-25)
import sys, os, subprocess, cv2, numpy as np
d, out = sys.argv[1:3]
C, W, H = tuple(int(v) for v in os.environ.get("CROP", "136,197,1160,652").split(",")), 1280, 720
END = float(os.environ.get("END", "0"))
F = sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg"))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "50", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-crf", "17", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for a in sys.argv[3:]:
    name, n = a.split("|")
    ms0, z, hold, S = [float(x) for x in n.split()]
    G = []
    for f in F:
        r = f + 30 - ms0 - z
        if 0 < r < hold:
            continue
        g = (r if r <= 0 else r - hold) / 1000 / S
        if -0.75 <= g <= (END or 1.45) + 0.03:
            G.append((g, f))
    k = np.array([g for g, _ in G])
    print(name, len(G), "largest gap", round(float(np.diff(k).max()), 3))
    cache = {}
    for sp, txt, rep in ((1.0, "real speed", 2), (0.2, "5x slower", 1)):
        for _ in range(rep):
            t = -0.6 if sp == 1 else -0.15
            while t < (END or (1.45 if sp == 1 else 1.0)):
                i = int(np.clip(np.searchsorted(k, t + 0.003) - 1, 0, len(k) - 1))
                if i not in cache:
                    im = cv2.imread(os.path.join(d, f"{G[i][1]}.jpg"))[C[1]:C[1] + C[3], C[0]:C[0] + C[2]]
                    cache[i] = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
                im = cache[i].copy()
                cv2.putText(im, f"{name}, {txt}", (24, H - 24), cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 0, 0), 4, cv2.LINE_AA)
                cv2.putText(im, f"{name}, {txt}", (24, H - 24), cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 1, cv2.LINE_AA)
                p.stdin.write(im.tobytes())
                t += 0.02 * sp
p.stdin.close()
p.wait()
print(os.path.getsize(out) // 1024, "KB")
