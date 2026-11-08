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
# 11/08 (the user: "its pool isnt round enough under it, keep it from clipping"): a round pool, the smallest circle that holds
# every block's foot with room to spare, its edge only gently wavy, and wholly inside the square: the emblem keeps the icon's size
from shapely import minimum_bounding_circle
circ = minimum_bounding_circle(feet.buffer(0.12))  # the most the square allows: x 27..493 of 512
cx, cy = circ.centroid.x, circ.centroid.y
r0 = math.sqrt(circ.area / math.pi)
waves = [(rnd.uniform(0.4, 1.0), rnd.uniform(0, 6.28), k) for k in (3, 5, 7, 11)]
inside = seen.buffer(-0.02)
pts = []
for i in range(360):
    th = 2 * math.pi * i / 360
    wob = 0.06 * sum(w * math.sin(k * th + p) for w, p, k in waves) / len(waves)
    rr = r0 * (1.0 + max(0.0, wob))  # the wave only adds: every foot stays in the blood
    while rr > r0 and not inside.contains(Point(cx + rr * math.cos(th), cy + rr * math.sin(th))):
        rr -= 0.01  # never past the margin: the wave gives way there
    pts.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
pool = Polygon(pts).buffer(0.08, quad_segs=12).buffer(-0.08, quad_segs=12)
assert pool.contains(feet), 'a foot outside the blood'
assert inside.contains(pool), 'the round pool does not fit the square: the circle itself clips'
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
