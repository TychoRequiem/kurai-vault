import cv2, sys, os, numpy as np
"""python rows.py DIR OUT.jpg STEP label:first:from:to ...   one row per shot (split at 9), every STEPth frame"""
d, out, st = sys.argv[1], sys.argv[2], int(sys.argv[3]); R = []
def g(n):
    for k in (0, 1, -1, 2, -2):
        p = f'{d}/{n + k:04d}.jpg'
        if os.path.exists(p): return cv2.imread(p)
    return np.zeros((716, 960, 3), np.uint8)
for a in sys.argv[4:]:
    l, b, f, t = a.split(':'); r = []
    for i in range(int(f), int(t), st):
        im = cv2.resize(g(int(b) + 1 + i)[40:640, 180:780], (218, 218), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{l} {i / 60:.2f}', (5, 15), 0, .45, (255, 255, 255), 1, cv2.LINE_AA); r.append(im)
    while len(r) % 9: r.append(np.zeros_like(r[0]))
    R += [np.hstack(r[k:k + 9]) for k in range(0, len(r), 9)]
cv2.imwrite(out, np.vstack(R), [cv2.IMWRITE_JPEG_QUALITY, 88])
