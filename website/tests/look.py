"""Serve under the production subpath; check formulas and responsive navigation."""
import functools
import http.server
import os
from pathlib import Path
import threading
from playwright.sync_api import sync_playwright

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith('/species-calculus/'):
            path = path[len('/species-calculus'):]
        return super().translate_path(path)
    def log_message(self, *args): pass
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory='website/_build'))
threading.Thread(target=server.serve_forever, daemon=True).start()
shots = Path('website/shots'); shots.mkdir(exist_ok=True)
with sync_playwright() as p:
    executable = os.environ.get('CHROMIUM', '/usr/bin/chromium')
    browser = p.chromium.launch(executable_path=None if executable == 'bundled' else executable, args=['--no-sandbox'])
    for width in (390, 1440):
        page = browser.new_page(viewport={'width': width, 'height': 1000})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        for slug in ('', 'one-hole-word-contexts/', 'differentiation-and-forgetting/', 'literature/'):
            page.goto(f'http://127.0.0.1:{server.server_port}/species-calculus/{slug}', wait_until='networkidle')
            assert page.locator('h1').count() == 1
            assert page.locator('.arithmatex:not([data-rendered])').count() == 0
            assert page.locator('.katex-error').count() == 0
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (width, slug)
            if not slug:
                if width == 390: page.locator('.md-header label[for="__drawer"]').first.click()
                page.get_by_role('link', name='Word contexts', exact=True).first.click()
                page.wait_for_url('**/one-hole-word-contexts/')
                assert page.locator('.katex').count() > 0
                page.goto(f'http://127.0.0.1:{server.server_port}/species-calculus/', wait_until='networkidle')
            page.screenshot(path=str(shots / f'{width}-{slug.strip("/") or "home"}.png'), full_page=True)
        assert not errors, errors
        page.close()
    browser.close()
server.shutdown()
print('Desktop/mobile pages, navigation and KaTeX passed.')
