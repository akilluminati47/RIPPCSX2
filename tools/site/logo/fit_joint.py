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


def project(p, R, U, D, f, cam):
    q = p - cam
    depth = q @ DIR
    return (256 + f * (q @ R) / depth) * SS, (256 - f * (q @ U) / depth) * SS


def mask(params):
    az, el, roll, D, f, tx, ty, H = params[:8]
    offs = params[8:]
    global DIR
    a, e = math.radians(az), math.radians(el)
    loc = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    DIR = -loc
    cam = np.array([tx, ty, 0.0]) + D * loc
    R, U = basis(a, e, math.radians(roll))
    img = Image.new('L', (N, N), 0)
    dr = ImageDraw.Draw(img)
    holes = []
    for pi, piece in enumerate(shapes):
        ox, oy = (offs[2 * pi], offs[2 * pi + 1]) if len(offs) else (0.0, 0.0)
        for k, ring in enumerate(piece['rings']):
            P = np.array([[x + ox, y + oy, 0.0] for x, y in ring])
            T = P + [0, 0, H]
            bx, by = project(P, R, U, D, f, cam)
            tx, ty = project(T, R, U, D, f, cam)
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


prev = json.load(open(OUT + '/cam_fit_persp.json'))
x0 = np.array([prev['az'], prev['el'], prev['roll'], prev['dist'], prev['focal_px_at_512'], prev['target'][0], prev['target'][1], prev['height']] + [0.0] * (2 * len(shapes)))
STEP = np.array([1.0, 1.0, 1.0, 3.0, 40.0, 0.1, 0.1, 0.03] + [0.08] * (2 * len(shapes)))
r = None
for rnd in range(3):
    simplex = [x0] + [x0 + np.eye(len(x0))[i] * STEP[i] for i in range(len(x0))]
    r = minimize(loss, x0, method='Nelder-Mead', options={'maxiter': 6000, 'xatol': 1e-5, 'fatol': 1e-8, 'initial_simplex': simplex})
    print('round', rnd, 'IoU %.4f' % (1 - r.fun), flush=True)
    x0 = r.x
    STEP = STEP * 0.4
az, el, roll, D, f, tx, ty, H = r.x[:8]
offs = r.x[8:]
print('FIT IoU %.4f  az %.3f el %.3f roll %.3f dist %.3f focal %.2f px@512 target (%.3f, %.3f) height %.4f' % (1 - r.fun, az, el, roll, D, f, tx, ty, H))
for i, p in enumerate(shapes):
    print('  %-7s offset (%+.3f, %+.3f)' % (p['name'], offs[2 * i], offs[2 * i + 1]))
json.dump({'iou': 1 - r.fun, 'az': az, 'el': el, 'roll': roll, 'dist': D, 'focal_px_at_512': f, 'target': [tx, ty, 0.0], 'height': H,
           'offsets': {p['name']: [offs[2 * i], offs[2 * i + 1]] for i, p in enumerate(shapes)}},
          open(OUT + '/cam_fit_joint.json', 'w'), indent=1)
m = mask(r.x)
ov = np.zeros((N, N, 3), np.uint8)
ov[..., 0] = target * 255
ov[..., 1] = m * 255
Image.fromarray(ov).resize((512, 512), Image.LANCZOS).save(OUT + '/fit_overlay_joint.png')
