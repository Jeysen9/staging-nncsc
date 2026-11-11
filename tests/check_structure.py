"""Quick standard-library checks for generated HTML files.
Run from project root: python tests/check_structure.py
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1] / 'dist'
EXPECTED = ['index.html', 'home-2/index.html', 'nncsc-overview/index.html', 'competition-teams/index.html', 'competition-rules/index.html', 'register/index.html', 'team-members/index.html', 'contact-us/index.html']

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.duplicates=[]; self.routes=[]; self.h1=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='h1':self.h1+=1
        if 'id' in attrs:
            if attrs['id'] in self.ids:self.duplicates.append(attrs['id'])
            self.ids.add(attrs['id'])
        if tag in ('a','script','link'):
            url=attrs.get('href',attrs.get('src',''))
            if url and not url.startswith(('http:','https:','mailto:','tel:','#','data:')):
                self.routes.append(url)

for relative in EXPECTED:
    path=ROOT/relative
    assert path.is_file(),f'Missing {relative}'
    inspect=Inspect();inspect.feed(path.read_text(encoding='utf8'))
    assert inspect.h1==1,f'Incorrect H1 count: {relative}'
    assert not inspect.duplicates, f'Duplicate IDs: {relative}'
    for url in inspect.routes:
        target=(path.parent/urlsplit(url).path).resolve()
        assert target.exists(), f'Missing local link {relative}: {url}'
    print(f'PASS {relative}')
print('All 8 generated page structures pass checks.')
