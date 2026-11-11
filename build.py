#!/usr/bin/env python3
"""Build the public NNCSC static staging clone using the Python standard library.
Run: python build.py
Output: dist/ (the folder to upload to Netlify).
"""
from pathlib import Path
from shutil import copytree, rmtree
from html import escape

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
DEST = ROOT / 'dist'
PAGES = {
    'home': ('', 'Home', 'Public homepage with upcoming competition, introduction, timeline.'),
    'home-2': ('home-2', 'HOME', 'Alternative home page with expanded content.'),
    'nncsc-overview': ('nncsc-overview', 'NNCSC Overview', 'About the Namibia National Cyber Security Competition.'),
    'competition-teams': ('competition-teams', 'Teams Breakdown', 'Teams and defined roles within the NNCSC.'),
    'competition-rules': ('competition-rules', 'Competition Rules', 'Competition policy section summaries and original source.'),
    'register': ('register', 'Register', '2026 NNCSC registration page UI mockup.'),
    'team-members': ('team-members', 'Stakeholders', 'NNCSC committee, team members and official roles.'),
    'contact-us': ('contact-us', 'Contact NNCSC', 'Competition contact page and local demo form.'),
}


def build():
    if DEST.exists():
        rmtree(DEST)
    DEST.mkdir(parents=True)
    copytree(ROOT / 'public' / 'assets', DEST / 'assets')
    layout_header = (SRC / 'layout' / 'header.html').read_text(encoding='utf8')
    layout_footer = (SRC / 'layout' / 'footer.html').read_text(encoding='utf8')
    for key, (slug, title, description) in PAGES.items():
        relative = '../' if slug else './'
        content = (SRC / 'pages' / f'{key}.html').read_text(encoding='utf8')
        navigation = layout_header.replace('{{BASE}}', relative)
        footer = layout_footer.replace('{{BASE}}', relative)
        main = content.replace('{{BASE}}', relative)
        if key == 'home':
            navigation = navigation.replace('data-menu-page="home"','class="active" aria-current="page"')
        path = DEST / slug if slug else DEST
        path.mkdir(parents=True, exist_ok=True)
        html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} — Namibia National Cybersecurity Competition</title>
<meta name="description" content="{escape(description)}">
<link rel="icon" type="image/svg+xml" href="{relative}assets/images/nncsc-emblem.svg">
<link rel="stylesheet" href="{relative}assets/css/site.css">
</head><body data-page="{escape(key)}">
<a class="skip-link" href="#main-content">Skip to content</a>
{navigation}
<main id="main-content">{main}</main>
{footer}
<script src="{relative}assets/js/site.js" defer></script>
</body></html>'''
        (path / 'index.html').write_text(html,encoding='utf8')
    (DEST / '_redirects').write_text('# Netlify pretty URL support; generated static folders work without redirects.\n',encoding='utf8')
    print(f'Built {len(PAGES)} pages at {DEST}')


if __name__ == '__main__':
    build()
