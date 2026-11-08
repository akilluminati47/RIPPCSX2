"""PCSX2's emblem as five blocks of strips on its grid (one unit = one strip), read off PCSX2's app icon after squaring it
up; corners rounded as the icon's are. Writes emblem_shapes.json for emblem_blood.py (Blender cannot import shapely)."""
import json
import sys

from shapely.geometry import box
from shapely.ops import unary_union

R = lambda x0, x1, y0, y1: box(x0, y0, x1, y1)
BLOCKS = [
    ('left_2', [R(-4.25, -0.5, 3.75, 4.75), R(-1.5, -0.5, 1.75, 4.75), R(-4.25, -0.5, 1.75, 2.75), R(-4.25, -3.25, -0.25, 2.75)], (83, 155, 252)),
    ('s', [R(0.25, 4.0, 3.75, 4.75), R(0.25, 1.25, 1.75, 4.75), R(0.25, 4.0, 1.75, 2.75), R(3.0, 4.0, -0.25, 2.75), R(1.75, 4.0, -0.25, 0.75)], (105, 155, 254)),
    ('mid_2', [R(-2.75, 1.0, -0.25, 0.75), R(0.0, 1.0, -2.5, 0.75), R(-2.75, 1.0, -2.5, -1.5), R(-2.75, -1.75, -4.5, -1.5), R(-2.75, 1.0, -4.5, -3.5)], (200, 214, 255)),
    ('block', [R(1.75, 4.0, -4.25, -0.75)], (70, 94, 174)),
    ('bar', [R(-4.25, -3.25, -4.5, -0.75)], (127, 153, 239)),
]
r = 0.24
out = []
for name, rects, col in BLOCKS:
    p = unary_union(rects)
    p = p.buffer(r, join_style='round', quad_segs=8).buffer(-r, join_style='round', quad_segs=8)
    p = p.buffer(-r, join_style='round', quad_segs=8).buffer(r, join_style='round', quad_segs=8)
    for g in getattr(p, 'geoms', [p]):
        out.append({'name': name, 'rgb': col, 'rings': [[list(map(float, v)) for v in g.exterior.coords[:-1]]] +
                    [[list(map(float, v)) for v in ri.coords[:-1]] for ri in g.interiors]})
json.dump(out, open(sys.argv[1], 'w'))
print(len(out), 'pieces')
