import cv2,numpy as np
d=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d\ingame\bolt2"+"\\"
cv2.imwrite(d+"hard_all.jpg",np.vstack([cv2.imread(d+"hard_%s.jpg"%k) for k in ("col","foot","arcs","hand")]))
