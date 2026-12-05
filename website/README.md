# Public mathematical website

Canonical URL: https://spin-arb.github.io/species-calculus/

Build with Python 3.13 and uv:

```sh
uv run --no-project -p 3.13 --with zensical==0.0.71 zensical build --clean --strict
python3 website/tests/check_site.py
uv run --no-project --with playwright==1.56.0 python website/tests/look.py
```

The browser check uses Chromium (`CHROMIUM` overrides `/usr/bin/chromium`).
The output is `website/_build/`. The workflow builds on website changes and
manual dispatch; pushes to master deploy that output to `gh-pages`. Pages must
serve that branch at `/`. In repository Settings → Pages, choose “Deploy from a branch”,
`gh-pages`, `/ (root)`, then Save. Both the connector credential and the workflow
token returned HTTP 403 when attempting initial Pages enablement on 2026-12-05;
this one-time owner setting is required. No CNAME: the existing external redirect is upstream.

Publication boundary: only `website/docs/` is input to Zensical. Never copy the
repository root, research infrastructure, logs, supplementary sources or access
arrangements into it. Public pages are deliberately edited mathematical
expositions, not automatic exports. Source links pin the mathematical version
used; review and update both exposition and links when the mathematics changes.
Preserve standing, hypotheses and edition-specific citations. Do not promote an
independent proof claim to independently reviewed, or claim novelty without evidence.

Add pages only when substantive mathematics exists. Use stable descriptive paths
and connect constructions by meaningful mathematical relations. Adjust navigation
to the resulting material rather than creating empty subject categories.

Technical precedent inspected: spin-arb/knuth-fascicles, zensical.toml,
site/assets/javascripts/katex.js, site/assets/stylesheets/kf.css and
.github/workflows/site.yml. Retained pinned Zensical/KaTeX, generic arithmatex,
strict generation, responsive reading measures and branch deployment. This
site has its own restrained teal/ivory palette, Georgia/system typography,
context mark and small flat navigation. KaTeX supplies accessible MathML;
pinned CDN assets require network access for mathematical rendering.
