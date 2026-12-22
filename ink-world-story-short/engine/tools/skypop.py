#!/usr/bin/env python3
"""skypop.py frames/ | film.mp4 : finds places where the top 30 % of the picture (sky, roofs) jumps for one step while the frames before and after are calm.
A dissolve hides such a jump from the flash and hard-cut checks. A fast camera move or a prop dropping in can trigger it: look at the frame and its neighbours."""
import cv2, sys, glob, numpy as np
def frames(p):
    if p.endswith('.mp4'):
        c = cv2.VideoCapture(p)
        while True:
            ok, f = c.read()
            if not ok: return
            yield cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
    else:
        for n in sorted(glob.glob(p + '/f*.jpg')): yield cv2.imread(n, cv2.IMREAD_REDUCED_COLOR_4)
P = []; q = None
for f in frames(sys.argv[1]):
    g = f[:int(f.shape[0] * .3)].astype(np.int16)
    if q is not None: P.append(float((np.abs(g - q).max(2) > 28).mean()))
    q = g
o = []
for k in range(3, len(P) - 3):
    m = max(np.sort(P[k - 3:k])[1], np.sort(P[k + 1:k + 4])[1])
    if P[k] > .02 and P[k] > 2.2 * m + .01: o.append(k + 1)
print(len(o), 'sky jumps', o)
