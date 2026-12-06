"""Generate the public website from the canonical mathematical library.

Every Markdown file under library/ that carries a record identifier is discovered,
rendered at the stable route /<id>/ and connected to the records it cites and that
cite it. Nothing here holds mathematical content: pages, navigation, indexes,
dependencies, backlinks, source locators, standing, arguments and evidence links
all come from the records. A record merged into library/ appears at the next
deployment without any website-specific edit.

    python3 website/build.py                 # generate website/_stage, then build website/_build
    python3 website/build.py --generate-only
"""
import argparse
from dataclasses import dataclass, field
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import urlsplit

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
GITHUB = "https://github.com/spin-arb/species-calculus"
TEMPLATE = ROOT / "zensical.toml"
ZENSICAL = ["uv", "run", "--no-project", "-p", "3.13", "--with", "zensical==0.0.71", "zensical"]

# Routes owned by the site itself. A record identifier may not take one of them.
RESERVED = {"index", "literature", "records", "relations", "assets", "search", "404", "sitemap"}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
META_LINE = re.compile(r"^- \*\*([A-Za-z][A-Za-z _-]*):\*\*[ \t]?(.*)$")
LINK = re.compile(r"(!?)\[((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\]\(([^()\n]*(?:\([^()\n]*\)[^()\n]*)*)\)")
FENCE = re.compile(r"^\s{0,3}(```+|~~~+)|^\s{0,3}(\$\$)\s*$")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
REPO_PATH = re.compile(r"(?<![\w./-])research/[A-Za-z0-9_./-]*[A-Za-z0-9_/]")
# Directories whose files may be linked (never copied) as public evidence.
EVIDENCE_ROOTS = ("research/",)
# The order in which the schema's fields are shown; other fields follow in record order.
FIELDS = ["notation", "hypotheses", "sources", "dependencies"]
LABELS = {"id": "Library identifier", "kind": "Record type", "notation": "Notation",
          "standing": "Standing", "statement": "Statement", "hypotheses": "Hypotheses",
          "sources": "Source locators", "dependencies": "Dependencies"}
KINDS = {"structure": "Structures", "operator": "Operators", "law": "Laws",
         "construction": "Constructions", "derivation": "Derivations",
         "realisation": "Realisations", "relation": "Relations between records"}


class RecordError(ValueError):
    pass


@dataclass
class Record:
    path: str                      # repository-relative library path
    id: str
    title: str
    meta: dict                     # field -> Markdown text, in record order
    body: str
    cites: dict = field(default_factory=dict)       # record id -> set of roles
    evidence: list = field(default_factory=list)    # repository paths under research/
    sources: list = field(default_factory=list)     # registry ids cited

    @property
    def page(self):
        return f"{self.id}.md"

    @property
    def kind(self):
        word = re.match(r"[A-Za-z-]+", self.meta.get("kind", "")) or None
        return word[0].lower() if word else "record"

    @property
    def short(self):
        return self.title.split(":", 1)[0].strip()


# ---------------------------------------------------------------- discovery

def strip_markup(text):
    text = LINK.sub(lambda m: m[2], text)
    return re.sub(r"[`*_]", "", text).strip()


def parse(path, root=ROOT):
    """A record from one library file, or None if the file carries no identifier."""
    rel = path.relative_to(root).as_posix()
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    front = re.match(r"(?s)\A(?:\+\+\+|```toml)\n(.*?)\n(?:\+\+\+|```)[ \t]*\n", text)
    if front:
        data = tomllib.loads(front[1])
        meta = {k: v if isinstance(v, str) else ", ".join(map(str, v)) if isinstance(v, list) else str(v)
                for k, v in data.items()}
        body = text[front.end():]
    lines = body.splitlines()
    title_at = next((i for i, line in enumerate(lines) if line.strip()), None)
    if title_at is None or not lines[title_at].startswith("# "):
        return None if "id" not in meta else _fail(rel, "expected a '# ' title")
    title = lines[title_at][2:].strip()
    i = title_at + 1
    if not meta:
        while i < len(lines) and not lines[i].strip():
            i += 1
        key = None
        while i < len(lines):
            line = lines[i]
            m = META_LINE.match(line)
            if m:
                key = m[1].strip().lower()
                meta[key] = m[2].strip()
            elif key and line.startswith(("  ", "\t")) and line.strip():
                meta[key] += " " + line.strip()
            else:
                break
            i += 1
    if "id" not in meta:
        return None
    rid = meta["id"].strip().strip("`").strip()
    if not ID.fullmatch(rid):
        _fail(rel, f"identifier {rid!r} is not a lower-case hyphenated slug")
    if rid in RESERVED:
        _fail(rel, f"identifier {rid!r} is a route reserved by the website")
    meta["id"] = rid
    return Record(rel, rid, title, meta, "\n".join(lines[i:]).strip() + "\n")


def _fail(rel, why):
    raise RecordError(f"{rel}: {why}")


def discover(root=ROOT):
    """Every eligible record: library/**/*.md carrying an identifier, README files excluded."""
    library = root / "library"
    records, skipped = {}, []
    for path in sorted(library.rglob("*.md")):
        rel = path.relative_to(root)
        if path.name.lower() == "readme.md" or path.is_symlink() or any(p.startswith(".") for p in rel.parts):
            continue
        record = parse(path, root)
        if record is None:
            skipped.append(rel.as_posix())
            continue
        if record.id in records:
            _fail(record.path, f"identifier {record.id!r} is also used by {records[record.id].path}")
        records[record.id] = record
    return records, skipped


# ---------------------------------------------------------------- git pins

def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


_PINS = {}


def pinned(path, tree=False):
    """A GitHub URL for a repository path at the last commit that changed it."""
    if path not in _PINS:
        _PINS[path] = git("log", "-1", "--format=%H", "--", path) or git("rev-parse", "HEAD") or "master"
    return f"{GITHUB}/{'tree' if tree else 'blob'}/{_PINS[path]}/{path}"


# ---------------------------------------------------------------- text transforms

def github_slug(text, seen):
    """GitHub's heading anchor, so fragments written for the library resolve on the site too."""
    slug = re.sub(r"[^\w\- ]", "", strip_markup(text).lower()).replace(" ", "-")
    base, n = slug, 0
    while slug in seen:
        n += 1
        slug = f"{base}-{n}"
    seen.add(slug)
    return slug


def heading_ids(body):
    seen, ids = set(), []
    for line in outside_fences(body):
        m = re.match(r"^(#{2,6}) +(.*?)\s*#*\s*$", line)
        if m:
            ids.append((line, github_slug(m[2], seen)))
    return ids


def outside_fences(text):
    fence = None
    for line in text.splitlines():
        m = FENCE.match(line)
        if m:
            fence = None if fence == (m[1] or m[2])[0] else (fence or (m[1] or m[2])[0])
            continue
        if not fence:
            yield line


def map_text(text, fn):
    """Apply fn to prose only: fenced blocks and code spans are left untouched."""
    out, fence = [], None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if m:
            fence = None if fence == (m[1] or m[2])[0] else (fence or (m[1] or m[2])[0])
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue
        parts, last = [], 0
        for c in CODE_SPAN.finditer(line):
            parts.append(fn(line[last:c.start()]))
            parts.append(c[0])
            last = c.end()
        parts.append(fn(line[last:]))
        out.append("".join(parts))
    return "\n".join(out)


# Spans left exactly as written: link targets, heading ids, autolinks and TeX.
PROTECT = re.compile(r"\]\([^()\n]*(?:\([^()\n]*\)[^()\n]*)*\)|\{#[^}\s]+\}|<https?://[^>\s]+>"
                     r"|\$\$.+?\$\$|(?<![\\$])\$[^$\n]+\$|\\\(.+?\\\)|\\\[.+?\\\]")


MATH = re.compile(r"\$\$.+?\$\$|(?<![\\$])\$[^$\n]+\$|\\\(.+?\\\)|\\\[.+?\\\]")


def outside_math(text, fn):
    """Apply fn to prose outside code and TeX: brackets inside a formula are mathematics."""
    def segment(s):
        out, last = [], 0
        for m in MATH.finditer(s):
            out += [fn(s[last:m.start()]), m[0]]
            last = m.end()
        return "".join(out + [fn(s[last:])])
    return map_text(text, segment)


def prose_map(text, fn):
    def segment(s):
        out, last = [], 0
        for m in PROTECT.finditer(s):
            out += [fn(s[last:m.start()]), m[0]]
            last = m.end()
        return "".join(out + [fn(s[last:])])
    return map_text(text, segment)


def escape_markup(text):
    """Records are Markdown, never HTML, and their underscores and intraword stars are
    mathematics: `u^{<j>}` stays text, Z_F(y, x², …) and σ*(w) are not emphasis.
    Records never use underscores for emphasis; their emphasis is *…* around words."""
    def prose(s):
        s = s.replace("<", "&lt;").replace("_", "\\_")
        return re.sub(r"(?<=[\w)\]}′'])\*(?=[(\[{/^′'⁻⁺\w])", r"\\*", s)
    return prose_map(text, prose)


def normalise_lists(body):
    """Bridge CommonMark's compact sublists and Python Markdown's four-space sublists
    (after the word-algebra generator)."""
    marker = re.compile(r"^( *)(?:[-+*]|\d+\.) ")
    lines, in_list, previous = [], False, None
    for line in body.splitlines():
        item = marker.match(line)
        if item and len(item[1]) < 4:
            depth = 4 if item[1] else 0
            if not depth:
                in_list = True
            line = " " * depth + line.lstrip()
            if lines and lines[-1] and previous != depth:
                lines.append("")
            previous = depth
        elif line and in_list and 2 <= len(line) - len(line.lstrip()) < 4:
            line = "    " + line.lstrip()
            previous = None
        elif line:
            in_list, previous = False, None
        lines.append(line)
    return "\n".join(lines)


class Site:
    def __init__(self, records, root=ROOT):
        self.root = root
        self.records = records
        self.by_path = {r.path: r for r in records.values()}
        self.anchors = {r.id: {slug for _, slug in heading_ids(r.body)} for r in records.values()}
        self.sources = self.registry()

    def registry(self):
        path = self.root / "sources/registry.tsv"
        if not path.exists():
            return set()
        rows = path.read_text(encoding="utf-8").splitlines()[1:]
        return {row.split("\t", 1)[0] for row in rows if row.strip()}

    # -- links
    def resolve(self, record, raw, role):
        """The public form of one Markdown link in `record`: (target or None, keep_literal)."""
        url = urlsplit(raw)
        if url.scheme in ("http", "https", "mailto"):
            return raw
        if not url.path:
            return raw if url.fragment else None
        if url.scheme or url.netloc:
            return None
        path = posixpath.normpath(posixpath.join(posixpath.dirname(record.path), url.path))
        if path.startswith("../") or path.startswith("/"):
            return None
        target = self.by_path.get(path)
        if target:
            record.cites.setdefault(target.id, set()).add(role)
            frag = url.fragment if url.fragment in self.anchors[target.id] else ""
            return posixpath.relpath(target.page, posixpath.dirname(record.page) or ".") + (f"#{frag}" if frag else "")
        on_disk = self.root / path
        if path.startswith(EVIDENCE_ROOTS) and on_disk.exists() and not on_disk.is_symlink():
            if path not in record.evidence:
                record.evidence.append(path)
            return pinned(path, tree=on_disk.is_dir()) + (f"#{url.fragment}" if url.fragment else "")
        if path == "library/README.md":
            return pinned(path)
        return None

    def links(self, record, text, role):
        def one(m):
            image, label, raw = m.groups()
            target = self.resolve(record, raw.strip(), role)
            looks_like_path = "/" in raw or raw.endswith(".md") or raw.startswith("#") or "://" in raw
            if target and not image:
                return f"[{label}]({target})"
            if target and image and target.startswith("https://"):
                return f"[{label or 'image'}]({target})"
            if looks_like_path:
                return label  # outside the publication boundary: the words stay, the link does not
            return "\\[" + label + "\\](" + raw + ")"  # mathematics such as F[f](s), not a link
        return outside_math(text, lambda s: LINK.sub(one, s))

    def source_ids(self, record, text):
        """Link `bll-1998`-style registry identifiers to the bibliography."""
        def one(m):
            sid = m[2]
            if sid in self.sources:
                if sid not in record.sources:
                    record.sources.append(sid)
                return f"[`{sid}`](literature.md#{sid})"
            return m[0]
        return re.sub(r"(?<!\[)(`)([a-z0-9]+(?:-[a-z0-9]+)+)`(?!\])", one, text)  # code spans only

    def bare_evidence(self, record, text):
        for m in REPO_PATH.finditer(text):
            path = m[0].rstrip("/.")
            if (self.root / path).exists() and path not in record.evidence:
                record.evidence.append(path)

    def render(self, record, text, role):
        text = self.links(record, text, role)
        text = self.source_ids(record, text)
        self.bare_evidence(record, text)
        return escape_markup(text)

    # -- pages
    def record_page(self, r):
        ids = heading_ids(r.body)
        body = r.body
        for line, slug in ids:
            body = body.replace(line + "\n", f"{line} {{#{slug}}}\n", 1) if not line.rstrip().endswith("}") else body
        body = normalise_lists(self.render(r, body, "argument"))
        meta = {k: self.render(r, v, "dependency" if k == "dependencies" else "metadata")
                for k, v in r.meta.items()}
        description = strip_markup(r.meta.get("statement", r.title))
        if len(description) > 300:
            description = description[:297].rsplit(" ", 1)[0] + " …"
        out = ["---", f"title: {json.dumps(strip_markup(r.title), ensure_ascii=False)}",
               f"description: {json.dumps(description, ensure_ascii=False)}", "---",
               f'<div class="eyebrow">{r.kind.capitalize()} · <code>{r.id}</code></div>', "", f"# {escape_markup(r.title)}", ""]
        if "statement" in meta:
            out += ['<div class="record-statement" markdown>', "", meta["statement"], "", "</div>", ""]
        if "standing" in meta:
            out += ['<div class="standing" markdown>', "", f"**Standing.** {meta['standing']}", "", "</div>", ""]
        details = [k for k in FIELDS if k in meta] + [k for k in meta if k not in FIELDS + ["id", "statement", "standing"]]
        out += ['<div class="record-meta" markdown>', ""]
        for k in details:
            out += [f"**{LABELS.get(k, k.capitalize())}.** {meta[k]}", ""]
        out += [f"**Library file.** [{r.path}]({pinned(r.path)}) at the revision that last changed it.", "", "</div>", ""]
        out += [body.rstrip(), ""]
        return out

    def connections(self, r, cited_by):
        out = []
        deps = sorted((self.records[c] for c in r.cites), key=lambda x: x.title.lower())
        users = sorted((self.records[c] for c in cited_by.get(r.id, {})), key=lambda x: x.title.lower())
        if deps or users or r.evidence:
            out += ['<div class="record-connections" markdown>', "", "## Connections {#library-connections}", ""]
        if deps:
            out += ["**Draws on**", ""]
            out += [f"- [{escape_markup(d.title)}]({d.page}) — {role_words(r.cites[d.id])}" for d in deps]
            out += [""]
        if users:
            out += ["**Used by**", ""]
            out += [f"- [{escape_markup(u.title)}]({u.page}) — {role_words(u.cites[r.id])}" for u in users]
            out += [""]
        if r.evidence:
            out += ["**Evidence in the public repository**", ""]
            for path in r.evidence:
                tree = (self.root / path).is_dir()
                out += [f"- [`{path}{'/' if tree else ''}`]({pinned(path, tree)})"]
            out += ["", "Evidence is linked at the revision that last changed it, not copied into this site.", ""]
        if out:
            out += ["</div>", ""]
        return out


def role_words(roles):
    order = [("dependency", "declared dependency"), ("metadata", "cited in the record's fields"),
             ("argument", "cited in the argument")]
    return "; ".join(words for key, words in order if key in roles)


# ---------------------------------------------------------------- assembly

def kind_label(kind):
    return KINDS.get(kind, kind.replace("-", " ").capitalize() + "s")


def ordered_kinds(records):
    kinds = {r.kind for r in records.values()}
    return [k for k in KINDS if k in kinds] + sorted(kinds - set(KINDS))


def catalogue(records, heading="###"):
    out = []
    for kind in ordered_kinds(records):
        group = sorted((r for r in records.values() if r.kind == kind), key=lambda r: r.title.lower())
        out += [f"{heading} {kind_label(kind)}", ""]
        for r in group:
            out += [f"- [{escape_markup(r.title)}]({r.page})"]
        out += [""]
    return out


def generate(stage, root=ROOT):
    records, skipped = discover(root)
    if not records:
        raise RecordError("no eligible records found under library/")
    site = Site(records, root)
    pages = {r.id: site.record_page(r) for r in records.values()}   # resolves links, fills cites
    cited_by = {}
    for r in records.values():
        for c in r.cites:
            if c != r.id:
                cited_by.setdefault(c, set()).add(r.id)
    for r in records.values():
        r.cites.pop(r.id, None)
    docs = stage / "docs"
    if stage.exists():
        shutil.rmtree(stage)
    docs.mkdir(parents=True)
    shutil.copytree(SITE / "docs/assets", docs / "assets")
    for r in records.values():
        (docs / r.page).write_text("\n".join(pages[r.id] + site.connections(r, cited_by)), encoding="utf-8")

    n = len(records)
    home = (SITE / "docs/index.md").read_text(encoding="utf-8")
    home = home.replace("{{ catalogue }}", "\n".join(catalogue(records)))
    home = home.replace("{{ record_count }}", f"{n} record{'s' if n != 1 else ''}")
    (docs / "index.md").write_text(home, encoding="utf-8")

    idx = ["---", "title: Records", "description: Every mathematical record in the library, generated from library/.", "---",
           '<div class="eyebrow">Species calculus · Library</div>', "", "# Records", "",
           f"All {n} records in the canonical library, generated from `library/` at build time. "
           "Each page shows the record's statement, standing, source locators, argument and evidence exactly as the record gives them.", ""]
    for kind in ordered_kinds(records):
        idx += [f"## {kind_label(kind)}", ""]
        for r in sorted((r for r in records.values() if r.kind == kind), key=lambda r: r.title.lower()):
            idx += [f"### [{escape_markup(r.title)}]({r.page}) {{#{r.id}}}", ""]
            if "statement" in r.meta:
                idx += ['<div class="record-summary" markdown>', "", site.render(r, r.meta["statement"], "metadata"), "", "</div>", ""]
            if "standing" in r.meta:
                idx += ['<div class="standing" markdown>', "", f"**Standing.** {site.render(r, r.meta['standing'], 'metadata')}", "", "</div>", ""]
    (docs / "records.md").write_text("\n".join(idx), encoding="utf-8")

    rel = ["---", "title: Relations", "description: How the library's records draw on one another.", "---",
           '<div class="eyebrow">Species calculus · Library</div>', "", "# Relations between records", "",
           "Every link from one record to another, generated from the records' dependencies and arguments. "
           "A link is a citation, not by itself an implication: read the record for the relation it states.", ""]
    for r in sorted(records.values(), key=lambda r: r.title.lower()):
        rel += [f"## [{escape_markup(r.short)}]({r.page}) {{#{r.id}}}", ""]
        deps = sorted(r.cites, key=lambda c: records[c].title.lower())
        users = sorted(cited_by.get(r.id, ()), key=lambda c: records[c].title.lower())
        rel += ["- **Draws on:** " + (", ".join(f"[{escape_markup(records[c].short)}]({records[c].page})" for c in deps) or "no other record")]
        rel += ["- **Used by:** " + (", ".join(f"[{escape_markup(records[c].short)}]({records[c].page})" for c in users) or "no other record yet"), ""]
    (docs / "relations.md").write_text("\n".join(rel), encoding="utf-8")

    lit = (SITE / "docs/literature.md").read_text(encoding="utf-8")
    cites = ["## Records citing each source {#records-citing-each-source}", ""]
    for sid in sorted({s for r in records.values() for s in r.sources}):
        users = sorted((r for r in records.values() if sid in r.sources), key=lambda r: r.title.lower())
        cites += [f"**`{sid}`** — " + ", ".join(f"[{escape_markup(r.short)}]({r.page})" for r in users), ""]
    (docs / "literature.md").write_text(lit.replace("{{ citations }}", "\n".join(cites)), encoding="utf-8")

    nav = [{"Purpose": "index.md"}, {"Records": "records.md"}]
    for kind in ordered_kinds(records):
        group = sorted((r for r in records.values() if r.kind == kind), key=lambda r: r.title.lower())
        nav.append({kind_label(kind): [{r.short: r.page} for r in group]})
    nav += [{"Relations": "relations.md"}, {"Literature": "literature.md"}]
    config = TEMPLATE.read_text(encoding="utf-8")
    config = config.replace("[project]\n", "[project]\nnav = " + toml_value(nav) + "\n", 1)
    (stage / "zensical.toml").write_text(config, encoding="utf-8")
    manifest = {"records": {r.id: {"path": r.path, "page": r.page, "title": r.title, "kind": r.kind,
                                   "cites": sorted(r.cites), "cited_by": sorted(cited_by.get(r.id, ())),
                                   "evidence": r.evidence, "sources": r.sources}
                            for r in records.values()},
                "skipped": skipped,
                "pages": ["index.md", "records.md", "relations.md", "literature.md"] + [r.page for r in records.values()]}
    (stage / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    return manifest


def toml_value(value):
    if isinstance(value, list):
        return "[" + ", ".join(toml_value(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{json.dumps(k, ensure_ascii=False)} = {toml_value(v)}" for k, v in value.items()) + "}"
    return json.dumps(value, ensure_ascii=False)


def build(stage, output, zensical=None):
    cmd = (zensical or ZENSICAL) + ["build", "-f", str(stage / "zensical.toml"), "--clean", "--strict"]
    subprocess.run(cmd, cwd=ROOT, check=True)
    if output.exists():
        shutil.rmtree(output)
    (stage / "public").rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--generate-only", action="store_true")
    parser.add_argument("--stage", type=Path, default=SITE / "_stage")
    parser.add_argument("--output", type=Path, default=SITE / "_build")
    args = parser.parse_args()
    try:
        manifest = generate(args.stage)
    except RecordError as error:
        sys.exit(f"website: {error}")
    print(f"generated {len(manifest['records'])} record pages; skipped without identifier: {manifest['skipped'] or 'none'}")
    if not args.generate_only:
        zensical = os.environ.get("ZENSICAL")
        build(args.stage, args.output, zensical.split() if zensical else None)


if __name__ == "__main__":
    main()
