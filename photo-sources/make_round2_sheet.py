#!/usr/bin/env python3
"""Contact sheet of round-2 primaries to review."""
import os
from PIL import Image, ImageDraw

RAW = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/raw')
OUT = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/sheets')
os.makedirs(OUT, exist_ok=True)

FILES = ['deal-feast.jpg', 'deal-gameday.jpg', 'grilled-salmon.jpg', 'loaded-fries.jpg',
         'cornbread-alt.jpg', 'craft-lemonade-alt.jpg', 'gal-slicing.jpg', 'gal-burger.jpg',
         'gal-dessert.jpg', 'banana-pudding2.jpg', 'deal-gameday-alt.jpg', 'gal-slicing-alt.jpg']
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
out = os.path.join(OUT, 'round2.jpg')
sheet.save(out, quality=85)
print(out, sheet.size)
