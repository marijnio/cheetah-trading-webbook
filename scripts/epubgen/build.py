"""Build ``build/cheetah-trading-playbook.epub`` from the MkDocs sources.

Usage::

    python -m scripts.epubgen                # -> build/cheetah-trading-playbook.epub
    python -m scripts.epubgen -o my.epub

The EPUB is tuned for e-ink readers (Kobo, etc.): charts become grayscale PNGs with larger
labels, formulas become plain styled text (no MathML/JS), Mermaid diagrams are drawn
as static images, and the colour-heavy callouts are restyled as black-and-white boxes.
"""

from __future__ import annotations

import argparse
import hashlib
import posixpath
import re
from dataclasses import dataclass
from pathlib import Path

import markdown
import yaml
from bs4 import BeautifulSoup, NavigableString
from ebooklib import epub

from .diagrams import diagram_png
from .eink import RENDER_WIDTH, chart_png, rasterize
from .latex import latex_to_html

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCS = REPO_ROOT / "docs"
DEFAULT_OUT = REPO_ROOT / "build" / "cheetah-trading-playbook.epub"

MD_EXTENSIONS = [
    "admonition",
    "attr_list",
    "footnotes",
    "md_in_html",
    "tables",
    "toc",
    "pymdownx.arithmatex",
    "pymdownx.details",
    "pymdownx.mark",
    "pymdownx.smartsymbols",
    "pymdownx.superfences",
    "pymdownx.tasklist",
]
MD_CONFIG = {
    "toc": {"toc_depth": "2-3"},
    "pymdownx.arithmatex": {"generic": True},
    "pymdownx.tasklist": {"custom_checkbox": True},
}

CSS = """
body { line-height: 1.45; margin: 0 0.4em; }
h1 { font-size: 1.6em; margin: 0.6em 0 0.4em; page-break-before: always; line-height: 1.2; }
h2 { font-size: 1.3em; margin: 1.4em 0 0.4em; border-bottom: 1px solid #000; padding-bottom: 0.1em; page-break-after: avoid; }
h3 { font-size: 1.12em; margin: 1.2em 0 0.3em; page-break-after: avoid; }
h4 { font-size: 1em; margin: 1em 0 0.3em; font-style: italic; page-break-after: avoid; }
p { margin: 0.6em 0; text-align: left; }
hr { border: 0; border-top: 1px solid #000; margin: 1.2em 0; }
a { color: inherit; text-decoration: underline; }
code { font-family: monospace; font-size: 0.9em; }
mark { background: transparent; font-weight: bold; text-decoration: underline; }
ul, ol { margin: 0.5em 0; padding-left: 1.5em; }
li { margin: 0.25em 0; }
.admonition, .details { border: 2px solid #000; border-left-width: 8px; padding: 0.3em 0.8em; margin: 1em 0; page-break-inside: auto; }
.admonition-title, .details-title { font-weight: bold; margin: 0.2em 0; }
.admonition.tip, .admonition.example { border-left-style: double; }
.admonition.warning, .admonition.danger, .admonition.failure { border-style: dashed; border-left-style: solid; }
.admonition.note, .admonition.info, .details.info { border-style: solid; }
figure { margin: 1em 0; padding: 0; text-align: center; page-break-inside: avoid; }
figure img, p img { max-width: 100%; height: auto; }
figcaption { font-size: 0.88em; text-align: left; margin-top: 0.4em; }
table { border-collapse: collapse; width: 100%; font-size: 0.82em; margin: 1em 0; }
th, td { border: 1px solid #000; padding: 0.25em 0.35em; text-align: left; vertical-align: top; }
th { background: #ddd; }
.math { font-family: serif; white-space: nowrap; }
.math.display { display: block; text-align: center; margin: 0.6em 0; white-space: normal; }
.math .frac { display: inline-block; vertical-align: middle; text-align: center; margin: 0 0.15em; font-size: 0.95em; }
.math .frac .num { display: block; border-bottom: 1px solid #000; padding: 0 0.15em; }
.math .frac .den { display: block; padding: 0 0.15em; }
.math .over { text-decoration: overline; }
.diagram { text-align: center; margin: 1em 0; page-break-inside: avoid; }
li.task-list-item { list-style: none; margin-left: -1.2em; }
.toc-list li { margin: 0.3em 0; }
nav ol { list-style: none; }
"""


@dataclass
class Page:
    src: str  # path relative to docs/
    title: str
    part: str | None
    file_name: str = ""
    html_body: str = ""
    headings: list[tuple[str, str]] | None = None  # (id, text) for h2s


class _Loader(yaml.SafeLoader):
    pass


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda loader, suffix, node: None)


def load_nav() -> tuple[dict, list[Page]]:
    cfg = yaml.load((REPO_ROOT / "mkdocs.yml").read_text(), Loader=_Loader)
    pages: list[Page] = []

    def walk(items: list, part: str | None) -> None:
        for item in items:
            (title, target), = item.items()
            if isinstance(target, list):
                walk(target, title)
            else:
                pages.append(Page(target, title, part))

    walk(cfg["nav"], None)
    for i, p in enumerate(pages):
        p.file_name = f"{i:02d}_{Path(p.src).stem}.xhtml"
    return cfg, pages


class Assets:
    """Collects images, de-duplicating by content."""

    def __init__(self) -> None:
        self.items: dict[str, bytes] = {}
        self._svg_cache: dict[str, str] = {}

    def add(self, name: str, data: bytes) -> str:
        self.items[name] = data
        return f"images/{name}"

    def chart(self, svg_path: Path) -> str:
        key = str(svg_path)
        if key not in self._svg_cache:
            self._svg_cache[key] = self.add(svg_path.stem + ".png", chart_png(svg_path.read_text(encoding="utf-8")))
        return self._svg_cache[key]

    def diagram(self, source: str) -> str:
        digest = hashlib.sha1(source.encode()).hexdigest()[:10]
        return self.add(f"diagram_{digest}.png", diagram_png(source, RENDER_WIDTH))


_MERMAID = re.compile(r"^```mermaid\n(.*?)^```[ \t]*$", re.S | re.M)


def render_markdown(page: Page, assets: Assets, by_src: dict[str, Page]) -> None:
    text = (DOCS / page.src).read_text(encoding="utf-8")
    diagrams: list[str] = []

    def stash(m: re.Match[str]) -> str:
        diagrams.append(m.group(1))
        return f'\n<div class="diagram" data-diagram="{len(diagrams) - 1}"></div>\n'

    text = _MERMAID.sub(stash, text)

    # Pull ``$$ ... $$`` display math out before Markdown sees it: underscores inside
    # formulas (``P_{t-1}``) would otherwise be parsed as emphasis.
    blocks: list[str] = []

    def stash_math(m: re.Match[str]) -> str:
        blocks.append(m.group(1))
        return f'<span class="mathstash" data-i="{len(blocks) - 1}"></span>'

    text = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", stash_math, text, flags=re.S)
    md = markdown.Markdown(extensions=MD_EXTENSIONS, extension_configs=MD_CONFIG, output_format="xhtml")
    html = md.convert(text)
    soup = BeautifulSoup(f"<div id='root'>{html}</div>", "lxml")
    root = soup.find(id="root")

    # --- diagrams -----------------------------------------------------------------
    for div in root.select("div.diagram"):
        src = diagrams[int(div["data-diagram"])]
        img = soup.new_tag("img", src=assets.diagram(src), alt="Diagram")
        div.clear()
        div.append(img)
        del div["data-diagram"]

    # --- math ---------------------------------------------------------------------
    for span in root.select("span.arithmatex"):
        raw = span.get_text()
        display = raw.startswith("\\[")
        body = raw[2:-2]
        frag = BeautifulSoup(latex_to_html(body, display), "lxml").find("span")
        span.replace_with(frag)
    # Display math arrives as <div class="arithmatex">\[ ... \]</div>.
    for div in root.select("div.arithmatex"):
        frag = BeautifulSoup(latex_to_html(div.get_text().strip()[2:-2], True), "lxml").find("span")
        div.clear()
        div.append(frag)
        div["class"] = ["mathblock"]

    for span in root.select("span.mathstash"):
        frag = BeautifulSoup(latex_to_html(blocks[int(span["data-i"])], True), "lxml").find("span")
        span.replace_with(frag)

    # --- images (SVG charts -> grayscale PNG) ---------------------------------------
    for img in root.find_all("img"):
        src = img.get("src", "")
        if src.startswith("images/"):
            continue
        if src.lower().endswith(".svg"):
            svg_path = (DOCS / posixpath.normpath(posixpath.join(posixpath.dirname(page.src), src))).resolve()
            img["src"] = assets.chart(svg_path)
        for attr in ("loading", "width", "height"):
            img.attrs.pop(attr, None)

    # --- figcaption: drop the web-only hint ---------------------------------------------
    for cap in root.find_all("figcaption"):
        for node in list(cap.descendants):
            if isinstance(node, NavigableString) and "Click to expand" in node:
                node.replace_with(NavigableString(node.replace("Click to expand.", "").rstrip()))

    # --- <details> (not interactive on e-ink) -> always-open boxes ------------------------
    for det in root.find_all("details"):
        det.name = "div"
        det.attrs.pop("open", None)
        det["class"] = ["details", *[c for c in det.get("class", [])]]
        summ = det.find("summary")
        if summ:
            summ.name = "p"
            summ["class"] = ["details-title"]

    # --- task lists ------------------------------------------------------------------
    for item in root.select("li.task-list-item"):
        box = item.find("input")
        checked = bool(box and box.has_attr("checked"))
        for tag in item.select("span.task-list-indicator"):
            tag.decompose()
        if box:
            box.replace_with(NavigableString("☑ " if checked else "☐ "))

    # --- drop remaining web-only attributes --------------------------------------------
    for tag in root.find_all(True):
        for attr in ("markdown", "data-md"):
            tag.attrs.pop(attr, None)
        tag.attrs.pop("tabindex", None)

    # --- links ---------------------------------------------------------------------------
    for a in root.find_all("a", href=True):
        href = a["href"]
        if re.match(r"^[a-z]+:", href):
            continue
        if href.startswith("#"):
            continue
        path, _, frag = href.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page.src), path))
        tpage = by_src.get(target)
        if tpage:
            a["href"] = posixpath.relpath(tpage.file_name, posixpath.dirname(page.file_name)) + (f"#{frag}" if frag else "")
        else:
            a.unwrap()

    # --- headings for TOC; remove permalink anchors --------------------------------------
    for h in root.find_all(re.compile(r"^h[1-6]$")):
        for pl in h.select("a.headerlink"):
            pl.decompose()
    page.headings = [(h.get("id", ""), h.get_text(strip=True)) for h in root.find_all("h2") if h.get("id")]

    page.html_body = "".join(str(c) for c in root.children)


def make_cover(title: str, subtitle: str) -> bytes:
    from textwrap import wrap

    sub = wrap(subtitle, 34)
    sub_svg = "".join(
        f'<text x="400" y="{760 + i * 46}" text-anchor="middle" font-size="32" fill="#000" '
        f'font-style="italic">{line}</text>'
        for i, line in enumerate(sub)
    )
    logo = (DOCS / "assets" / "cheetah-logo.svg").read_text(encoding="utf-8")
    logo = re.sub(r"<\?xml[^>]*\?>", "", logo)
    logo_b64 = __import__("base64").b64encode(logo.encode()).decode()
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="800" height="1200" viewBox="0 0 800 1200">
<rect width="800" height="1200" fill="#fff"/>
<rect x="30" y="30" width="740" height="1140" fill="none" stroke="#000" stroke-width="10"/>
<rect x="46" y="46" width="708" height="1108" fill="none" stroke="#000" stroke-width="2"/>
<image x="250" y="130" width="300" height="300" xlink:href="data:image/svg+xml;base64,{logo_b64}"/>
<text x="400" y="560" text-anchor="middle" font-size="72" font-weight="700" fill="#000" font-family="Liberation Serif, serif">CHEETAH</text>
<text x="400" y="640" text-anchor="middle" font-size="72" font-weight="700" fill="#000" font-family="Liberation Serif, serif">TRADING</text>
<text x="400" y="720" text-anchor="middle" font-size="72" font-weight="700" fill="#000" font-family="Liberation Serif, serif">PLAYBOOK</text>
<g font-family="Liberation Serif, serif">{sub_svg}</g>
</svg>"""
    return rasterize(svg, 1000)


def build(out: Path = DEFAULT_OUT) -> Path:
    cfg, pages = load_nav()
    by_src = {p.src: p for p in pages}
    assets = Assets()
    for p in pages:
        render_markdown(p, assets, by_src)

    title = cfg["site_name"]
    description = " ".join(str(cfg.get("site_description", "")).split())
    book = epub.EpubBook()
    book.set_identifier("cheetah-trading-playbook")
    book.set_title(title)
    book.set_language("en")
    book.add_metadata("DC", "description", description)
    book.add_metadata("DC", "source", cfg.get("repo_url", ""))

    book.set_cover("images/cover.png", make_cover(title, description), create_page=False)
    css = epub.EpubItem(uid="style", file_name="style/book.css", media_type="text/css", content=CSS)
    book.add_item(css)

    for name, data in assets.items.items():
        book.add_item(epub.EpubItem(uid=name.replace(".", "_"), file_name=f"images/{name}", media_type="image/png", content=data))

    chapters: list[epub.EpubHtml] = []
    for p in pages:
        ch = epub.EpubHtml(title=p.title, file_name=p.file_name, lang="en")
        ch.content = p.html_body
        ch.add_item(css)
        book.add_item(ch)
        chapters.append(ch)

    # Table of contents: Part -> Chapter -> H2 sections
    toc: list = []
    part_children: dict[str, list] = {}
    for p, ch in zip(pages, chapters, strict=True):
        subs = [epub.Link(f"{p.file_name}#{hid}", text, f"{ch.id}_{i}") for i, (hid, text) in enumerate(p.headings or [])]
        entry = (epub.Section(p.title, p.file_name), subs) if subs else epub.Link(p.file_name, p.title, ch.id)
        if p.part is None:
            toc.append(entry)
        else:
            part_children.setdefault(p.part, []).append(entry)
            if len(part_children[p.part]) == 1:
                toc.append((epub.Section(p.part, p.file_name), part_children[p.part]))
    book.toc = toc
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav", *chapters]

    out.parent.mkdir(parents=True, exist_ok=True)
    epub.write_epub(str(out), book, {})
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="epubgen", description="Build the Cheetah Trading Playbook EPUB")
    ap.add_argument("-o", "--output", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args(argv)
    path = build(args.output)
    print(f"Wrote {path} ({path.stat().st_size / 1024:.0f} KiB)")
    return 0
