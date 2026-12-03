"""Generate a local full-width Light HTML contact sheet for chart inspection."""

from __future__ import annotations

from html import escape
from pathlib import Path

from .schema import ChartSpec


def build_gallery_html(
    specs: list[ChartSpec],
    charts_dir: Path,
    gallery_path: Path,
) -> Path:
    """Write `charts/gallery.html` rendering each Light SVG plate cleanly at full width."""
    gallery_path.parent.mkdir(parents=True, exist_ok=True)

    cards: list[str] = []
    for spec in specs:
        svg_rel = f"../docs/assets/charts/{spec.id}.svg"
        title = escape(spec.title or spec.id)
        caption = escape(spec.caption or "")
        cards.append(
            f"""
        <section class="plate">
          <div class="plate-head">
            <div>
              <h2>{title}</h2>
              <p class="caption">{caption}</p>
            </div>
            <code>{escape(spec.id)}.svg</code>
          </div>
          <div class="card">
            <img src="{escape(svg_rel)}" alt="{title}" />
          </div>
        </section>"""
        )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Cheetah Chartgen Visual Review Gallery</title>
  <style>
    body {{
      margin: 0;
      padding: 28px 32px 64px;
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #ECE7DE;
      color: #1C1917;
    }}
    header {{
      max-width: 1080px;
      margin: 0 auto 24px;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      border-bottom: 2px solid #E03E1A;
      padding-bottom: 12px;
    }}
    header h1 {{ margin: 0; font-size: 22px; }}
    header span {{ font-size: 13px; color: #575049; }}
    .plate {{
      max-width: 1080px;
      margin: 0 auto 28px;
      background: #F6F2EA;
      border: 1px solid #D5CEC2;
      border-radius: 10px;
      padding: 18px;
    }}
    .plate-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 14px;
      gap: 16px;
    }}
    .plate-head h2 {{ margin: 0 0 4px; font-size: 16px; }}
    .caption {{ margin: 0; font-size: 13px; color: #575049; }}
    .plate-head code {{
      background: #E6DFD3;
      padding: 4px 8px;
      border-radius: 4px;
      font-size: 12px;
      white-space: nowrap;
    }}
    .card {{
      border-radius: 6px;
      padding: 10px;
      background: #FCFBF8;
      border: 1px solid #DFD7CA;
    }}
    .card img {{
      display: block;
      width: 100%;
      height: auto;
    }}
  </style>
</head>
<body>
  <header>
    <h1>Cheetah Chartgen — Visual Review Gallery</h1>
    <span>{len(specs)} chart plate(s) · Light Monochrome + Vermilion Markup</span>
  </header>
  {"".join(cards)}
</body>
</html>
"""
    gallery_path.write_text(html, encoding="utf-8")
    return gallery_path
