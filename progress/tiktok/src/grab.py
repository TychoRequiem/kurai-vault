"""Reads what Studio's own recorder made. grab.py sheet [cols] : contact sheet of the newest recording by slide number (scratch sheet.jpg)
grab.py shot NAME [COUNT] [SKIP] : the last COUNT recordings (after skipping the newest SKIP) joined -> progress/tiktok/bank/NAME.mp4, even 30 fps, 1080x1920, a missed frame filled by optical flow. The strip at the bottom (15 squares) is the frame number."""
import sys, os, glob, subprocess, cv2, numpy as np
C = os.path.expandvars(r'%LOCALAPPDATA%\Roblox\tmp-capture-storage\mcp'); S = os.path.expandvars(r'%TEMP%\claude\s\495601763662\scratchpad'); O = r'C:\Users\matvo\Documents\Claude Game\progress\tiktok\bank'
def newest(): return max(glob.glob(C + r'\*\*.mp4'), key=os.path.getmtime)
def frames(f):
    c = cv2.VideoCapture(f)
    while True:
        ok, a = c.read()
        if not ok: return
        H = a.shape[0]; b = [int(a[H - 13:H - 7, i * 24 + 9:i * 24 + 15].mean() > 127) for i in range(15)]; q = sum(x << i for i, x in enumerate(b[:14]))
        if q and (sum(b)) % 2 == 1: yield q, a[:H - 24]
def cut(a, W=1080, H=1920):
    h, w = a.shape[:2]; cw = min(w, h * W / H); ch = cw * H / W; x, y = int((w - cw) / 2), int((h - ch) / 2)
    return cv2.resize(a[y:y + int(ch), x:x + int(cw)], (W, H), interpolation=cv2.INTER_AREA)
if __name__ == '__main__':
    f = newest(); m = sys.argv[1]
    if m == 'sheet':
        d = {q: cv2.resize(cut(a), (270, 480), interpolation=3) for q, a in frames(f)}; n = max(d); k = int(sys.argv[2]) if len(sys.argv) > 2 else 7; im = []
        for q in range(1, n + 1):
            a = d.get(q, np.zeros((480, 270, 3), np.uint8)); cv2.putText(a, str(q), (8, 28), 0, .9, (0, 255, 255), 2); im.append(a)
        while len(im) % k: im.append(np.zeros((480, 270, 3), np.uint8))
        cv2.imwrite(S + r'\sheet.jpg', np.vstack([np.hstack(im[i:i + k]) for i in range(0, len(im), k)]), [1, 88]); print(n, 'slides', len(d), 'seen')
    else:
        fs = sorted(glob.glob(C + r'\*\*.mp4'), key=os.path.getmtime); cnt, sk = (int(sys.argv[i]) if len(sys.argv) > i else j for i, j in ((3, 1), (4, 0))); d = {q: cut(a) for f in fs[len(fs) - cnt - sk:len(fs) - sk] for q, a in frames(f)}; n = max(d); miss = [q for q in range(1, n + 1) if q not in d]; os.makedirs(O, exist_ok=True); flow = cv2.DISOpticalFlow_create(1)
        for q in miss:
            a = max(x for x in d if x < q) if min(d) < q else min(d); b = min(x for x in d if x > q); t = (q - a) / max(1, b - a); A, B = d[a], d[b]; g = [cv2.cvtColor(x, 6) for x in (A, B)]
            yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32); F = flow.calc(*g, None); G = flow.calc(g[1], g[0], None)
            d[q] = cv2.addWeighted(cv2.remap(A, xx - t * F[..., 0], yy - t * F[..., 1], 1, borderMode=1), 1 - t, cv2.remap(B, xx - (1 - t) * G[..., 0], yy - (1 - t) * G[..., 1], 1, borderMode=1), t, 0)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', O + '\\' + sys.argv[2] + '.mp4'], stdin=subprocess.PIPE)
        for q in range(1, n + 1): p.stdin.write(d[q].tobytes())
        p.stdin.close(); p.wait(); print(sys.argv[2], n, 'frames, filled', len(miss), miss[:12])
        pick = [d[int(q)] for q in np.linspace(1, n, 6)]; cv2.imwrite(S + r'\shot.jpg', np.hstack([cv2.resize(a, (324, 576), interpolation=3) for a in pick]), [1, 90])

