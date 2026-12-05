#!/usr/bin/env python3
"""Prepare final src/assets for Ember & Oak: resize selected raw photos, max 1200w, q82.
Mapping: raw file -> final asset name. Deletes old (Pakistani) assets first."""
import os, glob
from PIL import Image

BASE = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us')
RAW = os.path.join(BASE, 'photo-sources/raw')
ASSETS = os.path.join(BASE, 'src/assets')

MAP = {
    # hero + about + gallery
    'hero-alt.jpg': 'hero.jpg',
    'gal-smoker.jpg': 'about-smoker.jpg',
    'gal-smoker-alt.jpg': 'gal-fire.jpg',
    'gal-dessert.jpg': 'gal-pie.jpg',
    'gal-shakes.jpg': 'gal-drink.jpg',
    'hero.jpg': 'gal-plate.jpg',
    'smoked-chicken.jpg': 'gal-grill.jpg',
    'brisket-plate-alt.jpg': 'gal-brisket.jpg',
    # dishes
    'brisket-plate.jpg': 'brisket-plate.jpg',
    'st-louis-ribs.jpg': 'st-louis-ribs.jpg',
    'pulled-pork-sandwich.jpg': 'pulled-pork-sandwich.jpg',
    'smoked-chicken-alt.jpg': 'smoked-chicken.jpg',
    'smash-burger-alt.jpg': 'smash-burger.jpg',
    'bacon-cheeseburger.jpg': 'bacon-cheeseburger.jpg',
    'brisket-burger.jpg': 'brisket-burger.jpg',
    'ribeye-steak.jpg': 'ribeye-steak.jpg',
    'grilled-salmon.jpg': 'grilled-salmon.jpg',
    'chicken-fried-steak.jpg': 'chicken-fried-steak.jpg',
    'mac-cheese.jpg': 'mac-cheese.jpg',
    'loaded-fries.jpg': 'loaded-fries.jpg',
    'coleslaw-alt.jpg': 'coleslaw.jpg',
    'cornbread-alt.jpg': 'cornbread.jpg',
    'sweet-tea-alt.jpg': 'sweet-tea.jpg',
    'craft-lemonade.jpg': 'craft-lemonade.jpg',
    'vanilla-milkshake.jpg': 'vanilla-milkshake.jpg',
    'pecan-pie.jpg': 'pecan-pie.jpg',
    'sheet-cake.jpg': 'sheet-cake.jpg',
    'banana-pudding-alt.jpg': 'bread-pudding.jpg',
    # deals
    'deal-feast.jpg': 'deal-feast.jpg',
    'deal-gameday-alt.jpg': 'deal-gameday.jpg',
    'deal-two.jpg': 'deal-two.jpg',
}

for f in glob.glob(os.path.join(ASSETS, '*.jpg')):
    os.remove(f)

total = 0
for src_name, dst_name in MAP.items():
    src = os.path.join(RAW, src_name)
    dst = os.path.join(ASSETS, dst_name)
    if not os.path.exists(src):
        print('MISSING:', src_name, '->', dst_name)
        continue
    im = Image.open(src).convert('RGB')
    if im.width > 1200:
        im = im.resize((1200, int(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(dst, quality=82, optimize=True)
    sz = os.path.getsize(dst)
    total += sz
    print(f'{dst_name}: {im.width}x{im.height}  {sz} B  (from {src_name})')
print(f'TOTAL: {total} B across {len(MAP)} files')
