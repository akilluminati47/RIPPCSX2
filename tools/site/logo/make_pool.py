"""The blood under PCSX2's emblem, in the emblem's own floor plane: the five blocks' footprint grown into a pool with a few lobes,
cut to what the stock icon's camera sees (so the pool stays inside the square, a margin in from its edges), plus a few drops.
python make_pool.py <dir with emblem_shapes.json and cam_fit_joint.json>   -> pool.json"""
import json
import math
import random
import sys

import numpy as np
from shapely.affinity import translate
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

D = sys.argv[1]
shapes = json.load(open(D + '/emblem_shapes.json'))
cam = json.load(open(D + '/cam_fit_joint.json'))
rnd = random.Random(1666)

a, e = math.radians(cam['az']), math.radians(cam['el'])
loc = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
d = -loc
r = np.cross(d, [0, 0, 1.0]); r /= np.linalg.norm(r)
u = np.cross(r, d)
ro = math.radians(cam['roll'])
R, U = r * math.cos(ro) + u * math.sin(ro), -r * math.sin(ro) + u * math.cos(ro)
eye = np.array(cam['target']) + cam['dist'] * loc
f = cam['focal_px_at_512']


def floor_point(px, py):
    """The floor (z = 0) point that pixel (px, py) of the 512 square sees."""
    ray = d + R * (px - 256) / f + U * (256 - py) / f
    t = -eye[2] / ray[2]
    p = eye + t * ray
    return p[0], p[1]


def project(x, y):
    q = np.array([x, y, 0.0]) - eye
    z = q @ d
    return 256 + f * (q @ R) / z, 256 - f * (q @ U) / z


MARGIN = 16  # px in from the square's edge (at 512): nothing of the blood reaches it
edge = []
for t in np.linspace(0, 1, 40, endpoint=False):
    edge.append(floor_point(MARGIN + t * (512 - 2 * MARGIN), MARGIN))
for t in np.linspace(0, 1, 40, endpoint=False):
    edge.append(floor_point(512 - MARGIN, MARGIN + t * (512 - 2 * MARGIN)))
for t in np.linspace(0, 1, 40, endpoint=False):
    edge.append(floor_point(512 - MARGIN - t * (512 - 2 * MARGIN), 512 - MARGIN))
for t in np.linspace(0, 1, 40, endpoint=False):
    edge.append(floor_point(MARGIN, 512 - MARGIN - t * (512 - 2 * MARGIN)))
seen = Polygon(edge)

feet = unary_union([translate(Polygon(p['rings'][0]), *cam['offsets'][p['name']]) for p in shapes])
# 11/08 (the user: "keep it from clipping", then "the first example was best pool"): the first render's pool, its outline as it
# was (emblem_blood.py's blob: 6.3 x 6.0 strips, wobble 0.28, seed 7), turned so its lobes reach into the square's open corners
# and as large as fits 16 px inside the square. Wherever an inward lobe would leave a foot dry, the blood fills in under it.
# The emblem keeps the icon's size and place.
inside = seen.buffer(-0.02)
wet = feet.buffer(0.12)


def blob(scale, rot, cx=-0.1, cy=0.1, rx=6.3, ry=6.0, wobble=0.28, n=256, seed=7):
    r_ = random.Random(seed)
    k = [(r_.uniform(0.5, 1.0) * wobble, r_.uniform(0, 6.28), f) for f in (3, 4, 5, 7, 9, 13)]
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + sum(w * math.sin(f * t + p) for w, p, f in k) / len(k)
        out.append((cx + scale * rx * r * math.cos(t + rot), cy + scale * ry * r * math.sin(t + rot)))
    return Polygon(out).buffer(0)


def fits(scale, rot):
    return inside.contains(blob(scale, rot).union(wet))


best = (0.0, 0.0)
for deg in range(0, 360, 3):
    rot = math.radians(deg)
    lo, hi = 0.5, 1.3
    if not fits(lo, rot):
        continue
    for _ in range(18):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fits(mid, rot) else (lo, mid)
    if lo > best[0]:
        best = (lo, rot)
scale, rot = best
pool = blob(scale, rot).union(wet).buffer(0.18, quad_segs=12).buffer(-0.18, quad_segs=12)
if not inside.contains(pool):
    pool = pool.intersection(inside)
print('first pool at %.3f of its size, turned %.0f degrees' % (scale, math.degrees(rot)))
assert pool.contains(feet), 'a foot outside the blood'
drops = []
for i in range(400):
    if len(drops) >= 26:
        break
    x, y = rnd.uniform(seen.bounds[0], seen.bounds[2]), rnd.uniform(seen.bounds[1], seen.bounds[3])
    rad = rnd.uniform(0.05, 0.2)
    c = Point(x, y).buffer(rad, quad_segs=10)
    gap = pool.distance(c)
    if not seen.buffer(-0.12).contains(c) or gap < 0.12 or gap > 1.2 or any(c.distance(o) < 0.15 for o in drops):
        continue
    drops.append(c)

ring = lambda g: [list(map(float, v)) for v in g.exterior.coords[:-1]]
json.dump({'pool': ring(pool), 'drops': [ring(g) for g in drops]}, open(D + '/pool.json', 'w'))
xs, ys = zip(*[project(x, y) for x, y in pool.exterior.coords])
print('pool %.1f sq units, %d drops; in the square x %.0f..%.0f y %.0f..%.0f' % (pool.area, len(drops), min(xs), max(xs), min(ys), max(ys)))
