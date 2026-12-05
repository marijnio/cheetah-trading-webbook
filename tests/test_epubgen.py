"""Tests for `scripts.epubgen` (EPUB builder)."""

from __future__ import annotations

import io
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.epubgen.build import build
from scripts.epubgen.diagrams import parse, render_svg
from scripts.epubgen.eink import chart_png, eink_svg
from scripts.epubgen.latex import latex_to_html

REPO_ROOT = Path(__file__).resolve().parents[1]


class LatexTests(unittest.TestCase):
    def test_fraction_and_scripts(self) -> None:
        html = latex_to_html(r"G_{\text{recover}} = \frac{D}{1 - D}")
        self.assertIn("<sub>recover</sub>", html)
        self.assertIn('class="frac"', html)
        self.assertNotIn("\\", html)

    def test_symbols_and_text(self) -> None:
        html = latex_to_html(r"x \ge 2 \times \text{ATR}", display=True)
        self.assertIn("≥", html)
        self.assertIn("×", html)
        self.assertIn("ATR", html)
        self.assertIn("display", html)


class DiagramTests(unittest.TestCase):
    def test_flowchart_parse(self) -> None:
        nodes, edges = parse('flowchart TD\n  A["Start"] --> B{"Ok?"}\n  B -->|"Yes"| C["Go"]\n  B -->|"No"| A\n')
        self.assertEqual({n.id for n in nodes}, {"A", "B", "C"})
        self.assertEqual(len(edges), 3)
        self.assertEqual(next(n for n in nodes if n.id == "B").shape, "decision")
        self.assertIn("<svg", render_svg('flowchart TD\n A["x"] --> B["y"]'))

    def test_state_diagram(self) -> None:
        nodes, edges = parse('stateDiagram-v2\n state "One" as S1\n [*] --> S1\n S1 --> [*] : done\n')
        self.assertTrue(any(e.label == "done" for e in edges))


class EinkTests(unittest.TestCase):
    def test_grayscale_and_larger_text(self) -> None:
        svg = '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50"><text font-size="10" fill="#E03E1A">a</text></svg>'
        out = eink_svg(svg)
        self.assertNotIn("E03E1A", out)
        self.assertIn('font-size="13.00"', out)

    def test_png_is_gray(self) -> None:
        from PIL import Image

        png = chart_png((REPO_ROOT / "docs/assets/charts/ch09_r_multiple_trade_map.svg").read_text())
        self.assertEqual(Image.open(io.BytesIO(png)).mode, "L")


class BuildTests(unittest.TestCase):
    def test_full_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = build(Path(tmp) / "book.epub")
            with zipfile.ZipFile(out) as z:
                names = z.namelist()
                self.assertEqual(names[0], "mimetype")
                self.assertTrue(any(n.endswith("ch09_r_multiple_trade_map.png") for n in names))
                text = "".join(z.read(n).decode() for n in names if n.endswith(".xhtml") and "/text/" in n)
        self.assertNotIn("$$", text)
        self.assertNotIn("mermaid", text)
        self.assertNotIn(".svg", text)


if __name__ == "__main__":
    unittest.main()
