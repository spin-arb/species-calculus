"""A record added to library/ appears on the site with no website-specific edit.

Copies library/, research/ and sources/ into a temporary root, adds a synthetic record
that depends on an existing one, then generates and builds the site from that root
alone and runs the full site check on the result. The repository is not modified.

    python3 website/tests/test_inclusion.py
"""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

SITE = Path(__file__).resolve().parents[1]
REPO = SITE.parent
sys.path.insert(0, str(SITE))
import build  # noqa: E402

PROBE = """# Inclusion probe: a record nobody told the website about

- **id:** `inclusion-probe`
- **kind:** derivation (synthetic test record)
- **notation:** Z_F the cycle index; u^{<j>} = u(u − 1) ⋯ (u − j + 1).
- **standing:** synthetic; exists only inside this test.
- **statement:** The probe cites [differentiation under forgetting](../laws/differentiation-and-forgetting.md#5-what-the-derivative-forgets) and `bll-1998`, and writes $x^2 + \\frac{{1}}{{2}}$ in TeX.
- **hypotheses:** none.
- **sources:** `bll-1998` Definition 1.4.5 (pp. 47–48).
- **dependencies:** [differentiation-and-forgetting](../laws/differentiation-and-forgetting.md); evidence in [witness.py](../../research/{evidence}).

## 1. Argument

*Independently proved.* $G[g](t) = y_1$ is TeX and F[f](s) is transport, not a link, and σ*(w) is not emphasis. Display:

$$
L' \\cong L \\cdot L
$$

- A list item.
  - a compact sublist item with Z_F(y, x², …).
"""


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ("library", "research", "sources"):
            shutil.copytree(REPO / name, root / name)
        evidence = next(p for p in sorted((REPO / "research").rglob("witness.py"))).relative_to(REPO / "research")
        probe = root / "library/derivations/inclusion-probe.md"
        probe.parent.mkdir(parents=True, exist_ok=True)
        probe.write_text(PROBE.replace("{evidence}", evidence.as_posix()).replace("{{", "{").replace("}}", "}"), encoding="utf-8")

        stage, output = root / "_stage", root / "_build"
        manifest = build.generate(stage, root)
        assert "inclusion-probe" in manifest["records"], "probe not discovered"
        assert "differentiation-and-forgetting" in manifest["records"]["inclusion-probe"]["cites"]
        assert "inclusion-probe" in manifest["records"]["differentiation-and-forgetting"]["cited_by"]
        config = (stage / "zensical.toml").read_text(encoding="utf-8")
        assert '"Derivations" = [{"Inclusion probe" = "inclusion-probe.md"}]' in config, "probe not in navigation"
        build.build(stage, output)
        subprocess.run([sys.executable, str(SITE / "tests/check_site.py"), str(output), str(root)], check=True)

        html = (output / "inclusion-probe/index.html").read_text(encoding="utf-8")
        assert "u^{&lt;j&gt;}" in html, "angle brackets in mathematics were taken as HTML"
        assert "F[f](s)" in html and "σ*(w)" in html, "mathematical brackets or stars were rewritten"
        assert "Z_F(y, x², …)" in html, "a subscript was taken as emphasis"
        assert re.search(r"A list item\.(?:</p>)?\s*<ul>\s*<li>(?:<p>)?a compact sublist", html), "compact sublist not nested"
        assert re.search(r'<span class="arithmatex">\\\(x\^2', html), "inline TeX not passed to KaTeX"
        assert re.search(r'<span class="arithmatex">\\\(G\[g\]\(t\) = y_1', html), "brackets or subscript inside TeX were rewritten"
        assert '<div class="arithmatex">\\[' in html, "display TeX not passed to KaTeX"
        assert 'href="../differentiation-and-forgetting/#5-what-the-derivative-forgets"' in html, "fragment lost"
        assert 'href="../literature/#bll-1998"' in html, "source identifier not linked"
        backlink = (output / "differentiation-and-forgetting/index.html").read_text(encoding="utf-8")
        assert 'href="../inclusion-probe/"' in backlink, "no backlink on the cited record"
        search = json.loads((output / "search.json").read_text(encoding="utf-8"))["items"]
        assert any("Inclusion probe" in item["title"] for item in search), "probe not searchable"
    print("A new library record was discovered, rendered, linked both ways, indexed and searchable without a website edit.")


if __name__ == "__main__":
    main()
