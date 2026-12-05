"""Check the publication boundary, local links and canonical metadata."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

root = Path('website/_build')
expected = {'index.html', '404.html', 'literature/index.html',
            'one-hole-word-contexts/index.html', 'differentiation-and-forgetting/index.html'}
assert {str(p.relative_to(root)) for p in root.rglob('*.html')} == expected
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.canonical = [], set(), None
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag == 'a' and 'href' in a: self.links.append(a['href'])
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = a['href']
pages = {p.resolve(): Page(p) for p in root.rglob('*.html')}
for path, page in pages.items():
    if path.name != '404.html':
        rel = path.relative_to(root.resolve()).as_posix().removesuffix('index.html')
        assert page.canonical == 'https://spin-arb.github.io/species-calculus/' + rel
    for link in page.links:
        url = urlsplit(link)
        if url.scheme or url.netloc: continue
        target = ((root / unquote(url.path).removeprefix('/species-calculus/')).resolve() if url.path.startswith('/species-calculus/') else (path.parent / unquote(url.path)).resolve()) if url.path else path
        if target.is_dir(): target /= 'index.html'
        assert target.exists(), (path, link)
        if url.fragment and target in pages:
            assert unquote(url.fragment) in pages[target].ids, (path, link)
assert not (root / 'CNAME').exists()
print('Public page allowlist, canonical URLs, local links and anchors passed.')
