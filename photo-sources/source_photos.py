#!/usr/bin/env python3
"""Source distinct real food photos for Ember & Oak (US restaurant) via Openverse.
Downloads top 2 candidates per item (primary + alternate) to photo-sources/raw/.
Logs sources to photo-sources/sources.json."""
import json, os, sys, time, urllib.request, urllib.parse

RAW = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/raw')
LOG = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/sources.json')
os.makedirs(RAW, exist_ok=True)

ITEMS = [
    # dishes
    ('brisket-plate', 'smoked brisket sliced'),
    ('st-louis-ribs', 'barbecue ribs'),
    ('pulled-pork-sandwich', 'pulled pork sandwich'),
    ('smoked-chicken', 'smoked chicken barbecue'),
    ('smash-burger', 'smash burger'),
    ('bacon-cheeseburger', 'bacon cheeseburger'),
    ('brisket-burger', 'bbq brisket sandwich'),
    ('ribeye-steak', 'ribeye steak grilled'),
    ('grilled-salmon', 'grilled salmon fillet'),
    ('chicken-fried-steak', 'chicken fried steak'),
    ('mac-cheese', 'mac and cheese bowl'),
    ('loaded-fries', 'loaded fries cheese bacon'),
    ('coleslaw', 'coleslaw bowl'),
    ('cornbread', 'cornbread slice'),
    ('sweet-tea', 'iced sweet tea glass'),
    ('craft-lemonade', 'lemonade glass mint'),
    ('vanilla-milkshake', 'vanilla milkshake'),
    ('pecan-pie', 'pecan pie slice'),
    ('sheet-cake', 'chocolate sheet cake slice'),
    ('banana-pudding', 'banana pudding dessert'),
    # hero + deals
    ('hero', 'texas barbecue platter spread'),
    ('deal-feast', 'barbecue feast platter table'),
    ('deal-gameday', 'bbq ribs platter friends'),
    ('deal-two', 'steak dinner plate two'),
    # gallery
    ('gal-smoker', 'bbq smoker grill fire'),
    ('gal-interior', 'barbecue restaurant interior tables'),
    ('gal-slicing', 'slicing smoked brisket'),
    ('gal-burger', 'cheeseburger close up'),
    ('gal-dessert', 'pie dessert table spread'),
    ('gal-shakes', 'milkshakes glasses whipped cream'),
]

HEADERS = {'User-Agent': 'Muse-Portfolio-Sample/1.0 (contact: portfolio demo)'}

def ov_search(query, n=2):
    q = urllib.parse.urlencode({
        'q': query, 'page_size': n, 'license_type': 'commercial',
        'filter_dead': 'false',
    })
    req = urllib.request.Request(f'https://api.openverse.org/v1/images/?{q}', headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    return data.get('results', [])

def download(url, path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r:
        blob = r.read()
    if len(blob) < 8000:
        raise ValueError(f'too small ({len(blob)} B)')
    with open(path, 'wb') as f:
        f.write(blob)
    return len(blob)

def main():
    log = {}
    for slug, query in ITEMS:
        try:
            results = ov_search(query, 2)
        except Exception as e:
            print(f'{slug}: SEARCH FAIL {e}', flush=True)
            log[slug] = {'query': query, 'error': str(e)}
            continue
        entries = []
        for i, res in enumerate(results):
            suffix = '' if i == 0 else '-alt'
            fname = f'{slug}{suffix}.jpg'
            path = os.path.join(RAW, fname)
            try:
                size = download(res['url'], path)
                entries.append({'file': fname, 'bytes': size, 'title': res.get('title'),
                                'license': res.get('license'), 'source': res.get('foreign_landing_url'),
                                'creator': res.get('creator')})
                print(f'{slug}{suffix}: OK {size} B  {res.get("title","")[:60]}', flush=True)
            except Exception as e:
                print(f'{slug}{suffix}: DL FAIL {e}', flush=True)
                entries.append({'file': fname, 'error': str(e), 'title': res.get('title'),
                                'source': res.get('foreign_landing_url')})
        log[slug] = {'query': query, 'results': entries}
        time.sleep(0.3)
    with open(LOG, 'w') as f:
        json.dump(log, f, indent=2)
    print('DONE')

if __name__ == '__main__':
    main()
