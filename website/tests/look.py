"""Serve the build under the production subpath and read every page in a browser.

Every generated page is loaded at phone and desktop width: one heading, all TeX
rendered by KaTeX without errors, no horizontal overflow, no script errors. The phone
navigation drawer reaches a record, and the site search finds records by title words.

    CHROMIUM=bundled|/path/to/chrome python website/tests/look.py [BUILD_DIR]
"""
import functools
import http.server
import os
from pathlib import Path
import sys
import threading

from playwright.sync_api import sync_playwright

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "_build"
SHOTS = ROOT.parent / "shots"


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith("/species-calculus/"):
            path = path[len("/species-calculus"):]
        return super().translate_path(path)

    def log_message(self, *args):
        pass


def main():
    routes = sorted(p.parent.relative_to(ROOT).as_posix() + "/" for p in ROOT.rglob("index.html"))
    routes = ["" if r == "./" else r for r in routes]
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/species-calculus/"
    SHOTS.mkdir(exist_ok=True)
    executable = os.environ.get("CHROMIUM", "/usr/bin/chromium")
    katex_pages = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=None if executable == "bundled" else executable, args=["--no-sandbox"])
        for width in (390, 1440):
            page = browser.new_page(viewport={"width": width, "height": 900})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            for route in routes:
                page.goto(base + route, wait_until="networkidle")
                assert page.locator("article h1").count() == 1, (width, route)
                assert page.locator(".arithmatex:not([data-rendered])").count() == 0, (width, route, "unrendered TeX")
                assert page.locator(".katex-error").count() == 0, (width, route, "KaTeX error")
                katex_pages += page.locator(".katex").count() > 0
                overflow = page.evaluate("document.documentElement.scrollWidth - innerWidth")
                assert overflow <= 0, (width, route, f"{overflow}px horizontal overflow")
                if width == 390:
                    size = page.evaluate("parseFloat(getComputedStyle(document.querySelector('article p')).fontSize)")
                    assert size >= 13, (route, f"body text {size}px on a phone")
                if route in ("", "differentiation-and-forgetting/", "noncommutative-newton-strahler/", "records/"):
                    page.screenshot(path=str(SHOTS / f"{width}-{route.strip('/') or 'home'}.png"), full_page=False)
            # Navigation reaches a generated record page from the home page.
            page.goto(base, wait_until="networkidle")
            if width == 390:
                page.locator('.md-header label[for="__drawer"]').first.click()
            page.locator(".md-nav__link", has_text="Records").first.click()
            page.wait_for_url("**/records/")
            # Search finds records by words of their titles.
            page.goto(base, wait_until="networkidle")
            page.locator(".md-search__button:visible, label[for='__search']:visible").first.click()
            page.wait_for_timeout(500)
            page.keyboard.type("Strahler")
            page.wait_for_timeout(1500)
            # Results are rendered in the search dialog's shadow root, with absolute URLs.
            hits = page.locator(f"a[href^='{base}newton-iteration']")
            assert hits.count() > 0, (width, "search found no Strahler record")
            page.screenshot(path=str(SHOTS / f"{width}-search.png"))
            assert not errors, errors
            page.close()
        browser.close()
    server.shutdown()
    assert katex_pages >= 2, "KaTeX rendered nowhere"
    print(f"{len(routes)} pages at phone and desktop width: headings, KaTeX, no overflow, navigation and search passed.")


if __name__ == "__main__":
    main()
