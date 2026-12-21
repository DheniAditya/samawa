import sys, numpy as np, cv2, potrace
img = cv2.imread(sys.argv[1], cv2.IMREAD_COLOR)  # BGR
x0,y0,x1,y1 = 300,320,920,950
c = img[y0:y1, x0:x1].astype(int)
S = 3
c = cv2.resize(c.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC).astype(int)
b,g,r = c[...,0],c[...,1],c[...,2]
def dist(col):
    R,G,B = col
    return np.sqrt((r-R)**2+(g-G)**2+(b-B)**2)
navy = dist((0x0B,0x22,0x46)) < 90
gold = dist((0xC9,0xA2,0x5B)) < 70
def trace(mask):
    bm = potrace.Bitmap(~mask)
    p = bm.trace(turdsize=40, alphamax=1.0, opticurve=True, opttolerance=0.3)
    d=[]
    for cur in p:
        s=cur.start_point; d.append(f"M{s.x/S:.1f} {s.y/S:.1f}")
        for seg in cur.segments:
            if seg.is_corner: d.append(f"L{seg.c.x/S:.1f} {seg.c.y/S:.1f}L{seg.end_point.x/S:.1f} {seg.end_point.y/S:.1f}")
            else: d.append(f"C{seg.c1.x/S:.1f} {seg.c1.y/S:.1f} {seg.c2.x/S:.1f} {seg.c2.y/S:.1f} {seg.end_point.x/S:.1f} {seg.end_point.y/S:.1f}")
        d.append("Z")
    return "".join(d)
ys,xs = np.where(navy|gold)
print("bbox", xs.min()/S, ys.min()/S, xs.max()/S, ys.max()/S, file=sys.stderr)
open(sys.argv[2],'w').write(trace(navy)+"\n"+trace(gold)+"\n")
