#!/usr/bin/env python3
"""Contact sheet of alternate candidates to review."""
import os
from PIL import Image, ImageDraw

RAW = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/raw')
OUT = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/sheets')
os.makedirs(OUT, exist_ok=True)

FILES = ['smash-burger-alt.jpg', 'coleslaw-alt.jpg', 'sheet-cake-alt.jpg',
         'banana-pudding-alt.jpg', 'gal-interior-alt.jpg', 'gal-smoker-alt.jpg',
         'sweet-tea-alt.jpg', 'grilled-salmon-alt.jpg', 'deal-two-alt.jpg',
         'smoked-chicken-alt.jpg', 'brisket-plate-alt.jpg', 'chicken-fried-steak-alt.jpg']
TW, TH, LABEL = 420, 300, 26
COLS = 3

def thumb(path):
    im = Image.open(path).convert('RGB')
    im.thumbnail((TW, TH))
    canvas = Image.new('RGB', (TW, TH), (30, 30, 30))
    canvas.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2))
    return canvas

items = []
for f in FILES:
    p = os.path.join(RAW, f)
    if not os.path.exists(p):
        print('MISSING:', f); continue
    try:
        items.append((f.replace('.jpg', ''), thumb(p)))
    except Exception as e:
        print('BAD:', f, e)

rows = (len(items) + COLS - 1) // COLS
sheet = Image.new('RGB', (COLS * TW, rows * (TH + LABEL)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for j, (slug, im) in enumerate(items):
    x, y = (j % COLS) * TW, (j // COLS) * (TH + LABEL)
    sheet.paste(im, (x, y))
    d.text((x + 6, y + TH + 5), slug, fill=(0, 0, 0))
out = os.path.join(OUT, 'alts.jpg')
sheet.save(out, quality=85)
print(out, sheet.size)
