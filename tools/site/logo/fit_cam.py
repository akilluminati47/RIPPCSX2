"""Fit an orthographic camera (azimuth, elevation, roll, scale, centre) and the blocks' height to PCSX2's app icon: the extruded
emblem's silhouette against the icon's alpha mask, overlap maximised. Writes cam_fit.json and an overlay for checking.
python fit_cam.py <emblem_shapes.json> <AppIconLarge.png> <out dir>"""
import json
import math
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy.optimize import minimize

shapes = json.load(open(sys.argv[1]))
stock = np.array(Image.open(sys.argv[2]).convert('RGBA'))
OUT = sys.argv[3]
SS = 2  # supersampling
N = 512 * SS
target = np.array(Image.fromarray(stock[:, :, 3]).resize((N, N), Image.NEAREST)) > 128
print('pieces with holes:', sum(1 for p in shapes if len(p['rings']) > 1))


def basis(az, el, roll):
    loc = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    d = -loc
    r = np.cross(d, [0, 0, 1.0]); r /= np.linalg.norm(r)
    u = np.cross(r, d)
    cr, sr = math.cos(roll), math.sin(roll)
    return r * cr + u * sr, -r * sr + u * cr


def project(p, R, U, s, cx, cy):
    return (cx + s * (p @ R)) * SS, (cy - s * (p @ U)) * SS


def mask(params):
    az, el, roll, s, cx, cy, H = params
    R, U = basis(math.radians(az), math.radians(el), math.radians(roll))
    img = Image.new('L', (N, N), 0)
    dr = ImageDraw.Draw(img)
    holes = []
    for piece in shapes:
        for k, ring in enumerate(piece['rings']):
            P = np.array([[x, y, 0.0] for x, y in ring])
            T = P + [0, 0, H]
            bx, by = project(P, R, U, s, cx, cy)
            tx, ty = project(T, R, U, s, cx, cy)
            if k == 0:
                dr.polygon(list(zip(bx, by)), fill=255)
                dr.polygon(list(zip(tx, ty)), fill=255)
                n = len(P)
                for i in range(n):
                    j = (i + 1) % n
                    dr.polygon([(bx[i], by[i]), (bx[j], by[j]), (tx[j], ty[j]), (tx[i], ty[i])], fill=255)
            else:
                holes.append((bx, by, tx, ty))
    m = np.array(img) > 127
    for bx, by, tx, ty in holes:  # a hole shows only where both its top and bottom openings overlap
        a = Image.new('L', (N, N), 0); ImageDraw.Draw(a).polygon(list(zip(bx, by)), fill=255)
        b = Image.new('L', (N, N), 0); ImageDraw.Draw(b).polygon(list(zip(tx, ty)), fill=255)
        m &= ~((np.array(a) > 127) & (np.array(b) > 127))
    return m


def loss(params):
    m = mask(params)
    inter = (m & target).sum()
    return 1.0 - inter / float((m | target).sum())


best = None
for az in (225.0, 45.0, 135.0, 315.0):
    x0 = [az, 43.4, 0.0, 48.0, 256.0, 262.0, 0.62]
    r = minimize(loss, x0, method='Nelder-Mead', options={'maxiter': 900, 'xatol': 1e-3, 'fatol': 1e-6,
                                                          'initial_simplex': None})
    print('start az %5.1f -> IoU %.4f' % (az, 1 - r.fun), np.round(r.x, 3))
    if best is None or r.fun < best.fun:
        best = r
# polish from the best
r = minimize(loss, best.x, method='Nelder-Mead', options={'maxiter': 1500, 'xatol': 1e-4, 'fatol': 1e-7})
az, el, roll, s, cx, cy, H = r.x
print('FIT IoU %.4f  az %.3f el %.3f roll %.3f scale %.3f px/unit centre (%.2f, %.2f) height %.4f' % (1 - r.fun, az, el, roll, s, cx, cy, H))
json.dump({'iou': 1 - r.fun, 'az': az, 'el': el, 'roll': roll, 'scale_px_per_unit_at_512': s, 'cx': cx, 'cy': cy, 'height': H},
          open(OUT + '/cam_fit.json', 'w'), indent=1)
m = mask(r.x)
ov = np.zeros((N, N, 3), np.uint8)
ov[..., 0] = target * 255
ov[..., 1] = m * 255
Image.fromarray(ov).resize((512, 512), Image.LANCZOS).save(OUT + '/fit_overlay.png')
