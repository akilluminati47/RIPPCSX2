"""A photo and the render through its solved camera, the same crops stacked (photo above), brightened alike.
photo_vs_render.py photo render out gain name:x0:y0:x1:y1:scale ...  (boxes in half-size render pixels; the photo is scaled to match)"""
import sys
from PIL import Image, ImageEnhance, ImageDraw
ph_path, rd_path, out, gain = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
rd = Image.open(rd_path).convert('RGBA')
bg = Image.new('RGBA', rd.size, (255, 255, 255, 255))
bg.alpha_composite(rd)
rd = bg.convert('RGB')
ph = Image.open(ph_path).convert('RGB').resize(rd.size, Image.LANCZOS)
tiles = []
for spec in sys.argv[5:]:
    name, x0, y0, x1, y1, s = spec.split(':')
    box = tuple(int(v) for v in (x0, y0, x1, y1))
    s = float(s)
    size = (int((box[2] - box[0]) * s), int((box[3] - box[1]) * s))
    a = ImageEnhance.Brightness(ph.crop(box)).enhance(gain).resize(size, Image.LANCZOS)
    b = ImageEnhance.Brightness(rd.crop(box)).enhance(gain).resize(size, Image.LANCZOS)
    t = Image.new('RGB', (size[0], size[1] * 2 + 18), (255, 0, 255))
    t.paste(a, (0, 0))
    t.paste(b, (0, size[1] + 18))
    ImageDraw.Draw(t).text((4, size[1] + 3), name + ': photo above, model below', fill=(0, 0, 0))
    tiles.append(t)
W = sum(t.width for t in tiles) + 6 * (len(tiles) - 1)
o = Image.new('RGB', (W, max(t.height for t in tiles)), (255, 0, 255))
x = 0
for t in tiles:
    o.paste(t, (x, 0))
    x += t.width + 6
o.save(out)
print(out, o.size)
