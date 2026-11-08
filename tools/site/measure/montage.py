"""Several gridded crops of one photo side by side, for reading corners and features off in the photo's own pixels.
montage.py photo out.png scale step gain name:x0:y0:x1:y1 ...   (x1 and y1 are absolute pixels, not sizes)"""
import os
import subprocess
import sys
from PIL import Image, ImageDraw
src, out, scale, step, gain = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
here = os.path.dirname(os.path.abspath(__file__))
tiles = []
for spec in sys.argv[6:]:
    name, x0, y0, x1, y1 = spec.split(':')
    t = out + '.' + name + '.png'
    r = subprocess.run([sys.executable, os.path.join(here, 'gridcrop.py'), src, t, x0, y0, x1, y1, scale, step, gain], capture_output=True, text=True)
    if r.returncode:
        sys.exit('%s: %s' % (spec, r.stderr.strip().splitlines()[-1]))
    im = Image.open(t)
    ImageDraw.Draw(im).text((4, im.height - 14), name, fill=(0, 255, 0))
    tiles.append(im)
W = sum(t.width for t in tiles) + 6 * (len(tiles) - 1)
H = max(t.height for t in tiles)
o = Image.new('RGB', (W, H), (255, 0, 255))
x = 0
for t in tiles:
    o.paste(t, (x, 0))
    x += t.width + 6
o.save(out)
print(out, o.size)
