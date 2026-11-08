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


MARGIN = 14  # px in from the square's edge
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
# grown, with lobes: a wobbly radius added to the footprint's buffer, sampled round its centre
base = feet.buffer(0.85, quad_segs=16)
cx, cy = base.centroid.x, base.centroid.y
waves = [(rnd.uniform(0.25, 0.6), rnd.uniform(0, 6.28), k) for k in (2, 3, 5, 7, 11)]
pts = []
for i in range(360):
    th = 2 * math.pi * i / 360
    ray_far = (cx + 30 * math.cos(th), cy + 30 * math.sin(th))
    from shapely.geometry import LineString
    hit = LineString([(cx, cy), ray_far]).intersection(base.exterior)
    if hit.is_empty:
        continue
    hx, hy = (hit.coords[0] if hit.geom_type == 'Point' else max(hit.geoms, key=lambda g: (g.x - cx) ** 2 + (g.y - cy) ** 2).coords[0])
    grow = sum(w * math.sin(k * th + p) for w, p, k in waves) / len(waves) * 1.6
    rr = math.hypot(hx - cx, hy - cy) + max(-0.35, grow)
    pts.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
pool = Polygon(pts).buffer(0.25, quad_segs=12).buffer(-0.25, quad_segs=12).intersection(seen.buffer(-0.05))
pool = pool.buffer(0.3, quad_segs=12).buffer(-0.3, quad_segs=12)
if pool.geom_type != 'Polygon':
    pool = max(pool.geoms, key=lambda g: g.area)

drops = []
for i in range(400):
    if len(drops) >= 26:
        break
    x, y = rnd.uniform(seen.bounds[0], seen.bounds[2]), rnd.uniform(seen.bounds[1], seen.bounds[3])
    rad = rnd.uniform(0.05, 0.2)
    c = Point(x, y).buffer(rad, quad_segs=10)
    gap = pool.distance(c)
    if not seen.buffer(-0.1).contains(c) or gap < 0.12 or gap > 1.6 or any(c.distance(o) < 0.15 for o in drops):
        continue
    drops.append(c)

ring = lambda g: [list(map(float, v)) for v in g.exterior.coords[:-1]]
json.dump({'pool': ring(pool), 'drops': [ring(g) for g in drops]}, open(D + '/pool.json', 'w'))
xs, ys = zip(*[project(x, y) for x, y in pool.exterior.coords])
print('pool %.1f sq units, %d drops; in the square x %.0f..%.0f y %.0f..%.0f' % (pool.area, len(drops), min(xs), max(xs), min(ys), max(ys)))
