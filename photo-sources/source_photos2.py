#!/usr/bin/env python3
"""Re-source rejected/missing photos for Ember & Oak via Openverse."""
import json, os, time, urllib.request, urllib.parse

RAW = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/raw')
LOG = os.path.expanduser('~/workspace/projects/fiverr_portfolio/new_projects/restaurant-us/photo-sources/sources2.json')
os.makedirs(RAW, exist_ok=True)

ITEMS = [
    ('hero', 'smoked brisket board platter'),
    ('deal-feast', 'bbq platter brisket ribs'),
    ('deal-gameday', 'buffalo chicken wings platter'),
    ('grilled-salmon', 'grilled salmon plate restaurant'),
    ('loaded-fries', 'cheese fries bowl'),
    ('cornbread', 'cornbread muffins basket'),
    ('craft-lemonade', 'homemade lemonade glass'),
    ('sheet-cake', 'texas sheet cake'),
    ('gal-slicing', 'carving roast beef board'),
    ('gal-burger', 'gourmet burger restaurant plate'),
    ('gal-dessert', 'apple pie slice plate'),
    ('gal-board', 'barbecue brisket ribs board'),
    ('coleslaw2', 'coleslaw side dish bowl'),
    ('banana-pudding2', 'banana pudding cup whipped cream'),
    ('gal-interior2', 'rustic restaurant dining room empty'),
]

HEADERS = {'User-Agent': 'Muse-Portfolio-Sample/1.0 (contact: portfolio demo)'}

def ov_search(query, n=2):
    q = urllib.parse.urlencode({'q': query, 'page_size': n, 'license_type': 'commercial', 'filter_dead': 'false'})
    req = urllib.request.Request(f'https://api.openverse.org/v1/images/?{q}', headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get('results', [])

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
