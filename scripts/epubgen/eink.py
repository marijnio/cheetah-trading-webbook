"""Re-style the book's SVG charts for 16-level grayscale e-ink screens.

The web charts are drawn on a 920 px canvas with ~10 px labels and rely on colour
(vermilion annotations, warm greys). On a Kobo that means tiny, low-contrast text.
This module takes the generated SVG and:

* converts every colour to grayscale with a contrast curve (annotation red -> near black,
  pale grid/zone tints stay light so they recede),
* enlarges all text by ``FONT_SCALE`` and thickens hairline strokes,
* swaps the web font stack for one that is present on the build machine,
* rasterises to an 8-bit grayscale PNG sized for a ~300 ppi 6-8" screen.
"""

from __future__ import annotations

import io
import re

FONT_SCALE = 1.3
MIN_STROKE = 1.6
RENDER_WIDTH = 1264  # Kobo Libra/Clara/Sage native width; larger images are downscaled by the reader.
FONT_STACK = "Liberation Sans, Arial, DejaVu Sans, sans-serif"
MONO_STACK = "Liberation Mono, DejaVu Sans Mono, monospace"

_HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def _gray_hex(match: re.Match[str]) -> str:
    h = match.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    # Contrast curve: push mid-dark colours (coloured annotations) towards black,
    # keep light tints light so grids/zones stay in the background.
    if lum < 0.55:
        lum = lum * 0.35
    elif lum < 0.80:
        lum = 0.2 + (lum - 0.55) * 1.2  # ~0.2-0.5 mid greys become distinct but readable
    v = max(0, min(255, round(lum * 255)))
    return f"#{v:02x}{v:02x}{v:02x}"


def _scale_font(match: re.Match[str]) -> str:
    size = float(match.group(1))
    # Small labels get the full boost; headline text (title / stat badge) already reads fine
    # and enlarging it would make them collide on the header row.
    scale = FONT_SCALE if size < 12 else 1.08
    return f'font-size="{size * scale:.2f}"'


def _thicken(match: re.Match[str]) -> str:
    return f'stroke-width="{max(float(match.group(1)), MIN_STROKE):.2f}"'


def eink_svg(svg: str) -> str:
    """Return a grayscale, larger-text version of a chart SVG."""
    svg = _HEX.sub(_gray_hex, svg)
    svg = re.sub(r'font-size="([0-9.]+)"', _scale_font, svg)
    svg = re.sub(r'stroke-width="([0-9.]+)"', _thicken, svg)
    svg = re.sub(r'font-family="[^"]*JetBrains[^"]*"', f'font-family="{MONO_STACK}"', svg)
    svg = re.sub(r'font-family="[^"]*"', f'font-family="{FONT_STACK}"', svg)
    return svg


def rasterize(svg: str, width: int = RENDER_WIDTH) -> bytes:
    """Rasterise SVG text to an 8-bit grayscale PNG."""
    import cairosvg
    from PIL import Image

    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=width, background_color="white")
    img = Image.open(io.BytesIO(png)).convert("L")
    out = io.BytesIO()
    img.save(out, format="PNG", optimize=True)
    return out.getvalue()


def chart_png(svg: str, width: int = RENDER_WIDTH) -> bytes:
    return rasterize(eink_svg(svg), width)
