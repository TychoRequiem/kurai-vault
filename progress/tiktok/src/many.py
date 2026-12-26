"""many.py NAME1 NAME2 ... : the newest recordings, in the order they were filmed, one per name; look sheet in scratch sheet.jpg"""
import sys, subprocess, shutil, cv2, numpy as np; import grab as g
n = sys.argv[1:]; im = []
for i, x in enumerate(n):
    print(subprocess.run([sys.executable, g.__file__, 'shot', x, '1', str(len(n) - 1 - i)], capture_output=True, text=True).stdout.strip()); im.append(cv2.resize(cv2.imread(g.S + r'\shot.jpg'), None, fx=.62, fy=.62, interpolation=3))
k = (len(im) + 1) // 2; im += [im[0] * 0] * (2 * k - len(im)); cv2.imwrite(g.S + r'\sheet.jpg', np.vstack([np.hstack([im[2 * i], im[2 * i + 1]]) for i in range(k)]), [1, 88])
