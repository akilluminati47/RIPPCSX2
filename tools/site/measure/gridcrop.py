"""Crop a photo region, scale it, and draw a labelled pixel grid in the photo's own coordinates, for reading points off."""
import sys
from PIL import Image, ImageDraw, ImageEnhance
src, out, x0, y0, x1, y1, scale, step = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7]), float(sys.argv[7]), int(sys.argv[8])
gain = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0
im = Image.open(src).convert('RGB').crop((x0, y0, x1, y1))
if gain != 1.0:
    im = ImageEnhance.Brightness(im).enhance(gain)
im = im.resize((int((x1 - x0) * scale), int((y1 - y0) * scale)), Image.LANCZOS)
d = ImageDraw.Draw(im)
for x in range((x0 // step + 1) * step, x1, step):
    X = (x - x0) * scale
    d.line([(X, 0), (X, im.height)], fill=(255, 60, 60) if x % (step * 5) == 0 else (120, 40, 40))
    if x % (step * 5) == 0:
        d.text((X + 2, 2), str(x), fill=(255, 255, 0))
for y in range((y0 // step + 1) * step, y1, step):
    Y = (y - y0) * scale
    d.line([(0, Y), (im.width, Y)], fill=(60, 200, 255) if y % (step * 5) == 0 else (30, 80, 110))
    if y % (step * 5) == 0:
        d.text((2, Y + 2), str(y), fill=(255, 255, 0))
im.save(out)
print(out, im.size)
