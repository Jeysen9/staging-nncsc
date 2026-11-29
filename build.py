"""Generate the static site. Edit src/ and public/ and rebuild with Python 3."""
from pathlib import Path
from shutil import copytree, rmtree
from html import escape
import json
from src.components.archive import gallery, timeline, year_links

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
DIST = ROOT / 'dist'
TITLES = {'home':'Home', 'home-2':'HOME', 'nncsc-overview':'NNCSC Overview',
          'competition-rules':'Competition Rules', 'competition-teams':'Teams Breakdown',
          'register':'Register', 'team-members':'Stakeholders', 'contact-us':'Contact NNCSC'}

def read(name):
    return (SRC / name).read_text(encoding='utf-8')

def build():
    if DIST.exists():
        rmtree(DIST)
    copytree(ROOT / 'public', DIST)
    editions = json.loads(read('content/editions.json'))
    shell = read('layout/document.html').replace('{{header}}', read('layout/header.html')).replace('{{footer}}', read('layout/footer.html'))
    def write(route, title, body, module=None):
        folder = DIST / route
        folder.mkdir(parents=True, exist_ok=True)
        script = f'<script type="module" src="/assets/js/{module}.js"></script>' if module else ''
        result = shell.replace('{{title}}', escape(title)).replace('{{content}}', body).replace('{{script}}', script)
        (folder / 'index.html').write_text(result, encoding='utf-8')
    for key, title in TITLES.items():
        body = read(f'pages/{key}.html')
        theme = '2026 THEME:' + (' Security is a state of mind, are you in?' if key=='home' else '')
        for token, value in [('cover',read('components/cover.html').replace('{{theme}}',theme)),
                             ('skills',read('components/skills.html')), ('timeline',timeline(editions)), ('yearlinks',year_links(editions))]:
            body = body.replace('{{'+token+'}}',value)
        write('' if key=='home' else key,title,body,'timeline' if key.startswith('home') else None)
    for ed in editions:
        write(f'gallery/{ed["year"]}', f'{ed["year"]} Gallery',gallery(ed,editions),'gallery')
    (DIST/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
    print(f'Built {len(TITLES)} main pages and {len(editions)} galleries.')
if __name__=='__main__':
    build()
