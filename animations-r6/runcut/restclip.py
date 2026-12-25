"""python restclip.py FRAMEDIR OUT.mp4 STILLS.jpg FFMPEG   KuraiSwordRest: old left, new right, from behind, once at normal speed (30 fps); side and front of the new ones as stills"""
import sys, os, subprocess, cv2, numpy as np
cv2.setNumThreads(2)
d, out, st, ff = sys.argv[1:5]
# label, first old, first new (frame number - 1), length of one view, step, still moments
SH = [('dash into draw cut', 0, 273, 91, 2, (20, 36, 45)), ('execution', 546, 657, 37, 1, (11, 19, 24)), ('big blade 1-5', 768, 1095, 109, 1, (14, 33, 51)), ('big blade heavy', 1422, 1569, 49, 1, (20, 25, 32)),
      ('double swords 1-5', 1716, 1971, 85, 1, (12, 26, 40)), ('run, big blade', 2226, 2301, 25, 1, (4, 10, 16)), ('run, double swords', 2376, 2451, 25, 1, (4, 10, 16))]
W, H = 760, 640
def get(n):
    for k in (0, -1, 1, -2, 2):
        q = f'{d}/{n + k:04d}.jpg'
        if os.path.exists(q): return cv2.imread(q)[10:650, 100:860]
    raise SystemExit(f'no frame {n}')
def put(im, s, x, y, z=.8):
    cv2.putText(im, s, (x, y), 0, z, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (x, y), 0, z, (255, 255, 255), 1, cv2.LINE_AA)
p = subprocess.Popen([ff, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W * 2 + 8}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-threads', '2', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
t = 0; rows = []
for name, a, b, n, step, moments in SH:
    for k in range(0, n, step):
        f = np.zeros((H, W * 2 + 8, 3), np.uint8); f[:, :W] = get(a + 1 + k); f[:, W + 8:] = get(b + 1 + k)
        put(f, 'OLD', 14, 32); put(f, 'NEW', W + 22, 32); put(f, name, 14, H - 16, .6); p.stdin.write(f.tobytes()); t += 1
    r = []
    for v in (1, 2):
        for m in moments: r.append(cv2.resize(get(b + 1 + v * n + m), (380, 320), interpolation=cv2.INTER_AREA))
    r = np.hstack(r); put(r, name + ': side | front', 8, 20, .55); rows.append(r)
p.stdin.close(); print('exit', p.wait(), f'{t / 30:.1f}s'); cv2.imwrite(st, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
