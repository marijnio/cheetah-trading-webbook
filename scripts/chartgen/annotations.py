"""Minervini-inspired SVG annotation primitives (VCP arcs, brackets, ellipses, callouts)."""

from __future__ import annotations

import datetime as dt
import math
from html import escape
from typing import Any

from .layout import AxisMapping
from .themes import Theme


def resolve_bar_pos(ref: int | float | str, dates: list[dt.date], display_start: int = 0) -> float:
    """Resolve an integer/float visible bar index or YYYY-MM-DD date string to float visible position."""
    vis_dates = dates[display_start:]
    n = len(vis_dates)
    if isinstance(ref, (int, float)):
        val = float(ref)
        if val < 0:
            val = n + val
        return max(0.0, min(float(n - 1), val))
    if isinstance(ref, str):
        target = dt.datetime.strptime(ref.strip(), "%Y-%m-%d").date()
        for i, d in enumerate(vis_dates):
            if d >= target:
                return float(i)
        return float(n - 1)
    raise ValueError(f"Unsupported bar reference: {ref!r}")


def resolve_bar_index(ref: int | str, dates: list[dt.date], display_start: int = 0) -> int:
    """Resolve an integer visible bar index or YYYY-MM-DD date string to integer visible index."""
    return int(round(resolve_bar_pos(ref, dates, display_start)))


def _annotation_color(theme: Theme, tone: str | None) -> str:
    if tone == "ink":
        return theme.ink_primary
    if tone == "secondary":
        return theme.annotation_secondary
    return theme.annotation_primary


def _halo_text(
    x: float,
    y: float,
    text: str,
    theme: Theme,
    *,
    size: float = 12.0,
    weight: str = "700",
    style: str = "normal",
    anchor: str = "middle",
    color: str | None = None,
    halo_width: float = 4.0,
) -> str:
    fill = color or theme.annotation_primary
    lines = text.split("\n")
    line_h = size * 1.22

    def _build_text_el(is_halo: bool) -> str:
        attrs = (
            f'x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'font-family="{escape(theme.font_sans)}" font-size="{size:.1f}" '
            f'font-weight="{weight}" font-style="{style}"'
        )
        if is_halo:
            paint = (
                f' fill="{theme.plot_bg}" stroke="{theme.plot_bg}" '
                f'stroke-width="{halo_width:.1f}" stroke-linejoin="round"'
            )
        else:
            paint = f' fill="{fill}"'
        if len(lines) == 1:
            return f"<text {attrs}{paint}>{escape(lines[0])}</text>"
        tspans = []
        for i, line in enumerate(lines):
            dy = "0" if i == 0 else f"{line_h:.1f}"
            tspans.append(f'<tspan x="{x:.1f}" dy="{dy}">{escape(line)}</tspan>')
        return f"<text {attrs}{paint}>{''.join(tspans)}</text>"

    return _build_text_el(True) + _build_text_el(False)


def render_background_annotations(
    annotations: list[dict[str, Any]],
    mapping: AxisMapping,
    dates: list[dt.date],
    display_start: int,
    theme: Theme,
) -> list[str]:
    """Render background-layer annotations (`zone`) behind bars and overlays."""
    svg: list[str] = []
    for ann in annotations:
        if ann.get("type") != "zone":
            continue
        low_p = float(ann["low_price"])
        high_p = float(ann["high_price"])
        y_top = mapping.y_of(high_p)
        y_bot = mapping.y_of(low_p)
        x_left = mapping.x_of(resolve_bar_index(ann["start_bar"], dates, display_start)) if "start_bar" in ann else mapping.rect.x
        x_right = mapping.x_of(resolve_bar_index(ann["end_bar"], dates, display_start)) if "end_bar" in ann else mapping.rect.right
        w = max(2.0, x_right - x_left)
        h = max(2.0, y_bot - y_top)
        svg.append(
            f'<rect x="{x_left:.1f}" y="{y_top:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{theme.zone_fill}" fill-opacity="{theme.zone_opacity:.3f}" />'
        )
        if ann.get("label"):
            lbl_x = x_left + 8.0 if ann.get("align", "left") == "left" else x_right - 8.0
            anchor = "start" if ann.get("align", "left") == "left" else "end"
            svg.append(
                _halo_text(
                    lbl_x,
                    y_top + 13.0,
                    str(ann["label"]),
                    theme,
                    size=10.5,
                    weight="600",
                    anchor=anchor,
                    color=theme.ink_secondary,
                )
            )
    return svg


def render_foreground_annotations(
    annotations: list[dict[str, Any]],
    mapping: AxisMapping,
    dates: list[dt.date],
    display_start: int,
    highs: list[float] | Any,
    lows: list[float] | Any,
    theme: Theme,
    marker_id: str,
    marker_sec_id: str,
) -> list[str]:
    """Render foreground Minervini & Wyckoff annotations inside a plot box."""
    svg: list[str] = []

    for ann in annotations:
        atype = ann["type"]
        if atype == "zone":
            continue

        color = _annotation_color(theme, ann.get("tone"))

        if atype == "vcp_arc":
            b1 = resolve_bar_index(ann["start_bar"], dates, display_start)
            b2 = resolve_bar_index(ann["end_bar"], dates, display_start)
            x1 = mapping.x_of(b1)
            x2 = mapping.x_of(b2)
            y1 = mapping.y_of(float(ann["start_price"]))
            y2 = mapping.y_of(float(ann["end_price"]))
            y_trough = mapping.y_of(float(ann["trough_price"]))
            xm = 0.5 * (x1 + x2)
            # Quadratic Bézier midpoint M passes at 0.25*y1 + 0.5*yc + 0.25*y2 = y_trough
            yc = 2.0 * y_trough - 0.5 * (y1 + y2)
            svg.append(
                f'<path d="M {x1:.1f},{y1:.1f} Q {xm:.1f},{yc:.1f} {x2:.1f},{y2:.1f}" '
                f'fill="none" stroke="{color}" stroke-width="2.0" stroke-dasharray="6 3.5" />'
            )
            if ann.get("label"):
                lbl_y = min(mapping.rect.bottom - 8.0, y_trough + float(ann.get("label_dy", 17.0)))
                svg.append(
                    _halo_text(xm, lbl_y, str(ann["label"]), theme, size=12.5, weight="700", color=color)
                )

        elif atype == "vcp_bracket":
            b1 = resolve_bar_index(ann["start_bar"], dates, display_start)
            b2 = resolve_bar_index(ann["end_bar"], dates, display_start)
            x1 = mapping.x_of(b1) - 3.0
            x2 = mapping.x_of(b2) + 3.0
            y_hi = mapping.y_of(float(ann["high_price"]))
            y_lo = mapping.y_of(float(ann["low_price"]))
            svg.append(
                f'<line x1="{x1:.1f}" y1="{y_hi:.1f}" x2="{x2:.1f}" y2="{y_hi:.1f}" '
                f'stroke="{color}" stroke-width="1.7" stroke-dasharray="5 3" />'
            )
            svg.append(
                f'<line x1="{x1:.1f}" y1="{y_lo:.1f}" x2="{x2:.1f}" y2="{y_lo:.1f}" '
                f'stroke="{color}" stroke-width="1.7" stroke-dasharray="5 3" />'
            )
            if ann.get("label"):
                xm = 0.5 * (x1 + x2)
                lbl_y = min(mapping.rect.bottom - 8.0, y_lo + float(ann.get("label_dy", 16.0)))
                svg.append(
                    _halo_text(xm, lbl_y, str(ann["label"]), theme, size=12.5, weight="700", color=color)
                )

        elif atype == "ellipse":
            b = resolve_bar_pos(ann["bar"], dates, display_start)
            cx = mapping.x_of(b)
            cy = mapping.y_of(float(ann["price"]))
            rx = float(ann.get("rx_bars", 3.5)) * mapping.dx
            ry_pct = float(ann.get("ry_pct", 0.08))
            p_center = float(ann["price"])
            ry = abs(mapping.y_of(p_center * (1.0 - ry_pct)) - mapping.y_of(p_center * (1.0 + ry_pct))) * 0.5
            ry = max(ry, 12.0)
            rx = max(rx, 14.0)
            svg.append(
                f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                f'fill="none" stroke="{color}" stroke-width="1.8" stroke-dasharray="5 3.5" />'
            )
            if ann.get("label"):
                lbl_y = cy + ry + 15.0 if ann.get("label_pos", "below") == "below" else cy - ry - 6.0
                svg.append(_halo_text(cx, lbl_y, str(ann["label"]), theme, size=11.0, weight="700", color=color))

        elif atype == "trend_arrow":
            b1 = resolve_bar_index(ann["start_bar"], dates, display_start)
            b2 = resolve_bar_index(ann["end_bar"], dates, display_start)
            x1 = mapping.x_of(b1)
            x2 = mapping.x_of(b2)
            y1 = mapping.y_of(float(ann["start_price"]))
            y2 = mapping.y_of(float(ann["end_price"]))
            m_id = marker_sec_id if ann.get("tone") == "secondary" else marker_id
            dash = ' stroke-dasharray="6 3.5"' if ann.get("dashed", True) else ""
            svg.append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{color}" stroke-width="2.0"{dash} marker-end="url(#{m_id})" />'
            )
            if ann.get("label"):
                lx = float(ann.get("label_x_frac", 0.48))
                tx = x1 + (x2 - x1) * lx + float(ann.get("label_dx", 0.0))
                ty = y1 + (y2 - y1) * lx + float(ann.get("label_dy", -12.0))
                svg.append(_halo_text(tx, ty, str(ann["label"]), theme, size=13.0, weight="700", color=color))

        elif atype == "callout":
            b = resolve_bar_index(ann["bar"], dates, display_start)
            tx = mapping.x_of(b)
            ty = mapping.y_of(float(ann["price"]))
            dx_bars = float(ann.get("dx_bars", -7.0))
            dy_px = float(ann.get("dy_px", -34.0))
            sx = tx + dx_bars * mapping.dx
            sy = ty + dy_px
            # Stop pointer arrow 5px short of target coordinate
            vx, vy = tx - sx, ty - sy
            dist = math.hypot(vx, vy)
            if dist > 8.0:
                ex = tx - (vx / dist) * 6.0
                ey = ty - (vy / dist) * 6.0
                start_offset_x = sx + (vx / dist) * 4.0
                start_offset_y = sy + (vy / dist) * 6.0
                m_id = marker_sec_id if ann.get("tone") == "secondary" else marker_id
                svg.append(
                    f'<line x1="{start_offset_x:.1f}" y1="{start_offset_y:.1f}" '
                    f'x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" stroke-width="1.9" '
                    f'marker-end="url(#{m_id})" />'
                )
            anchor = ann.get("anchor", "end" if dx_bars < 0 else "start")
            text_x = sx - 3.0 if anchor == "end" else (sx + 3.0 if anchor == "start" else sx)
            text_y = sy - 3.0 if dy_px < 0 else sy + 12.0
            italic = "italic" if ann.get("italic", True) else "normal"
            svg.append(
                _halo_text(
                    text_x,
                    text_y,
                    str(ann["text"]),
                    theme,
                    size=float(ann.get("size", 12.5)),
                    weight="700",
                    style=italic,
                    anchor=anchor,
                    color=color,
                )
            )

        elif atype == "hline":
            price = float(ann["price"])
            y = mapping.y_of(price)
            x1 = mapping.x_of(resolve_bar_index(ann["start_bar"], dates, display_start)) if "start_bar" in ann else mapping.rect.x
            x2 = mapping.x_of(resolve_bar_index(ann["end_bar"], dates, display_start)) if "end_bar" in ann else mapping.rect.right
            style = ann.get("style", "dashed")
            dash = ' stroke-dasharray="5 3.5"' if style == "dashed" else (' stroke-dasharray="2.5 3"' if style == "dotted" else "")
            svg.append(
                f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" '
                f'stroke="{color}" stroke-width="{float(ann.get("width", 1.3)):.1f}"{dash} />'
            )
            if ann.get("label"):
                pos = ann.get("label_pos", "left")
                lx = x1 + 6.0 if pos == "left" else x2 - 6.0
                anchor = "start" if pos == "left" else "end"
                dy = float(ann.get("label_dy", -5.0))
                svg.append(
                    _halo_text(
                        lx,
                        y + dy,
                        str(ann["label"]),
                        theme,
                        size=10.5,
                        weight="600",
                        anchor=anchor,
                        color=color,
                    )
                )

        elif atype == "event_tag":
            b = resolve_bar_pos(ann["bar"], dates, display_start)
            bi = int(round(b))
            x = mapping.x_of(b)
            pos = ann.get("pos", "above")
            ref_price = float(ann["price"]) if "price" in ann else (float(highs[bi]) if pos == "above" else float(lows[bi]))
            y_ref = mapping.y_of(ref_price)
            offset = -11.0 if pos == "above" else 17.0
            offset += float(ann.get("dy", 0.0))
            ty = max(mapping.rect.y + 13.0, min(mapping.rect.bottom - 5.0, y_ref + offset))
            svg.append(
                _halo_text(
                    x,
                    ty,
                    str(ann["label"]),
                    theme,
                    size=10.5,
                    weight="700",
                    anchor="middle",
                    color=color,
                )
            )

        elif atype == "pane_label":
            x_frac = float(ann.get("x_frac", 0.25))
            y_frac = float(ann.get("y_frac", 0.65))
            lx = mapping.rect.x + mapping.rect.width * x_frac
            ly = mapping.rect.y + mapping.rect.height * y_frac
            svg.append(
                _halo_text(
                    lx,
                    ly,
                    str(ann["text"]),
                    theme,
                    size=float(ann.get("size", 13.0)),
                    weight="700",
                    anchor=ann.get("anchor", "middle"),
                    color=color,
                )
            )

    return svg
