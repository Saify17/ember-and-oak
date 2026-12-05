#!/usr/bin/env python3
"""Build labelled contact sheets from photo-sources/raw/<slug>.jpg primaries."""
import os
from PIL import Image, ImageDraw

RAW = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/raw')
OUT = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/sheets')
os.makedirs(OUT, exist_ok=True)

SLUGS = [
    'brisket-plate', 'st-louis-ribs', 'pulled-pork-sandwich', 'smoked-chicken',
    'smash-burger', 'bacon-cheeseburger', 'brisket-burger', 'ribeye-steak',
    'grilled-salmon', 'chicken-fried-steak', 'mac-cheese', 'loaded-fries',
    'coleslaw', 'cornbread', 'sweet-tea', 'craft-lemonade', 'vanilla-milkshake',
    'pecan-pie', 'sheet-cake', 'banana-pudding',
    'hero', 'deal-feast', 'deal-gameday', 'deal-two',
    'gal-smoker', 'gal-interior', 'gal-slicing', 'gal-burger', 'gal-dessert', 'gal-shakes',
]

TW, TH, LABEL = 420, 300, 26
COLS = 3

def thumb(path):
    im = Image.open(path).convert('RGB')
    im.thumbnail((TW, TH))
    canvas = Image.new('RGB', (TW, TH), (30, 30, 30))
    canvas.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2))
    return canvas

sheets = []
cur = []
for slug in SLUGS:
    p = os.path.join(RAW, slug + '.jpg')
    if not os.path.exists(p):
        print('MISSING:', slug)
        continue
    try:
        cur.append((slug, thumb(p)))
    except Exception as e:
        print('BAD FILE:', slug, e)
    if len(cur) == 6:
        sheets.append(cur); cur = []
if cur:
    sheets.append(cur)

for i, items in enumerate(sheets):
    rows = (len(items) + COLS - 1) // COLS
    sheet = Image.new('RGB', (COLS * TW, rows * (TH + LABEL)), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for j, (slug, im) in enumerate(items):
        x, y = (j % COLS) * TW, (j // COLS) * (TH + LABEL)
        sheet.paste(im, (x, y))
        d.text((x + 6, y + TH + 5), slug, fill=(0, 0, 0))
    out = os.path.join(OUT, f'sheet{i+1}.jpg')
    sheet.save(out, quality=85)
    print(out, sheet.size)
