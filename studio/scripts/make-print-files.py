"""Build fabric-print panels for the five bags. Run from the repo root:
   python3 studio/scripts/make-print-files.py
Same artwork front and back, so one file per bag per size.
Sizes (300 dpi, 10 mm bleed included, key detail 15 mm inside the edge):
  A  320 x 190 mm  for the 280 x 150 mm bag (Havana Spec v1 / Tech Pack v2)
  B  374 x 204 mm  for the 334 x 164 mm bag (spec drawing 01-front, the 33 x 16 cm on the site),
     using the same rule as A: bag size + 20 mm on every side
"""
from PIL import Image, ImageDraw, ImageFilter
import os
I = 'assets/img/'; OUT = 'studio/print/'; DPI = 300
SIZES = {'A_320x190mm_for-28x15cm-bag': (320, 190, 280, 150),
         'B_374x204mm_for-33x16cm-bag': (374, 204, 334, 164)}
# source, horizontal anchor, vertical anchor (0 = keep left/top, 1 = keep right/bottom)
BAGS = {'havana-1958':   ('havana-print.jpg', .5, .75),
        'miami-1959':    ('miami-photograph.jpg', .5, .86),
        'monaco-1964':   ('monaco-photograph.jpg', .5, .62),
        'new-york-1977': ('new-york-print.jpg', .17, .5),
        'tokyo-1995':    ('tokyo-1995_print-file.jpg', .5, .7)}
px = lambda mm: round(mm / 25.4 * DPI)
rows = []
for bag, (src, ax, ay) in BAGS.items():
    im = Image.open(I + src).convert('RGB')
    for tag, (wmm, hmm, bw, bh) in SIZES.items():
        W, H = px(wmm), px(hmm); r = W / H
        cw, ch = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
        x0, y0 = round((im.width - cw) * ax), round((im.height - ch) * ay)
        out = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
        out = out.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        d = OUT + tag; os.makedirs(d + '/proofs', exist_ok=True)
        out.save(f'{d}/{bag}_print_{wmm}x{hmm}mm_300dpi.jpg', quality=95, subsampling=0, dpi=(DPI, DPI))
        # proof: white = finished bag edge, yellow dashes = keep key detail inside
        p = out.copy(); g = ImageDraw.Draw(p)
        mx, my = (W - px(bw)) // 2, (H - px(bh)) // 2
        g.rectangle((mx, my, W - mx, H - my), outline='white', width=6)
        s = px(15)
        for x in range(mx + s, W - mx - s, 60):
            g.line((x, my + s, x + 30, my + s), fill='yellow', width=5); g.line((x, H - my - s, x + 30, H - my - s), fill='yellow', width=5)
        for y in range(my + s, H - my - s, 60):
            g.line((mx + s, y, mx + s, y + 30), fill='yellow', width=5); g.line((W - mx - s, y, W - mx - s, y + 30), fill='yellow', width=5)
        p.resize((1400, round(1400 / r))).save(f'{d}/proofs/{bag}_proof.jpg', quality=85)
        rows.append((tag[0], bag, src, f'{W}x{H}', round(cw / wmm * 25.4)))
for r in rows: print(*r)
