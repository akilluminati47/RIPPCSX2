"""Each piece's top and side colour in PCSX2's icon, through the fitted camera: the median of the pixels its top face covers
(shrunk in from the edges) and of its sides (silhouette minus top)."""
import json, math, sys
import numpy as np
from PIL import Image, ImageDraw
from shapely.geometry import Polygon
from shapely.affinity import translate
D = sys.argv[1]
shapes = json.load(open(D + '/emblem_shapes.json')); cam = json.load(open(D + '/cam_fit_joint.json'))
img = np.array(Image.open(sys.argv[2]).convert('RGBA')).astype(float)
a, e = math.radians(cam['az']), math.radians(cam['el'])
loc = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)]); d = -loc
r = np.cross(d, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, d); ro = math.radians(cam['roll'])
R, U = r * math.cos(ro) + u * math.sin(ro), -r * math.sin(ro) + u * math.cos(ro)
eye = np.array(cam['target']) + cam['dist'] * loc; f = cam['focal_px_at_512']; H = cam['height']
def proj(x, y, z):
    q = np.array([x, y, z]) - eye; zz = q @ d
    return 256 + f * (q @ R) / zz, 256 - f * (q @ U) / zz
def poly_mask(pts):
    m = Image.new('L', (512, 512), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return np.array(m) > 127
out = {}
for p in shapes:
    g = translate(Polygon(p['rings'][0]), *cam['offsets'][p['name']])
    top = poly_mask([proj(x, y, H) for x, y in g.buffer(-0.18).exterior.coords])
    topfull = poly_mask([proj(x, y, H) for x, y in g.exterior.coords])
    sil = topfull.copy()
    for z in np.linspace(0, H, 12):
        sil |= poly_mask([proj(x, y, z) for x, y in g.exterior.coords])
    side = sil & ~poly_mask([proj(x, y, H) for x, y in g.buffer(0.08).exterior.coords]) & (img[..., 3] > 200)
    tc = np.median(img[top & (img[..., 3] > 200)][:, :3], axis=0); sc = np.median(img[side][:, :3], axis=0)
    out[p['name']] = {'top': [int(v) for v in tc], 'side': [int(v) for v in sc], 'top_px': int(top.sum()), 'side_px': int(side.sum())}
    print(p['name'], out[p['name']])
json.dump(out, open(D + '/colors.json', 'w'), indent=1)
