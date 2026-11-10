"""RIPPCSX2's mark everywhere stock PCSX2 shows its own: the program's icon (the .exe, the taskbar, every window and
dialog, shortcuts, the setup wizard, Big Picture), the updater's icon, the macOS and Linux icons, and the wordmark in
About and in Big Picture.

    python tools/branding/make_brand.py          (from the repository's root; needs Pillow and fontTools)

Sources: site/assets/rippcsx2-logo-1024.png (the mark: PCSX2's emblem standing in blood, tools/site/logo) and
site/assets/ripps2-sleek-bold.ttf (the wordmark's letters, drawn as paths so no font is needed at run time).

Written:
    pcsx2/windows/AppIcon.ico                  the .exe's icon: Explorer, the taskbar, Alt+Tab
    updater/Windows/updater.ico                the updater's
    pcsx2-qt/resources/icons/AppIcon64.png     every Qt window and dialog (QtHost::GetAppIcon and the .ui files)
    bin/resources/icons/AppIconLarge.png       the setup wizard, Big Picture, Linux (AppImage, Flatpak, shortcuts)
    bin/resources/icons/AppIconLarge.ico       Windows shortcuts made by "Create Shortcut"
    pcsx2/Resources/PCSX2.icns                 the macOS bundle
    pcsx2-qt/resources/icons/PCSX2logo.svg     the wordmark in About
    bin/resources/icons/AppBanner.svg          the wordmark in Big Picture
The file names stay PCSX2's, so nothing that points at them changes.
"""
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
MARK = ROOT / 'site/assets/rippcsx2-logo-1024.png'
FONT = ROOT / 'site/assets/ripps2-sleek-bold.ttf'
WORD, RED_LETTERS = 'RIPPCSX2', 3  # RIP in the blood's red, PCSX2 in the stock wordmark's white
RED, WHITE, EDGE = '#b3121a', '#fff', '#7a7a7a'


def square_mark():
    """The mark cut to the square around what is drawn, so it fills an icon as stock's emblem fills its own."""
    im = Image.open(MARK).convert('RGBA')
    l, t, r, b = im.getbbox()
    side = max(r - l, b - t) + 16
    cx, cy = (l + r) // 2, (t + b) // 2
    out = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    out.alpha_composite(im, (side // 2 - cx, side // 2 - cy))
    return out


def sized(mark, n):
    im = mark.resize((n, n), Image.LANCZOS)
    if n <= 48:  # the small sizes: a little sharper, so the emblem's bars stay apart
        im = im.filter(ImageFilter.UnsharpMask(radius=0.6, percent=90, threshold=0))
    return im


def ico(mark, path, sizes):
    frames = [sized(mark, n) for n in sizes]
    frames[-1].save(path, format='ICO', append_images=frames[:-1], sizes=[(n, n) for n in sizes])


def wordmark(path, height, stroke):
    """RIPPCSX2 as outlines; the view box is the letters' own, with room for the stroke."""
    font = TTFont(FONT)
    glyphs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font['hmtx']
    names = [cmap[ord(ch)] for ch in WORD]
    boxes = []
    for name in names:
        bounds = BoundsPen(glyphs)
        glyphs[name].draw(bounds)
        boxes.append(bounds.bounds)
    low, top = min(b[1] for b in boxes), max(b[3] for b in boxes)
    scale = height / (top - low)
    x, paths, right = -boxes[0][0], [], 0.0
    for n, name in enumerate(names):
        pen = SVGPathPen(glyphs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.') if '.' in '%.2f' % v else '%d' % v)
        # font units go up, SVG's go down: flipped about the letters' top
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x * scale + stroke, top * scale + stroke)))
        paths.append((pen.getCommands(), RED if n < RED_LETTERS else WHITE))
        right = (x + boxes[n][2]) * scale
        x += hmtx[name][0]
    w, h = right + 2 * stroke, height + 2 * stroke
    body = ''.join('<path d="%s" fill="%s"/>' % (d, fill) for d, fill in paths)
    path.write_text('<?xml version="1.0" encoding="UTF-8"?>'
                    '<svg id="RIPPCSX2" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.2f %.2f">'
                    '<g stroke="%s" stroke-width="%g" stroke-linejoin="round" paint-order="stroke">%s</g></svg>\n'
                    % (w, h, EDGE, stroke, body), encoding='utf-8')


def main():
    mark = square_mark()
    ico(mark, ROOT / 'pcsx2/windows/AppIcon.ico', [16, 20, 24, 32, 40, 48, 64, 256])
    ico(mark, ROOT / 'updater/Windows/updater.ico', [16, 20, 24, 32, 40, 48, 64, 256])
    ico(mark, ROOT / 'bin/resources/icons/AppIconLarge.ico', [16, 24, 32, 48, 64, 256])
    sized(mark, 64).save(ROOT / 'pcsx2-qt/resources/icons/AppIcon64.png', optimize=True)
    sized(mark, 512).save(ROOT / 'bin/resources/icons/AppIconLarge.png', optimize=True)
    sized(mark, 1024).save(ROOT / 'pcsx2/Resources/PCSX2.icns', format='ICNS')
    wordmark(ROOT / 'pcsx2-qt/resources/icons/PCSX2logo.svg', 33.0, 0.75)
    wordmark(ROOT / 'bin/resources/icons/AppBanner.svg', 318.0, 5.0)
    print('RIPPCSX2 brand files written')


if __name__ == '__main__':
    main()
