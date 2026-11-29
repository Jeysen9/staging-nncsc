"""Reproducible static checks. These are NOT a penetration test or live security audit.
Run: python build.py && python tests/security_checks.py
"""
from pathlib import Path
from html.parser import HTMLParser
import re
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
PAGES=sorted(DIST.rglob('index.html'))
headers=(DIST/'_headers').read_text()
required={
    'Content-Security-Policy:', 'Strict-Transport-Security:', 'X-Frame-Options:',
    'X-Content-Type-Options:', 'Referrer-Policy:', 'Permissions-Policy:'
}
for header in required:
    assert header in headers,f'Missing header: {header}'
assert 'unsafe-inline' not in headers and 'unsafe-eval' not in headers
for directive in ["default-src 'none'", "object-src 'none'", "form-action 'none'", "frame-ancestors 'none'", "connect-src 'none'", "base-uri 'none'", "script-src 'self'", "style-src 'self'"]:
    assert directive in headers, f'Missing CSP directive: {directive}'
assert (DIST/'robots.txt').read_text().strip().endswith('Disallow: /'), 'Unsafe indexing in default staging build'
assert 'noindex' in (DIST/'index.html').read_text()

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.errors=[];self.forms=0;self.scripts=[];self.images=0
    def handle_starttag(self,tag, attrs):
        attrs=dict(attrs)
        for name,val in attrs.items():
            if name.lower().startswith('on'):
                self.errors.append('Inline event handler: '+name)
            if name=='style':
                self.errors.append('Inline style attribute')
            if isinstance(val,str) and val.strip().lower().startswith('javascript:'):
                self.errors.append('JavaScript URL')
        if tag=='script':
            self.scripts.append(attrs)
            if not attrs.get('src') and attrs.get('type')!='application/ld+json':
                self.errors.append('Executable inline script')
            if attrs.get('src','').startswith('http'):
                self.errors.append('Remote executable script')
        if tag=='form' and 'data-demo-form' in attrs:
            self.forms+=1
            if attrs.get('method')!='post':self.errors.append('Demo form is not POST')
        if tag in ('input','select','textarea') and self.forms and 'disabled' not in attrs:
            # The form's input controls must be disabled before script initialization.
            self.errors.append('Default-enabled demo form control')
        if tag=='img':
            self.images+=1
            if 'alt' not in attrs:self.errors.append('Image missing alt')

for page in PAGES:
    parser=Audit();parser.feed(page.read_text(encoding='utf8'))
    assert not parser.errors,f'{page}: {parser.errors}'
    assert parser.forms >= 1,f'{page}: expected existing footer demo form'
    assert any(script.get('src','').endswith('main.js') for script in parser.scripts)
    print('PASS security markup',page.relative_to(DIST))

print('PASS static security configuration and page markup')
