# Pictures of family.film.luau -> stills and film. The log of a run (T.log, one line per take) is saved as log.txt in the folder of its frames.
#   family_film.py list  <dir>                                  takes with their length
#   family_film.py strip <dir> <take> <out.jpg> <columns> <x,y,w,h share of the picture or -> <moments...>
#   family_film.py film  <out.mp4> <dir>:<take>:<label>:<from>:<to> ...      real speed twice, then five times slower
# env CROP=x,y,w,h : where the view stands in the Studio window
import sys, os, subprocess, cv2, numpy as np
C = tuple(int(v) for v in os.environ.get("CROP", "136,197,1160,652").split(","))
W, H = 1280, 720


class Take:
    def __init__(s, d, n):
        line = [l for l in open(os.path.join(d, "log.txt"), encoding="utf8").read().splitlines() if ":" in l][int(n)].split()
        s.name, s.src, s.clock, s.d = line[0], line[1], line[2], d
        ms, v = zip(*[(float(a), float(b)) for a, b in (p.split(":") for p in line[3:])])
        F = np.array(sorted(int(f[:-4]) for f in os.listdir(d) if f.endswith(".jpg")))
        F = F[(F + 30 >= ms[0]) & (F + 30 <= ms[-1])]
        g = np.interp(F + 30, ms, v)
        # while the clock stands still only the last picture counts: by then all particles are there
        s.F = {}
        for f, t in zip(F, g):
            s.F[round(float(t), 4)] = int(f)
        s.t = np.array(sorted(s.F))
        s.cache = {}

    def at(s, t):
        i = int(np.clip(np.searchsorted(s.t, t + 0.003) - 1, 0, len(s.t) - 1))
        f = s.F[float(s.t[i])]
        if f not in s.cache:
            if len(s.cache) > 60:
                s.cache.clear()
            im = cv2.imread(os.path.join(s.d, f"{f}.jpg"))[C[1]:C[1] + C[3], C[0]:C[0] + C[2]]
            s.cache[f] = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
        return s.cache[f].copy(), float(s.t[i])


def say(im, txt, x, y, size=0.7):
    cv2.putText(im, txt, (x, y), cv2.FONT_HERSHEY_DUPLEX, size, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(im, txt, (x, y), cv2.FONT_HERSHEY_DUPLEX, size, (255, 255, 255), 1, cv2.LINE_AA)


def cell(take, t, box, w):
    im, g = take.at(t)
    if box:
        x, y, a, b = box
        im = im[int(y * H):int((y + b) * H), int(x * W):int((x + a) * W)]
    im = cv2.resize(im, (w, int(w * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA)
    say(im, f"{g:.2f}", 8, 22, 0.55)
    return im


if __name__ == "__main__":
    a = sys.argv[2:]
    if sys.argv[1] == "list":
        n = 0
        while True:
            try:
                t = Take(a[0], n)
            except IndexError:
                break
            print(n, t.name, t.src, t.clock, len(t.t), "moments", t.t[0], "to", t.t[-1], "largest gap", round(float(np.diff(t.t).max()), 3))
            n += 1
    elif sys.argv[1] == "strip":
        t, n = Take(a[0], a[1]), int(a[3])
        box = None if a[4] == "-" else tuple(float(v) for v in a[4].split(","))
        cells = [cell(t, float(m), box, 640) for m in a[5:]]
        cv2.imwrite(a[2], np.vstack([np.hstack(cells[i:i + n]) for i in range(0, len(cells) // n * n, n)]), [1, 90])
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "50", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-crf", "17", "-movflags", "+faststart", a[0]], stdin=subprocess.PIPE)
        for x in a[1:]:
            d, n, label, t0, t1 = x.rsplit(":", 4)
            take = Take(d, n)
            for sp, rep in ((1.0, 2), (0.2, 1)):
                for _ in range(rep):
                    t = float(t0) if sp == 1 else max(float(t0), -0.1)
                    while t < float(t1):
                        im, _g = take.at(t)
                        say(im, label + (", 5x slower" if sp < 1 else ""), 24, H - 24)
                        p.stdin.write(im.tobytes())
                        t += 0.02 * sp
        p.stdin.close()
        p.wait()
        print(os.path.getsize(a[0]) // 1024, "KB")
