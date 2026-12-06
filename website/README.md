# Public mathematical website

Canonical URL: https://spin-arb.github.io/species-calculus/

The website is an automatic, legible rendering of the canonical library. Nothing
here holds mathematical content and researchers never rewrite a result for it:
`build.py` discovers every eligible record in `library/` and generates its page,
the navigation, the indexes, the dependencies and backlinks, source locators,
standing, the full argument and links to public evidence. A record merged into
`library/` appears at the next deployment without any website-specific edit.

## Build and verify

With Python 3.13, uv and a full Git checkout (links are pinned to revisions):

```sh
python3 website/build.py                    # generate website/_stage, build website/_build
python3 website/tests/check_site.py         # coverage of every record, links, anchors, backlinks, evidence pins, boundary
python3 website/tests/test_inclusion.py     # a new record added to a copy of library/ appears everywhere it should
uv run --no-project -p 3.13 --with playwright==1.56.0 python website/tests/look.py
```

`look.py` serves the build under `/species-calculus/` and loads every page at phone
and desktop width: one heading, all TeX rendered by KaTeX, no horizontal overflow,
legible text, drawer navigation and the site search. `CHROMIUM` names a browser
executable, or `bundled` for Playwright's own. `--generate-only` stops after
writing `website/_stage/` (pages, generated `zensical.toml`, `manifest.json`).

## What is generated, from what

| page | route | source |
|---|---|---|
| each record | `/<id>/` | one `library/**/*.md` file |
| records index | `/records/` | every record's title, statement and standing, grouped by kind |
| relations | `/relations/` | every link from one record to another |
| purpose | `/` | `docs/index.md` with the generated catalogue at `{{ catalogue }}` |
| literature | `/literature/` | `docs/literature.md`, with the records citing each source at `{{ citations }}` |

**Eligibility.** A Markdown file under `library/` (README files excepted) whose
metadata carries an `id`, either as the schema's leading `- **id:** \`…\`` field list
or as TOML front matter (`library/README.md`). The identifier is the route, so it
must be a lower-case hyphenated slug, unique, and not one of the site's own routes
(`records`, `relations`, `literature`, `assets`, `search`, `index`, `404`,
`sitemap`); otherwise the build fails and names the file. The workflow runs on
every pull request that touches `library/`, so such a record is caught before it
merges.

**Record pages.** Kind and identifier, title, statement, standing, then the
remaining fields in schema order (notation, hypotheses, source locators,
dependencies, then any others), a pinned link to the library file, the record's
whole body, and **Connections**: the records it draws on (declared dependency,
cited in a field or in the argument), the records that use it, and its evidence.
Kinds group by the first word of `kind`. Navigation labels are titles cut at the
first colon.

**Faithful rendering.** The record's text is rendered as written. Its underscores
and intraword stars are mathematics, not emphasis; `<` is text, never HTML;
bracketed transport such as `F[f](s)` stays text rather than becoming a link.
TeX written as `$…$`, `$$…$$`, `\(…\)` or `\[…\]` is typeset by KaTeX; Unicode
notation is shown as is, never re-interpreted into TeX. Headings receive GitHub's
anchors, so a fragment written for the library also works on the site. Compact
sublists are bridged to Python Markdown (after the word-algebra generator).

**Links.** A link to another record becomes a link to its page (fragment kept when
the heading exists). A link to a file or directory under `research/` becomes an
evidence link to GitHub at the commit that last changed it; evidence is never
copied into the site. `library/README.md` links to GitHub likewise. A registry
identifier written as code, such as `bll-1998`, links to its bibliography entry.
External `https` links are kept. Every other repository path (sources, frontier,
docs, workflows) keeps its words and loses its link.

## Publication boundary

Only generated pages and `docs/assets/` are deployed. The check fails on any
deployed Markdown, TOML, TSV, Python, PDF or PostScript file, on a top-level
`research`, `library`, `frontier`, `sources` or `docs` directory, and on a GitHub
link into `sources/`, `frontier/`, `docs/` or `.github/`. Source copies are never
linked or reproduced; the literature page carries bibliographic data and freely
available author-hosted links only. Records keep their own standing: the site
never promotes a proof claim to independent review, nor claims novelty.

## Deployment

The workflow builds pull requests and pushes that touch `website/`, `library/`,
`research/`, `sources/registry.tsv`, `zensical.toml` or the workflow; successful
pushes on master and master dispatches publish the validated output to
`gh-pages`. Pages serves that branch at `/`: in Settings → Pages, “Deploy from a
branch”, `gh-pages`, `/ (root)`. No CNAME: the existing external redirect is
upstream. No redirects are generated; routes are the record identifiers, which
keeps `/one-hole-word-contexts/` and `/differentiation-and-forgetting/` where
they were.

## Precedents

spin-arb/word-algebra `website/build.py` (staged generation from records into a
generated `zensical.toml`, revision-pinned evidence links, list normalisation),
here without its manifest: discovery replaces admission. spin-arb/knuth-fascicles
`site/` (every page derived from canonical records, a merged record appears at the
next deployment, stable URLs, no redirects, no inference of formula typesetting
beyond what the records write). Zensical 0.0.71 and KaTeX 0.16.11 are pinned;
the restrained teal/ivory palette, Georgia/system typography and context mark are
this site's own.
