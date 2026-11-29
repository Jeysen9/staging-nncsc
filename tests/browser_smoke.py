"""Optional functional and layout smoke test. Requires playwright + Chromium.
Run from project root: python tests/browser_smoke.py
"""
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'

class LocalHandler(SimpleHTTPRequestHandler):
    # The Python preview server is not Netlify: test UI here; test shipped headers statically.
    def log_message(self, *args): pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(LocalHandler, directory=str(DIST)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
try:
    with sync_playwright() as p:
        browser_options = {'headless': True}
        if os.environ.get('NNCSC_CHROMIUM_PATH'):
            browser_options['executable_path'] = os.environ['NNCSC_CHROMIUM_PATH']
        browser = p.chromium.launch(**browser_options)
        for width,height in [(1440,900),(390,844)]:
            context = browser.new_context(viewport={'width':width,'height':height}, reduced_motion='reduce')
            page = context.new_page()
            errors=[]
            page.on('pageerror', lambda err: errors.append(str(err)))
            page.goto(base+'/', wait_until='domcontentloaded', timeout=20000)
            assert page.locator('h1').count() == 1
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            page.get_by_role('tab', name='2024').click()
            page.get_by_role('link', name='Gallery, 2024').click()
            page.locator('[data-photo]').first.click()
            page.get_by_role('button', name='Next').click()
            assert page.locator('dialog').is_visible()
            page.keyboard.press('Escape')
            page.get_by_role('link', name='NNCSC Theme Timeline').click()
            assert page.get_by_role('tab', name='2024').get_attribute('aria-selected') == 'true'
            page.locator('.menu summary').click()
            assert page.locator('.sheet').is_visible()
            page.keyboard.press('Escape')
            assert not page.locator('.sheet').is_visible()
            page.goto(base+'/register/')
            page.locator('[name="your-career"]').select_option('Other')
            assert page.locator('[name="career-other"]').is_enabled()
            for route in ['home-2/','nncsc-overview/','competition-teams/','competition-rules/','team-members/','contact-us/']:
                page.goto(base+'/'+route, wait_until='domcontentloaded')
                assert page.locator('h1').count()==1,route
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow {route} {width}'
            assert not errors,errors
            context.close()
            print('PASS functional/browser smoke', width,'x',height)
        browser.close()
finally:
    server.shutdown()
