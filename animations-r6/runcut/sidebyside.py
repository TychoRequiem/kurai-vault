"""python sidebyside.py FRAMEDIR DASHFRAMEDIR OUT.mp4 FFMPEG   old left, new right: every camera at normal speed, then at 30 % (frames from pick.py / film2.luau)"""
import sys, os, subprocess, cv2, numpy as np
cv2.setNumThreads(2)
d1, d2, out, ff = sys.argv[1:5]
# label, first old, first new (frame number - 1), length
SH = [('combo, behind', 0, 190, 190), ('combo, side', 380, 570, 190), ('combo, front', 760, 950, 190), ('running cut, behind', 1140, 1279, 139), ('running cut, side', 1418, 1557, 139)]
SH = [(d1, *x) for x in SH] + [(d2, *x) for x in [('sword run + dash, behind (old = Sand now)', 0, 103, 103), ('sword run + dash, side (old = Sand now)', 206, 309, 103), ('sword run + dash, front (old = Sand now)', 412, 515, 103), ('air dash, behind (old = Sand now)', 618, 733, 115), ('air dash, side (old = Sand now)', 848, 963, 115)]]
W, H = 760, 640
p = subprocess.Popen([ff, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W * 2 + 8}x{H}', '-r', '60', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-threads', '2', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def get(d, n):
    for k in (0, -1, 1):
        q = f'{d}/{n + k:04d}.jpg'
        if os.path.exists(q): return cv2.imread(q)[10:650, 100:860]
    raise SystemExit(f'no frame {n}')
def put(im, s, x, y, z=.8):
    cv2.putText(im, s, (x, y), 0, z, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (x, y), 0, z, (255, 255, 255), 1, cv2.LINE_AA)
t = 0
for d, name, a, b, n in SH:
    for slow in (False, True):
        i = 0.0; print(f'{t / 60:.2f}s {name}{" slow" if slow else ""}')
        while i < n - 1:
            k = int(i); f = np.zeros((H, W * 2 + 8, 3), np.uint8); f[:, :W] = get(d, a + 1 + k); f[:, W + 8:] = get(d, b + 1 + k)
            put(f, 'OLD', 14, 32); put(f, 'NEW', W + 22, 32); put(f, name + (' (30 % speed)' if slow else ''), 14, H - 16, .6)
            p.stdin.write(f.tobytes()); t += 1; i += .3 if slow else 1
p.stdin.close(); print('exit', p.wait(), f'{t / 60:.1f}s')
