"""Check the built site against the library it was generated from.

Coverage is computed here independently of the generator: every library/**/*.md
(README files excepted) whose metadata carries an identifier must have exactly one
page, a navigation entry, an index entry and search entries. Links, anchors,
backlinks, evidence pins, canonical metadata and the publication boundary are
checked on the rendered HTML.

    python3 website/tests/check_site.py [BUILD_DIR] [REPOSITORY_ROOT]
"""
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit

REPO = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parents[2]
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO / "website/_build"
PREFIX = "/species-calculus/"
CANONICAL = "https://spin-arb.github.io" + PREFIX
GITHUB = "https://github.com/spin-arb/species-calculus/"
SITE_PAGES = {"index.html", "404.html", "records/index.html", "relations/index.html", "literature/index.html"}


def library_records(repo):
    """id -> (path, title, linked library paths), read directly from the files."""
    found = {}
    for path in sorted((repo / "library").rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(r"(?m)^- \*\*id:\*\* *`?([^`\s]+)`?\s*$", text) or \
            re.search(r"(?ms)\A(?:\+\+\+|```toml)\n.*?^id *= *\"([^\"]+)\"", text)
        if not m:
            continue
        rid = m[1]
        assert rid not in found, f"duplicate identifier {rid}"
        title = re.search(r"(?m)^# (.+)$", text)[1].strip()
        rel = path.relative_to(repo).as_posix()
        links = {posixpath.normpath(posixpath.join(posixpath.dirname(rel), t.split("#")[0]))
                 for t in re.findall(r"\]\(([^)\s]+\.md(?:#[^)\s]*)?)\)", text)}
        evidence = {posixpath.normpath(posixpath.join(posixpath.dirname(rel), t))
                    for t in re.findall(r"\]\(([^)\s#]*research/[^)\s#]+)\)", text)}
        found[rid] = (rel, title, links, {e for e in evidence if (repo / e).exists()})
    return found


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.canonical, self.text = [], set(), None, []
        self.h1, self._in_h1, self.headings = [], False, 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.add(data["id"])
        if tag in {"a", "link", "script", "img"}:
            self.links.extend(data[k] for k in ("href", "src") if data.get(k))
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data["href"]
        if tag == "h1":
            self._in_h1 = True
            self.h1.append("")

    def handle_endtag(self, tag):
        if tag == "h1":
            self._in_h1 = False

    def handle_data(self, data):
        self.text.append(data)
        if self._in_h1:
            self.h1[-1] += data


def norm(s):
    return " ".join(s.replace("¶", "").split())


def main():
    records = library_records(REPO)
    assert records, "no records found in library/"
    expected = SITE_PAGES | {f"{rid}/index.html" for rid in records}
    built = {p.relative_to(root).as_posix() for p in root.rglob("*.html")}
    assert built == expected, f"missing {sorted(expected - built)}; unexpected {sorted(built - expected)}"
    pages = {p.resolve(): Page(p) for p in root.rglob("*.html")}
    page_of = {rid: pages[(root / rid / "index.html").resolve()] for rid in records}
    route_of_path = {path: rid for rid, (path, *_rest) in records.items()}

    # Every record: title, navigation, catalogue, records index, relations, search.
    home = pages[(root / "index.html").resolve()]
    index = pages[(root / "records/index.html").resolve()]
    relations = pages[(root / "relations/index.html").resolve()]
    search = json.loads((root / "search.json").read_text(encoding="utf-8"))["items"]
    for rid, (path, title, links, evidence) in records.items():
        page = page_of[rid]
        assert len(page.h1) == 1 and norm(page.h1[0]) == norm(title.replace("`", "")), (rid, page.h1, title)
        for other in (home, index, relations):
            assert any(l.rstrip("/").endswith(rid) or f"{rid}/" in l for l in other.links), (rid, "not linked from an index")
        assert any(f"{rid}/" in l for l in pages[(root / "literature/index.html").resolve()].links) or \
            "bll-" not in (REPO / path).read_text(), (rid, "cited sources not cross-referenced")
        assert any(i["location"].startswith(f"{rid}/") and i["level"] == 1 for i in search), (rid, "not in search")
        text = norm(" ".join(page.text))
        for label in ("Standing.", "Source locators.", "Library file."):
            assert label in text, (rid, label)
        assert any(l.startswith(GITHUB + "blob/") and l.endswith(path) for l in page.links), (rid, "no pinned library file")
        # Dependencies and backlinks.
        for target in links:
            other = route_of_path.get(target)
            if other and other != rid:
                assert any(l.split("#")[0].rstrip("/").endswith(other) for l in page.links), (rid, "->", other)
                assert any(l.split("#")[0].rstrip("/").endswith(rid) for l in page_of[other].links), (other, "no backlink to", rid)
        # Evidence: linked at a pinned revision, never copied.
        for path_ in evidence:
            assert any(re.fullmatch(GITHUB + r"(blob|tree)/[0-9a-f]{40}/" + re.escape(path_), l.split("#")[0])
                       for l in page.links), (rid, "evidence not pinned", path_)

    # Canonical URLs, local links and anchors.
    for path, page in pages.items():
        if path.name != "404.html":
            route = path.relative_to(root).as_posix().removesuffix("index.html")
            assert page.canonical == CANONICAL + route, (path, page.canonical)
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                if url.netloc == "github.com":
                    assert url.path.startswith("/spin-arb/species-calculus/"), link
                    assert not re.search(r"/(blob|tree)/[^/]+/(sources|frontier|docs|\.github)/", url.path), (path, link)
                continue
            if not url.path:
                target = path
            elif url.path.startswith(PREFIX):
                target = root / unquote(url.path.removeprefix(PREFIX))
            else:
                target = path.parent / unquote(url.path)
            target = target.resolve()
            assert target.is_relative_to(root), (path, link)
            if target.is_dir():
                target /= "index.html"
            assert target.is_file(), (path, link)
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids, (path, link)

    # Publication boundary: only generated pages and site assets are deployed.
    assert not (root / "CNAME").exists()
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        assert rel.parts[0] not in {"research", "library", "frontier", "sources", "docs", ".github"}, rel
        assert path.suffix not in {".pdf", ".ps", ".djvu", ".gz", ".toml", ".py", ".tsv", ".md", ".log"}, rel
    print(f"Verified {len(records)} records of {len(pages)} pages: coverage, navigation, search, "
          "backlinks, pinned evidence, links, anchors, canonical URLs and publication boundary.")


if __name__ == "__main__":
    main()
