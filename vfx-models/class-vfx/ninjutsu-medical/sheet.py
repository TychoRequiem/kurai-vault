import sys; sys.path.insert(0, sys.argv[1]); import post, cv2, numpy as np
f = sys.argv[1]; P = lambda n: post.png(f + f'/frames/fin/{n:04d}.hdr')
cv2.imwrite(f + '/chakra-pulse-peak.jpg', P(64), [1, 95])
ims = [cv2.resize(P(n), (640, 360), interpolation=cv2.INTER_AREA) for n in (8, 24, 36, 44, 46, 48, 50, 52, 54, 58, 62, 66, 72, 78, 84, 92, 102, 134)]
cv2.imwrite(f + '/chakra-pulse-sheet.jpg', np.vstack([np.hstack(ims[i:i+3]) for i in range(0, 18, 3)]), [1, 90])
