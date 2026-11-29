"""Check all page routes, fragments, local assets and accessibility IDs."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

DIST = Path(__file__).resolve().parents[1] / 'dist'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, attrs['id']
            self.ids.add(attrs['id'])
        if tag == 'h1':
            self.headings += 1
        for attr in ['src', 'href', 'poster']:
            if attrs.get(attr):
                self.links.append(urlsplit(attrs[attr]))

pages = {}
for path in DIST.rglob('index.html'):
    page = Page()
    markup = path.read_text(encoding='utf8')
    page.feed(markup)
    assert page.headings == 1 and '{{' not in markup, path
    pages[path] = page
for path, page in pages.items():
    for link in page.links:
        if link.scheme or link.netloc:
            continue
        target = DIST / link.path.lstrip('/') if link.path.startswith('/') else path.parent / link.path if link.path else path
        if target.is_dir():
            target /= 'index.html'
        assert target.exists(), (path, target)
        if link.fragment:
            assert link.fragment in pages[target].ids, (path, link)
print(f'Validated internal links, assets and IDs on {len(pages)} pages.')
