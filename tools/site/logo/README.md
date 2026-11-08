# RIPPCSX2's mark

PCSX2's own emblem at its app icon's exact angle and framing, standing in a pool of blood on the same floor.
Blender 5.1, Cycles. Run from this folder.

1. `emblem_shapes.py emblem_shapes.json`: the five blocks in plan, one unit = one strip (needs shapely).
2. `fit_cam.py`, then `fit_persp.py`, then `fit_joint.py`, each `emblem_shapes.json ../../../bin/resources/icons/AppIconLarge.png .`:
   the icon's camera, fitted to its silhouette. The icon is a perspective render: orthographic tops out at IoU 0.77,
   perspective at 0.91, and with each piece nudged up to 0.11 of a strip, 0.93 (`cam_fit_joint.json`: azimuth 236.0,
   elevation 50.1, roll -10.2, 25.6 strips away, a 67.8 mm lens on a 36 mm sensor, blocks 0.72 of a strip tall).
3. `sample_colors.py . <png>`: each piece's top and side colour through that camera (`colors.json`, from the icon).
4. `make_pool.py .`: the first render's pool outline (6.3 x 6.0 strips, wobble 0.28, seed 7), turned so its lobes reach
   the square's open corners and as large as fits 16 px inside the square (at 512); blood fills in under any foot an inward
   lobe would leave dry. The emblem keeps the icon's size and place.
5. `blender -b --python logo_stock.py -- <out.png> 1024 192`. With `check` it renders the blocks alone, flat, to lay
   over the icon's mask (0.928 against the fit's 0.930). `top_lift.json` lifts each top in its own hue until it
   measures as the icon's, within 5 levels.

The site's favicon set and `site/assets/rippcsx2-logo*.png` are cut from the 1024 render.
