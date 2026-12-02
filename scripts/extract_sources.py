#!/usr/bin/env python3
"""Extract local PDF, EPUB, and MOBI books from sources/ into clean Markdown in extracted/.

Generates:
- extracted/<slug>.md for each source book
- extracted/INDEX.md mapping each book to its title, author, metrics, target chapters, and section headings
"""

from __future__ import annotations

import re
import shutil
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import ebooklib
import fitz  # PyMuPDF
import mobi
from bs4 import BeautifulSoup, Tag
from ebooklib import epub
from markdownify import markdownify as md


ROOT_DIR = Path(__file__).resolve().parent.parent
SOURCES_DIR = ROOT_DIR / "sources"
EXTRACTED_DIR = ROOT_DIR / "extracted"

SUPPORTED_EXTENSIONS = {".pdf", ".epub", ".mobi"}
MAX_INDEX_HEADINGS = 40


@dataclass(frozen=True)
class BookMeta:
    slug: str
    title: str
    author: str
    year: str
    chapters: tuple[int, ...]
    match_tokens: tuple[str, ...]


BOOK_CATALOG: tuple[BookMeta, ...] = (
    BookMeta(
        slug="dalton_mind_over_markets",
        title="Mind Over Markets",
        author="James F. Dalton, Eric T. Jones & Robert B. Dalton",
        year="2013",
        chapters=(1, 11, 12),
        match_tokens=("mind over markets",),
    ),
    BookMeta(
        slug="villahermosa_wyckoff_2_0",
        title="Wyckoff 2.0: Structures, Volume Profile and Order Flow",
        author="Rubén Villahermosa Chaves",
        year="2021",
        chapters=(1, 2, 7, 12),
        match_tokens=("wyckoff 2_0", "wyckoff 2.0", "structures, volume profile"),
    ),
    BookMeta(
        slug="weinstein_secrets_bull_and_bear_markets",
        title="Secrets for Profiting in Bull and Bear Markets",
        author="Stan Weinstein",
        year="1988",
        chapters=(2, 5, 8, 12),
        match_tokens=("secrets for profiting in bull and bear",),
    ),
    BookMeta(
        slug="weis_trades_about_to_happen",
        title="Trades About to Happen",
        author="David H. Weis",
        year="2013",
        chapters=(2, 3, 7, 12),
        match_tokens=("trades about to happen",),
    ),
    BookMeta(
        slug="minervini_trade_like_a_stock_market_wizard",
        title="Trade Like a Stock Market Wizard",
        author="Mark Minervini",
        year="2013",
        chapters=(2, 4, 5, 7, 10, 12),
        match_tokens=("trade like a stock market wizard",),
    ),
    BookMeta(
        slug="minervini_think_and_trade_like_a_champion",
        title="Think and Trade Like a Champion",
        author="Mark Minervini",
        year="2017",
        chapters=(4, 5, 7, 9, 10, 11, 12),
        match_tokens=("think and trade like a champion",),
    ),
    BookMeta(
        slug="williams_master_the_markets",
        title="Master the Markets",
        author="Tom Williams",
        year="2005",
        chapters=(3, 12),
        match_tokens=("master the markets",),
    ),
    BookMeta(
        slug="dormeier_investing_with_volume_analysis",
        title="Investing with Volume Analysis",
        author="Buff Pelz Dormeier",
        year="2011",
        chapters=(3, 12),
        match_tokens=("investing with volume analysis",),
    ),
    BookMeta(
        slug="oneil_how_to_make_money_in_stocks",
        title="How to Make Money in Stocks",
        author="William J. O'Neil",
        year="2009",
        chapters=(4, 5, 8, 10, 12),
        match_tokens=("how to make money in stocks",),
    ),
    BookMeta(
        slug="shannon_anchored_vwap",
        title="Maximum Trading Gains with Anchored VWAP",
        author="Brian Shannon",
        year="2023",
        chapters=(6, 10, 12),
        match_tokens=("maximum trading gains with anchored vwap",),
    ),
    BookMeta(
        slug="coles_hawkins_midas_technical_analysis",
        title="MIDAS Technical Analysis",
        author="Andrew Coles & David G. Hawkins",
        year="2011",
        chapters=(6, 12),
        match_tokens=("midas technical analysis",),
    ),
    BookMeta(
        slug="morales_kacher_trade_like_an_oneil_disciple",
        title="Trade Like an O'Neil Disciple",
        author="Gil Morales & Chris Kacher",
        year="2010",
        chapters=(7, 8, 12),
        match_tokens=("trade like an o'neil disciple",),
    ),
    BookMeta(
        slug="tharp_trade_your_way_to_financial_freedom",
        title="Trade Your Way to Financial Freedom",
        author="Van K. Tharp",
        year="2006",
        chapters=(9, 10, 12),
        match_tokens=("trade your way to financial freedom",),
    ),
    BookMeta(
        slug="douglas_trading_in_the_zone",
        title="Trading in the Zone",
        author="Mark Douglas",
        year="2000",
        chapters=(11, 12),
        match_tokens=("trading in the zone",),
    ),
)


def fallback_meta(path: Path) -> BookMeta:
    stem = path.stem.split("--")[0].strip()
    slug = re.sub(r"[^a-z0-9]+", "_", stem.lower()).strip("_") or "unknown_book"
    return BookMeta(
        slug=slug,
        title=stem or path.stem,
        author="Unknown",
        year="Unknown",
        chapters=(),
        match_tokens=(),
    )


def match_book_meta(path: Path) -> BookMeta:
    name_lower = path.name.lower()
    name_norm = re.sub(r"[_\-]+", " ", name_lower)
    for meta in BOOK_CATALOG:
        if any(token in name_lower or token in name_norm for token in meta.match_tokens):
            return meta
    return fallback_meta(path)


def normalize_markdown(text: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").splitlines()]
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def clean_html_to_markdown(html_bytes: bytes | str) -> str:
    if isinstance(html_bytes, bytes):
        try:
            html_str = html_bytes.decode("utf-8")
        except UnicodeDecodeError:
            html_str = html_bytes.decode("latin-1", errors="replace")
    else:
        html_str = html_bytes

    soup = BeautifulSoup(html_str, "lxml")

    for tag_name in ("script", "style", "svg", "nav", "head", "noscript", "iframe", "object", "embed"):
        for tag in soup.find_all(tag_name):
            tag.decompose()

    # Remove Mobipocket pagebreak markers and anchor-only tags cleanly
    for pb in soup.find_all(["mbp:pagebreak", "pagebreak"]):
        pb.decompose()

    noise_alts = {"", "image", "img", "cover", "icon", "figure", "graphic", "chart", "logo", "bullet"}
    for img in soup.find_all("img"):
        if not isinstance(img, Tag):
            continue
        alt = (img.get("alt") or "").strip()
        alt_lower = alt.lower()
        looks_like_filename = bool(re.search(r"\.(png|jpe?g|gif|svg|webp)$", alt_lower))
        if alt and alt_lower not in noise_alts and not looks_like_filename and len(alt) >= 4:
            img.replace_with(f"\n\n[Figure: {alt}]\n\n")
        else:
            img.decompose()

    body = soup.body or soup
    converted = md(
        str(body),
        heading_style="ATX",
        bullets="-",
        strip=["a"] if False else None,
    )
    # Remove empty markdown links like [](...) or redundant anchors
    converted = re.sub(r"\[\]\([^)]*\)", "", converted)
    # Collapse excessive spaces before newlines
    return normalize_markdown(converted)


def extract_epub(path: Path) -> str:
    book = epub.read_epub(str(path), options={"ignore_ncx": False})
    sections: list[str] = []

    spine_items: list[epub.EpubItem] = []
    seen_ids: set[str] = set()
    for entry in book.spine:
        item_id = entry[0] if isinstance(entry, (tuple, list)) else entry
        item = book.get_item_with_id(item_id)
        if item is not None and item.get_type() == ebooklib.ITEM_DOCUMENT:
            spine_items.append(item)
            seen_ids.add(item_id)

    # Append any stray document items omitted from spine
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        if item.get_id() not in seen_ids:
            spine_items.append(item)

    for item in spine_items:
        chunk = clean_html_to_markdown(item.get_content())
        if chunk:
            sections.append(chunk)

    return normalize_markdown("\n\n---\n\n".join(sections))


def extract_mobi(path: Path) -> str:
    tempdir, extracted_path_str = mobi.extract(str(path))
    try:
        extracted_path = Path(extracted_path_str)
        suffix = extracted_path.suffix.lower()
        if suffix == ".epub":
            return extract_epub(extracted_path)
        if suffix in {".html", ".htm", ".xhtml"}:
            return clean_html_to_markdown(extracted_path.read_bytes())
        # Fallback: scan tempdir for html or epub
        for candidate in sorted(Path(tempdir).rglob("*")):
            if candidate.suffix.lower() == ".epub":
                return extract_epub(candidate)
            if candidate.suffix.lower() in {".html", ".htm", ".xhtml"}:
                return clean_html_to_markdown(candidate.read_bytes())
        raise RuntimeError(f"Unsupported MOBI extracted payload: {extracted_path}")
    finally:
        shutil.rmtree(tempdir, ignore_errors=True)


def _dehyphenate_and_join(lines: list[str]) -> str:
    if not lines:
        return ""
    joined = lines[0].strip()
    for nxt in lines[1:]:
        nxt_s = nxt.strip()
        if not nxt_s:
            continue
        if joined.endswith("-") and len(joined) >= 2 and joined[-2].isalpha() and nxt_s[0].islower():
            joined = joined[:-1] + nxt_s
        else:
            joined = f"{joined} {nxt_s}"
    return joined


def extract_pdf(path: Path) -> str:
    doc = fitz.open(str(path))
    try:
        font_counter: Counter[float] = Counter()
        for page in doc:
            page_dict = page.get_text("dict")
            for block in page_dict.get("blocks", []):
                if block.get("type") != 0:
                    continue
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        txt = span.get("text", "").strip()
                        if txt:
                            size = round(float(span.get("size", 10.0)), 1)
                            font_counter[size] += len(txt)

        body_size = font_counter.most_common(1)[0][0] if font_counter else 10.0

        output_blocks: list[str] = []
        pending_heading_level: str | None = None
        pending_heading_parts: list[str] = []

        def flush_heading() -> None:
            nonlocal pending_heading_level, pending_heading_parts
            if pending_heading_level and pending_heading_parts:
                output_blocks.append(f"{pending_heading_level} {' '.join(pending_heading_parts)}")
            pending_heading_level = None
            pending_heading_parts = []

        for page in doc:
            page_height = float(page.rect.height or 800.0)
            page_dict = page.get_text("dict")
            for block in page_dict.get("blocks", []):
                if block.get("type") != 0:
                    continue

                block_lines_text: list[str] = []
                block_line_sizes: list[float] = []
                bbox = block.get("bbox", (0, 0, 0, 0))
                y0, y1 = float(bbox[1]), float(bbox[3])
                in_margin_band = y0 < page_height * 0.08 or y1 > page_height * 0.92

                for line in block.get("lines", []):
                    spans = line.get("spans", [])
                    line_txt = "".join(s.get("text", "") for s in spans).strip()
                    if not line_txt:
                        continue

                    # Skip standalone page numbers
                    if re.fullmatch(r"(?:page\s*)?\d{1,4}", line_txt, re.IGNORECASE):
                        continue

                    weighted_sizes = [
                        (float(s.get("size", body_size)), len(s.get("text", "").strip()))
                        for s in spans
                        if s.get("text", "").strip()
                    ]
                    if not weighted_sizes:
                        continue
                    total_chars = sum(w for _, w in weighted_sizes)
                    avg_size = sum(sz * w for sz, w in weighted_sizes) / max(total_chars, 1)

                    # Skip tiny margin headers/footers
                    if in_margin_band and avg_size < body_size * 0.92 and len(line_txt) < 90:
                        continue
                    if avg_size < body_size * 0.68 and len(line_txt) < 60:
                        continue

                    block_lines_text.append(line_txt)
                    block_line_sizes.append(avg_size)

                if not block_lines_text:
                    continue

                block_text = _dehyphenate_and_join(block_lines_text)
                if not block_text:
                    continue

                dominant_size = sum(block_line_sizes) / len(block_line_sizes)
                is_short = len(block_text) <= 130
                heading_level: str | None = None
                if is_short and dominant_size >= body_size * 1.35:
                    heading_level = "##"
                elif is_short and dominant_size >= body_size * 1.18:
                    heading_level = "###"

                if heading_level:
                    if pending_heading_level == heading_level and len(" ".join(pending_heading_parts)) < 100:
                        pending_heading_parts.append(block_text)
                    else:
                        flush_heading()
                        pending_heading_level = heading_level
                        pending_heading_parts = [block_text]
                else:
                    flush_heading()
                    output_blocks.append(block_text)

        flush_heading()
        return normalize_markdown("\n\n".join(output_blocks))
    finally:
        doc.close()


def extract_book(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".epub":
        return extract_epub(path)
    if ext == ".mobi":
        return extract_mobi(path)
    if ext == ".pdf":
        return extract_pdf(path)
    raise ValueError(f"Unsupported file format: {path}")


def collect_headings(markdown_text: str, max_items: int = MAX_INDEX_HEADINGS) -> list[tuple[int, str, str]]:
    """Return list of (1-based line_number, level_hashes, heading_text) for # and ## headings."""
    headings: list[tuple[int, str, str]] = []
    in_code_block = False
    for idx, line in enumerate(markdown_text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        match = re.match(r"^(#{1,3})\s+(.+)$", stripped)
        if not match:
            continue
        hashes, title = match.group(1), match.group(2).strip()
        if len(hashes) <= 2 and idx > 10:
            clean_title = re.sub(r"\s+", " ", title)[:100]
            headings.append((idx, hashes, clean_title))
            if len(headings) >= max_items:
                break
    return headings


def build_index(records: Iterable[dict[str, object]]) -> str:
    rows = list(records)
    lines: list[str] = [
        "# Extracted Sources Index",
        "",
        "Reference index mapping the 14 local source books to their clean Markdown extractions in `extracted/`.",
        "Use the section line numbers below to read targeted excerpts with `read_file` without loading entire books into context.",
        "",
        "## Catalog Summary",
        "",
        "| # | File | Title | Author | Format | Words | Lines | Target Chapters |",
        "|---:|---|---|---|---|---:|---:|---|",
    ]

    for i, rec in enumerate(rows, start=1):
        chapters = ", ".join(f"Ch {c}" for c in rec["chapters"]) or "—"
        lines.append(
            f"| {i} | `{rec['filename']}` | {rec['title']} | {rec['author']} | "
            f"{rec['format']} | {rec['words']:,} | {rec['lines']:,} | {chapters} |"
        )

    lines.extend(["", "## Section Outlines (Top Headings & Line Numbers)", ""])

    for rec in rows:
        chapters = ", ".join(f"Ch {c}" for c in rec["chapters"]) or "—"
        lines.extend(
            [
                f"### {rec['title']} (`{rec['filename']}`)",
                f"- **Author:** {rec['author']} ({rec['year']}) | **Format:** {rec['format']} | **Words:** {rec['words']:,} | **Chapters:** {chapters}",
            ]
        )
        headings: list[tuple[int, str, str]] = rec["headings"]  # type: ignore[assignment]
        if headings:
            lines.append("- **Outline:**")
            for line_no, hashes, heading_title in headings:
                lines.append(f"  - `L{line_no}` ({hashes}) {heading_title}")
        else:
            lines.append("- **Outline:** *(No H1/H2 headings detected; search by keyword with `rg`)*")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def main() -> int:
    if not SOURCES_DIR.exists():
        print(f"ERROR: Sources directory not found: {SOURCES_DIR}", file=sys.stderr)
        return 1

    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)

    source_files = sorted(
        p for p in SOURCES_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    )
    if not source_files:
        print(f"ERROR: No PDF/EPUB/MOBI files found in {SOURCES_DIR}", file=sys.stderr)
        return 1

    records: list[dict[str, object]] = []
    seen_slugs: set[str] = set()

    for src in source_files:
        meta = match_book_meta(src)
        slug = meta.slug
        if slug in seen_slugs:
            slug = f"{slug}_{src.suffix.lower().lstrip('.')}"
        seen_slugs.add(slug)

        print(f"Extracting [{src.suffix.upper().lstrip('.')}] {meta.title} -> extracted/{slug}.md ...")
        body = extract_book(src)
        chapters_str = ", ".join(f"Ch {c}" for c in meta.chapters) or "General"

        # Compute body metrics, then prepend header
        body_words = len(body.split())
        header = "\n".join(
            [
                f"# {meta.title}",
                "",
                f"- **Author:** {meta.author}",
                f"- **Year:** {meta.year}",
                f"- **Source Format:** {src.suffix.upper().lstrip('.')}",
                f"- **Target Chapters:** {chapters_str}",
                f"- **Extracted Words:** {body_words:,}",
                "",
                "---",
                "",
            ]
        )
        full_doc = header + body + "\n"
        out_path = EXTRACTED_DIR / f"{slug}.md"
        out_path.write_text(full_doc, encoding="utf-8")

        line_count = len(full_doc.splitlines())
        headings = collect_headings(full_doc)

        records.append(
            {
                "filename": out_path.name,
                "title": meta.title,
                "author": meta.author,
                "year": meta.year,
                "format": src.suffix.upper().lstrip("."),
                "words": body_words,
                "lines": line_count,
                "chapters": meta.chapters,
                "headings": headings,
            }
        )

    # Sort INDEX records cleanly by primary chapter then title
    records.sort(key=lambda r: (r["chapters"][0] if r["chapters"] else 99, str(r["title"])))
    index_md = build_index(records)
    (EXTRACTED_DIR / "INDEX.md").write_text(index_md, encoding="utf-8")
    print(f"\nDone! Extracted {len(records)} books and generated extracted/INDEX.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
