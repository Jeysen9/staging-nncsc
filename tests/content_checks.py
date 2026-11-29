"""Check the photo catalogue, gallery output and official-page copy anchors."""
import json
from html import unescape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
catalogue = json.loads((ROOT / 'src/content/editions.json').read_text())
anchors = json.loads((ROOT / 'tests/official_copy.json').read_text())
normalize = lambda value: ''.join(c for c in value.casefold() if c.isalnum())
for route, phrases in anchors.items():
    page = (ROOT / 'dist' / route / 'index.html').read_text()
    plain = normalize(unescape(re.sub(r'<[^>]+>', ' ', page)))
    for phrase in phrases:
        assert normalize(phrase) in plain, (route, phrase[:60])
for ed in catalogue:
    year = str(ed['year'])
    gallery = (ROOT / 'dist/gallery' / year / 'index.html').read_text()
    for photo in ed['photos']:
        assert photo['file'] in gallery and photo['alt'] and photo['credit']
        assert photo['source'].startswith('https://')
        assert (ROOT / 'dist/assets/images/gallery' / year / photo['file']).is_file()
print('Verified official copy anchors and all catalogue photos.')
