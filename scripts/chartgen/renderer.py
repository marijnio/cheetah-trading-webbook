"""Pure-Python Minervini-inspired SVG chart renderer."""

from __future__ import annotations

import datetime as dt
import math
from html import escape
from pathlib import Path
from typing import Any

import numpy as np

from .annotations import (
    render_background_annotations,
    render_foreground_annotations,
    resolve_bar_index,
)
from .data import OHLCVSeries, load_series_from_spec
from .indicators import (
    compute_avwap,
    compute_ema,
    compute_rs_line,
    compute_sma,
    compute_volume_profile,
    compute_weis_wave,
)
from .layout import (
    AxisMapping,
    Rect,
    compute_price_ticks,
    compute_time_ticks,
    compute_volume_ticks,
)
from .schema import ChartSpec, OverlaySpec, PanelSpec
from .themes import Theme, get_theme


def _dash_attr(style: str) -> str:
    if style == "dashed":
        return ' stroke-dasharray="5 3.5"'
    if style == "dotted":
        return ' stroke-dasharray="2.5 3"'
    return ""


def _tone_stroke(theme: Theme, tone: str) -> str:
    if tone == "primary":
        return theme.ink_primary
    if tone == "tertiary":
        return theme.ink_tertiary
    return theme.ink_secondary


def _format_as_of(d: dt.date) -> str:
    return f"{d.month}/{d.day}/{d.year % 100:02d}"


def _overlay_legend_label(ov: OverlaySpec) -> str:
    if ov.label:
        return ov.label
    if ov.type == "sma":
        return f"SMA({ov.period})"
    if ov.type == "ema":
        return f"EMA({ov.period})"
    if ov.type == "avwap":
        return "AVWAP"
    return "Vol Profile"


def _compute_panel_overlays(
    panel: PanelSpec,
    series: OHLCVSeries,
) -> tuple[list[tuple[OverlaySpec, np.ndarray, int | None]], list[tuple[OverlaySpec, Any]]]:
    """Compute all line overlays and volume profile overlays over full series then slice visible."""
    ds = series.display_start
    line_overlays: list[tuple[OverlaySpec, np.ndarray, int | None]] = []
    vp_overlays: list[tuple[OverlaySpec, Any]] = []

    for ov in panel.overlays:
        if ov.type == "sma":
            assert ov.period is not None
            arr = compute_sma(series.close, ov.period)[ds:]
            line_overlays.append((ov, arr, None))
        elif ov.type == "ema":
            assert ov.period is not None
            arr = compute_ema(series.close, ov.period)[ds:]
            line_overlays.append((ov, arr, None))
        elif ov.type == "avwap":
            assert ov.anchor is not None
            vis_anchor = resolve_bar_index(ov.anchor, series.dates, ds)
            full_anchor = ds + vis_anchor
            arr = compute_avwap(series.high, series.low, series.close, series.volume, full_anchor)[ds:]
            line_overlays.append((ov, arr, vis_anchor))
        elif ov.type == "volume_profile":
            s_idx = resolve_bar_index(ov.start_bar, series.dates, ds) if ov.start_bar is not None else 0
            e_idx = resolve_bar_index(ov.end_bar, series.dates, ds) if ov.end_bar is not None else (series.visible_count - 1)
            vp = compute_volume_profile(
                series.visible_high,
                series.visible_low,
                series.visible_volume,
                start_idx=s_idx,
                end_idx=e_idx,
                bins=ov.bins,
            )
            vp_overlays.append((ov, vp))

    return line_overlays, vp_overlays


def _render_panel_stack(
    panel: PanelSpec,
    series: OHLCVSeries,
    repo_root: Path,
    theme: Theme,
    x_left: float,
    plot_width: float,
    y_cursor: float,
    panel_idx: int,
    show_x_axis: bool,
    marker_id: str,
    marker_sec_id: str,
) -> tuple[list[str], float]:
    """Render one complete panel stack (header + price + volume + subpanes) and return new y_cursor."""
    svg: list[str] = []
    ds = series.display_start
    n = series.visible_count
    vis_dates = series.visible_dates
    vis_o = series.visible_open
    vis_h = series.visible_high
    vis_l = series.visible_low
    vis_c = series.visible_close
    vis_v = series.visible_volume

    line_overlays, vp_overlays = _compute_panel_overlays(panel, series)

    # Determine price bounds cleanly including visible overlays
    all_highs = [float(np.max(vis_h))]
    all_lows = [float(np.min(vis_l))]
    for _, arr, _ in line_overlays:
        valid = arr[~np.isnan(arr)]
        if len(valid) > 0:
            all_highs.append(float(np.max(valid)))
            all_lows.append(float(np.min(valid)))

    raw_lo = min(all_lows)
    raw_hi = max(all_highs)
    if panel.scale == "log":
        ymin = panel.y_min if panel.y_min is not None else raw_lo * 0.92
        ymax = panel.y_max if panel.y_max is not None else raw_hi * 1.07
        ymin = max(0.05, ymin)
    else:
        pad = max((raw_hi - raw_lo) * 0.08, raw_hi * 0.02)
        ymin = panel.y_min if panel.y_min is not None else raw_lo - pad
        ymax = panel.y_max if panel.y_max is not None else raw_hi + pad

    # 1. Top metadata strip (BigCharts-style)
    header_h = 22.0
    svg.append(
        f'<rect x="{x_left:.1f}" y="{y_cursor:.1f}" width="{plot_width:.1f}" height="{header_h:.1f}" '
        f'fill="{theme.header_bg}" stroke="{theme.frame_stroke}" stroke-width="1" />'
    )
    hx = x_left + 8.0
    hy = y_cursor + 14.5
    title_txt = f"{panel.symbol} {panel.timeframe}"
    svg.append(
        f'<text x="{hx:.1f}" y="{hy:.1f}" font-family="{escape(theme.font_mono)}" '
        f'font-size="11" font-weight="700" fill="{theme.ink_primary}">{escape(title_txt)}</text>'
    )
    hx += len(title_txt) * 6.9 + 6.0
    # Bar swatch
    svg.append(
        f'<line x1="{hx:.1f}" y1="{y_cursor + 11.0:.1f}" x2="{hx + 10.0:.1f}" y2="{y_cursor + 11.0:.1f}" '
        f'stroke="{theme.ink_primary}" stroke-width="2.4" />'
    )
    hx += 22.0

    for ov, _, _ in line_overlays:
        lbl = _overlay_legend_label(ov)
        if not lbl:
            continue
        stroke = _tone_stroke(theme, ov.tone)
        dash = _dash_attr(ov.style)
        svg.append(
            f'<text x="{hx:.1f}" y="{hy:.1f}" font-family="{escape(theme.font_mono)}" '
            f'font-size="10.5" font-weight="600" fill="{theme.ink_secondary}">{escape(lbl)}</text>'
        )
        hx += len(lbl) * 6.5 + 5.0
        svg.append(
            f'<line x1="{hx:.1f}" y1="{y_cursor + 11.0:.1f}" x2="{hx + 12.0:.1f}" y2="{y_cursor + 11.0:.1f}" '
            f'stroke="{stroke}" stroke-width="{max(1.8, ov.width):.1f}"{dash} />'
        )
        hx += 22.0

    as_of_str = panel.as_of or _format_as_of(vis_dates[-1])
    svg.append(
        f'<text x="{x_left + plot_width - 8.0:.1f}" y="{hy:.1f}" text-anchor="end" '
        f'font-family="{escape(theme.font_mono)}" font-size="10.5" font-weight="600" '
        f'fill="{theme.ink_primary}">{escape(as_of_str)}</text>'
    )
    y_cursor += header_h

    # 2. Price plot box
    price_rect = Rect(x_left, y_cursor, plot_width, float(panel.price_height))
    pad_x = max(8.0, min(14.0, plot_width / max(n * 1.8, 1.0)))
    price_map = AxisMapping(price_rect, n, ymin, ymax, scale=panel.scale, pad_x=pad_x)
    clip_price = f"clip-price-{panel_idx}"

    svg.append(
        f'<rect x="{price_rect.x:.1f}" y="{price_rect.y:.1f}" width="{price_rect.width:.1f}" '
        f'height="{price_rect.height:.1f}" fill="{theme.plot_bg}" />'
    )

    # Gridlines (horizontal price ticks + vertical month boundaries)
    price_ticks = compute_price_ticks(ymin, ymax, panel.scale, price_rect.height)
    time_ticks = compute_time_ticks(vis_dates, price_map.x_of)

    for val, _ in price_ticks:
        gy = price_map.y_of(val)
        svg.append(
            f'<line x1="{price_rect.x:.1f}" y1="{gy:.1f}" x2="{price_rect.right:.1f}" y2="{gy:.1f}" '
            f'stroke="{theme.grid_stroke}" stroke-width="1" />'
        )
    for b_idx, _ in time_ticks:
        gx = price_map.x_of(b_idx)
        svg.append(
            f'<line x1="{gx:.1f}" y1="{price_rect.y:.1f}" x2="{gx:.1f}" y2="{price_rect.bottom:.1f}" '
            f'stroke="{theme.grid_stroke}" stroke-width="1" />'
        )

    # Clipped content inside price box
    svg.append(f'<g clip-path="url(#{clip_price})">')

    # Zone background annotations
    svg.extend(render_background_annotations(panel.annotations, price_map, series.dates, ds, theme))

    # Docked horizontal Volume Profile
    for ov, vp in vp_overlays:
        max_v = float(np.max(vp.bin_volumes)) if len(vp.bin_volumes) else 1.0
        max_w = price_rect.width * ov.max_width_pct
        for b_idx, (bl, bh, bv) in enumerate(zip(vp.bin_lows, vp.bin_highs, vp.bin_volumes)):
            y_top = price_map.y_of(bh)
            y_bot = price_map.y_of(bl)
            bar_h = max(1.5, y_bot - y_top - 1.0)
            bar_w = (bv / max_v) * max_w if max_v > 0 else 0.0
            bx = price_rect.x if ov.dock == "left" else (price_rect.right - bar_w)
            opac = theme.vp_vpoc_opacity if b_idx == vp.vpoc_bin else theme.vp_bar_opacity
            svg.append(
                f'<rect x="{bx:.1f}" y="{y_top:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" '
                f'fill="{theme.vp_bar_fill}" fill-opacity="{opac:.2f}" />'
            )
        if ov.show_levels:
            for lbl_txt, p_lvl, dash in (
                (f"VAH ${vp.vah_price:.2f}", vp.vah_price, "4,3"),
                (f"VPOC ${vp.vpoc_price:.2f}", vp.vpoc_price, ""),
                (f"VAL ${vp.val_price:.2f}", vp.val_price, "4,3"),
            ):
                ly = price_map.y_of(p_lvl)
                d_attr = f' stroke-dasharray="{dash}"' if dash else ""
                w_line = "1.4" if lbl_txt.startswith("VPOC") else "1.0"
                svg.append(
                    f'<line x1="{price_rect.x:.1f}" y1="{ly:.1f}" x2="{price_rect.right:.1f}" y2="{ly:.1f}" '
                    f'stroke="{theme.ink_secondary}" stroke-width="{w_line}"{d_attr} />'
                )
            if vp.lvn_price is not None:
                ly = price_map.y_of(vp.lvn_price)
                svg.append(
                    f'<line x1="{price_rect.x:.1f}" y1="{ly:.1f}" x2="{price_rect.right:.1f}" y2="{ly:.1f}" '
                    f'stroke="{theme.ink_tertiary}" stroke-width="1.0" stroke-dasharray="2,3" />'
                )

    # Indicator overlay curves (SMA / EMA / AVWAP)
    for ov, arr, vis_anchor in line_overlays:
        pts: list[str] = []
        for i in range(n):
            val = arr[i]
            if np.isnan(val):
                continue
            pts.append(f"{price_map.x_of(i):.1f},{price_map.y_of(float(val)):.1f}")
        if len(pts) >= 2:
            stroke = _tone_stroke(theme, ov.tone)
            dash = _dash_attr(ov.style)
            svg.append(
                f'<polyline points="{" ".join(pts)}" fill="none" stroke="{stroke}" '
                f'stroke-width="{ov.width:.1f}"{dash} />'
            )
        if vis_anchor is not None and not np.isnan(arr[vis_anchor]):
            ax = price_map.x_of(vis_anchor)
            ay = price_map.y_of(float(arr[vis_anchor]))
            svg.append(
                f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="3.2" fill="{_tone_stroke(theme, ov.tone)}" '
                f'stroke="{theme.plot_bg}" stroke-width="1.0" />'
            )

    # Highlight lookup for price bars
    bar_hi_map: dict[int, str] = {}
    for bh in panel.bar_highlights:
        b_idx = resolve_bar_index(bh["bar"], series.dates, ds)
        bar_hi_map[b_idx] = str(bh.get("style", "bold"))

    # Price bars (HLC / OHLC / Candle / Line)
    dx = price_map.dx
    tick_len = max(2.2, min(5.5, dx * 0.40))
    base_stroke_w = max(1.05, min(2.0, dx * 0.24))

    if panel.bar_style == "line":
        pts = [f"{price_map.x_of(i):.1f},{price_map.y_of(float(vis_c[i])):.1f}" for i in range(n)]
        svg.append(
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="{theme.ink_primary}" stroke-width="1.6" />'
        )
    else:
        for i in range(n):
            x = price_map.x_of(i)
            yo = price_map.y_of(float(vis_o[i]))
            yh = price_map.y_of(float(vis_h[i]))
            yl = price_map.y_of(float(vis_l[i]))
            yc = price_map.y_of(float(vis_c[i]))
            if abs(yl - yh) < 1.5:
                yh -= 0.75
                yl += 0.75
            hi_style = bar_hi_map.get(i)
            sw = base_stroke_w * (1.7 if hi_style == "bold" else 1.0)
            bar_color = theme.ink_primary

            if hi_style == "band":
                bw = max(4.0, dx * 0.75)
                svg.append(
                    f'<rect x="{x - bw * 0.5:.1f}" y="{price_rect.y:.1f}" width="{bw:.1f}" '
                    f'height="{price_rect.height:.1f}" fill="{theme.zone_fill}" fill-opacity="{theme.zone_opacity:.3f}" />'
                )

            if panel.bar_style == "candle":
                cw = max(3.0, min(8.0, dx * 0.62))
                svg.append(f'<line x1="{x:.1f}" y1="{yh:.1f}" x2="{x:.1f}" y2="{yl:.1f}" stroke="{bar_color}" stroke-width="1.1" />')
                body_top = min(yo, yc)
                body_h = max(1.5, abs(yc - yo))
                is_up = vis_c[i] >= vis_o[i]
                fill = theme.plot_bg if is_up else bar_color
                svg.append(
                    f'<rect x="{x - cw * 0.5:.1f}" y="{body_top:.1f}" width="{cw:.1f}" height="{body_h:.1f}" '
                    f'fill="{fill}" stroke="{bar_color}" stroke-width="1.1" />'
                )
            else:
                # HLC or OHLC stem + ticks
                svg.append(
                    f'<line x1="{x:.1f}" y1="{yh:.1f}" x2="{x:.1f}" y2="{yl:.1f}" '
                    f'stroke="{bar_color}" stroke-width="{sw:.2f}" stroke-linecap="butt" />'
                )
                svg.append(
                    f'<line x1="{x:.1f}" y1="{yc:.1f}" x2="{x + tick_len:.1f}" y2="{yc:.1f}" '
                    f'stroke="{bar_color}" stroke-width="{sw:.2f}" stroke-linecap="butt" />'
                )
                if panel.bar_style == "ohlc":
                    svg.append(
                        f'<line x1="{x - tick_len:.1f}" y1="{yo:.1f}" x2="{x:.1f}" y2="{yo:.1f}" '
                        f'stroke="{bar_color}" stroke-width="{sw:.2f}" stroke-linecap="butt" />'
                    )

    # Foreground annotations inside price plot
    svg.extend(
        render_foreground_annotations(
            panel.annotations,
            price_map,
            series.dates,
            ds,
            vis_h,
            vis_l,
            theme,
            marker_id,
            marker_sec_id,
        )
    )
    svg.append("</g>")

    # Price box outer frame
    svg.append(
        f'<rect x="{price_rect.x:.1f}" y="{price_rect.y:.1f}" width="{price_rect.width:.1f}" '
        f'height="{price_rect.height:.1f}" fill="none" stroke="{theme.frame_stroke}" stroke-width="1.1" />'
    )

    # Right-side price ticks + optional vertical label
    tick_x = price_rect.right + 7.0
    for val, lbl in price_ticks:
        ty = price_map.y_of(val) + 3.5
        if price_rect.y + 7.0 <= ty <= price_rect.bottom - 2.0:
            svg.append(
                f'<text x="{tick_x:.1f}" y="{ty:.1f}" font-family="{escape(theme.font_mono)}" '
                f'font-size="10.5" font-weight="600" fill="{theme.ink_primary}">{escape(lbl)}</text>'
            )

    if panel.y_axis_label:
        lx = price_rect.right + 56.0
        ly = price_rect.y + price_rect.height * 0.5
        svg.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" '
            f'transform="rotate(-90 {lx:.1f} {ly:.1f})" font-family="{escape(theme.font_sans)}" '
            f'font-size="10" font-weight="500" fill="{theme.ink_secondary}">{escape(panel.y_axis_label)}</text>'
        )

    y_cursor += price_rect.height + 3.0

    # Track bottom-most axis mapping for X-axis labels
    bottom_map = price_map
    bottom_rect = price_rect

    # 3. Volume sub-pane
    if panel.volume and panel.volume.enabled:
        vol_spec = panel.volume
        vol_header_h = 19.0
        svg.append(
            f'<rect x="{x_left:.1f}" y="{y_cursor:.1f}" width="{plot_width:.1f}" height="{vol_header_h:.1f}" '
            f'fill="{theme.header_bg}" stroke="{theme.frame_stroke}" stroke-width="1" />'
        )
        vhx = x_left + 8.0
        vhy = y_cursor + 13.0
        svg.append(
            f'<text x="{vhx:.1f}" y="{vhy:.1f}" font-family="{escape(theme.font_mono)}" '
            f'font-size="10.5" font-weight="700" fill="{theme.ink_primary}">Volume</text>'
        )
        vhx += 48.0
        svg.append(
            f'<line x1="{vhx:.1f}" y1="{y_cursor + 9.5:.1f}" x2="{vhx + 10.0:.1f}" y2="{y_cursor + 9.5:.1f}" '
            f'stroke="{theme.ink_primary}" stroke-width="2.4" />'
        )
        if vol_spec.adv_period:
            vhx += 22.0
            adv_lbl = f"ADV({vol_spec.adv_period})"
            svg.append(
                f'<text x="{vhx:.1f}" y="{vhy:.1f}" font-family="{escape(theme.font_mono)}" '
                f'font-size="10" font-weight="600" fill="{theme.ink_secondary}">{escape(adv_lbl)}</text>'
            )
            vhx += len(adv_lbl) * 6.3 + 5.0
            svg.append(
                f'<line x1="{vhx:.1f}" y1="{y_cursor + 9.5:.1f}" x2="{vhx + 11.0:.1f}" y2="{y_cursor + 9.5:.1f}" '
                f'stroke="{theme.ink_secondary}" stroke-width="1.4" stroke-dasharray="4,2" />'
            )

        y_cursor += vol_header_h

        vol_rect = Rect(x_left, y_cursor, plot_width, float(vol_spec.height))
        vmax_raw = float(np.max(vis_v)) if len(vis_v) else 1.0
        vol_ticks, unit_lbl, vol_top = compute_volume_ticks(vmax_raw, vol_spec.unit, vol_rect.height)
        vol_map = AxisMapping(vol_rect, n, 0.0, vol_top, scale="linear", pad_x=pad_x)
        clip_vol = f"clip-vol-{panel_idx}"

        svg.append(
            f'<rect x="{vol_rect.x:.1f}" y="{vol_rect.y:.1f}" width="{vol_rect.width:.1f}" '
            f'height="{vol_rect.height:.1f}" fill="{theme.plot_bg}" />'
        )
        for v_val, _ in vol_ticks:
            if v_val <= 0:
                continue
            gy = vol_map.y_of(v_val)
            svg.append(
                f'<line x1="{vol_rect.x:.1f}" y1="{gy:.1f}" x2="{vol_rect.right:.1f}" y2="{gy:.1f}" '
                f'stroke="{theme.grid_stroke}" stroke-width="1" />'
            )
        for b_idx, _ in time_ticks:
            gx = vol_map.x_of(b_idx)
            svg.append(
                f'<line x1="{gx:.1f}" y1="{vol_rect.y:.1f}" x2="{gx:.1f}" y2="{vol_rect.bottom:.1f}" '
                f'stroke="{theme.grid_stroke}" stroke-width="1" />'
            )

        vol_hi_map: dict[int, str] = {}
        for vh in vol_spec.bar_highlights:
            b_idx = resolve_bar_index(vh["bar"], series.dates, ds)
            vol_hi_map[b_idx] = str(vh.get("style", "solid"))

        svg.append(f'<g clip-path="url(#{clip_vol})">')
        bar_w = max(1.6, min(6.5, dx * 0.52))
        for i in range(n):
            vx = vol_map.x_of(i)
            vy = vol_map.y_of(float(vis_v[i]))
            bh = max(1.0, vol_rect.bottom - vy)
            vstyle = vol_hi_map.get(i, "normal")
            if vstyle == "hollow":
                svg.append(
                    f'<rect x="{vx - bar_w * 0.5:.1f}" y="{vy:.1f}" width="{max(2.4, bar_w):.1f}" '
                    f'height="{bh:.1f}" fill="{theme.volume_bar_hollow_fill}" stroke="{theme.ink_primary}" stroke-width="1.3" />'
                )
            elif vstyle == "muted":
                svg.append(
                    f'<rect x="{vx - bar_w * 0.5:.1f}" y="{vy:.1f}" width="{bar_w:.1f}" '
                    f'height="{bh:.1f}" fill="{theme.volume_bar_muted}" />'
                )
            elif vstyle == "bold":
                bw = max(bar_w * 1.25, 2.8)
                svg.append(
                    f'<rect x="{vx - bw * 0.5:.1f}" y="{vy:.1f}" width="{bw:.1f}" '
                    f'height="{bh:.1f}" fill="{theme.ink_primary}" />'
                )
            else:
                svg.append(
                    f'<rect x="{vx - bar_w * 0.5:.1f}" y="{vy:.1f}" width="{bar_w:.1f}" '
                    f'height="{bh:.1f}" fill="{theme.volume_bar}" />'
                )

        if vol_spec.adv_period:
            adv_arr = compute_sma(series.volume, int(vol_spec.adv_period))[ds:]
            pts = [
                f"{vol_map.x_of(i):.1f},{vol_map.y_of(float(adv_arr[i])):.1f}"
                for i in range(n)
                if not np.isnan(adv_arr[i])
            ]
            if len(pts) >= 2:
                svg.append(
                    f'<polyline points="{" ".join(pts)}" fill="none" stroke="{theme.ink_secondary}" '
                    f'stroke-width="1.3" stroke-dasharray="4,2" />'
                )

        if vol_spec.annotations:
            svg.extend(
                render_foreground_annotations(
                    vol_spec.annotations,
                    vol_map,
                    series.dates,
                    ds,
                    vis_v,
                    np.zeros_like(vis_v),
                    theme,
                    marker_id,
                    marker_sec_id,
                )
            )
        svg.append("</g>")

        svg.append(
            f'<rect x="{vol_rect.x:.1f}" y="{vol_rect.y:.1f}" width="{vol_rect.width:.1f}" '
            f'height="{vol_rect.height:.1f}" fill="none" stroke="{theme.frame_stroke}" stroke-width="1.1" />'
        )

        # Right-side volume ticks + rotated Millions/Thousands label
        for v_val, lbl in vol_ticks:
            ty = vol_map.y_of(v_val) + 3.0
            if vol_rect.y + 6.0 <= ty <= vol_rect.bottom + 2.0:
                svg.append(
                    f'<text x="{tick_x:.1f}" y="{ty:.1f}" font-family="{escape(theme.font_mono)}" '
                    f'font-size="10" font-weight="600" fill="{theme.ink_primary}">{escape(lbl)}</text>'
                )

        v_axis_lbl = vol_spec.y_axis_label or unit_lbl
        vx_lbl = vol_rect.right + 56.0
        vy_lbl = vol_rect.y + vol_rect.height * 0.5
        svg.append(
            f'<text x="{vx_lbl:.1f}" y="{vy_lbl:.1f}" text-anchor="middle" '
            f'transform="rotate(-90 {vx_lbl:.1f} {vy_lbl:.1f})" font-family="{escape(theme.font_sans)}" '
            f'font-size="10" font-weight="500" fill="{theme.ink_secondary}">{escape(v_axis_lbl)}</text>'
        )

        y_cursor += vol_rect.height + 3.0
        bottom_map = vol_map
        bottom_rect = vol_rect

    # 4. Optional additional subpanes (RS / Weis Wave)
    for sp_idx, sp in enumerate(panel.subpanes):
        sp_header_h = 19.0
        svg.append(
            f'<rect x="{x_left:.1f}" y="{y_cursor:.1f}" width="{plot_width:.1f}" height="{sp_header_h:.1f}" '
            f'fill="{theme.header_bg}" stroke="{theme.frame_stroke}" stroke-width="1" />'
        )
        sp_title = sp.label or ("Relative Strength" if sp.type == "rs" else "Weis Wave Volume")
        svg.append(
            f'<text x="{x_left + 8.0:.1f}" y="{y_cursor + 13.0:.1f}" font-family="{escape(theme.font_mono)}" '
            f'font-size="10.5" font-weight="700" fill="{theme.ink_primary}">{escape(sp_title)}</text>'
        )
        y_cursor += sp_header_h
        sp_rect = Rect(x_left, y_cursor, plot_width, float(sp.height))
        svg.append(
            f'<rect x="{sp_rect.x:.1f}" y="{sp_rect.y:.1f}" width="{sp_rect.width:.1f}" '
            f'height="{sp_rect.height:.1f}" fill="{theme.plot_bg}" />'
        )
        clip_sp = f"clip-sp-{panel_idx}-{sp_idx}"

        if sp.type == "rs":
            assert sp.benchmark_data is not None
            bench = load_series_from_spec(sp.benchmark_data, repo_root)
            min_len = min(len(series.close), len(bench.close))
            rs_vals = compute_rs_line(
                series.close[-min_len:],
                bench.close[-min_len:],
                mode=sp.mode,
                ma_period=sp.ma_period,
            )[-n:]
            valid = rs_vals[~np.isnan(rs_vals)]
            r_min = float(np.min(valid)) if len(valid) else -5.0
            r_max = float(np.max(valid)) if len(valid) else 5.0
            r_pad = max((r_max - r_min) * 0.12, 0.5)
            r_min -= r_pad
            r_max += r_pad
            if sp.mode == "mansfield":
                r_min = min(r_min, -1.5)
                r_max = max(r_max, 1.5)
            if r_max <= r_min:
                r_max = r_min + 1.0
            sp_ticks = compute_price_ticks(r_min, r_max, "linear", sp_rect.height, min_px_gap=22.0)
            sp_map = AxisMapping(sp_rect, n, r_min, r_max, scale="linear", pad_x=pad_x)
            sp_axis_lbl = "Mansfield RS" if sp.mode == "mansfield" else "RS Ratio"

            for t_val, _ in sp_ticks:
                gy = sp_map.y_of(t_val)
                if sp_rect.y + 4.0 <= gy <= sp_rect.bottom - 4.0:
                    svg.append(
                        f'<line x1="{sp_rect.x:.1f}" y1="{gy:.1f}" x2="{sp_rect.right:.1f}" y2="{gy:.1f}" '
                        f'stroke="{theme.grid_stroke}" stroke-width="1" />'
                    )
            for b_idx, _ in time_ticks:
                gx = sp_map.x_of(b_idx)
                svg.append(
                    f'<line x1="{gx:.1f}" y1="{sp_rect.y:.1f}" x2="{gx:.1f}" y2="{sp_rect.bottom:.1f}" '
                    f'stroke="{theme.grid_stroke}" stroke-width="1" />'
                )

            svg.append(f'<g clip-path="url(#{clip_sp})">')
            if sp.mode == "mansfield":
                zy = sp_map.y_of(0.0)
                svg.append(
                    f'<line x1="{sp_rect.x:.1f}" y1="{zy:.1f}" x2="{sp_rect.right:.1f}" y2="{zy:.1f}" '
                    f'stroke="{theme.ink_secondary}" stroke-width="1.2" stroke-dasharray="5 3.5" />'
                )
            pts = [
                f"{sp_map.x_of(i):.1f},{sp_map.y_of(float(rs_vals[i])):.1f}"
                for i in range(n)
                if not np.isnan(rs_vals[i])
            ]
            if len(pts) >= 2:
                svg.append(
                    f'<polyline points="{" ".join(pts)}" fill="none" stroke="{theme.ink_primary}" stroke-width="1.5" />'
                )
            if sp.annotations:
                svg.extend(
                    render_foreground_annotations(
                        sp.annotations,
                        sp_map,
                        series.dates,
                        ds,
                        rs_vals,
                        rs_vals,
                        theme,
                        marker_id,
                        marker_sec_id,
                    )
                )
            svg.append("</g>")
        else:
            dirs, wvols = compute_weis_wave(series.close, series.volume, sp.reversal_pct)
            vis_dirs = dirs[ds:]
            vis_wv = wvols[ds:]
            wmax = float(np.max(vis_wv)) if len(vis_wv) else 1.0
            sp_ticks, sp_axis_lbl, w_top = compute_volume_ticks(wmax, "auto", sp_rect.height)
            sp_map = AxisMapping(sp_rect, n, 0.0, w_top, scale="linear", pad_x=pad_x)

            for t_val, _ in sp_ticks:
                if t_val <= 0:
                    continue
                gy = sp_map.y_of(t_val)
                svg.append(
                    f'<line x1="{sp_rect.x:.1f}" y1="{gy:.1f}" x2="{sp_rect.right:.1f}" y2="{gy:.1f}" '
                    f'stroke="{theme.grid_stroke}" stroke-width="1" />'
                )
            for b_idx, _ in time_ticks:
                gx = sp_map.x_of(b_idx)
                svg.append(
                    f'<line x1="{gx:.1f}" y1="{sp_rect.y:.1f}" x2="{gx:.1f}" y2="{sp_rect.bottom:.1f}" '
                    f'stroke="{theme.grid_stroke}" stroke-width="1" />'
                )

            svg.append(f'<g clip-path="url(#{clip_sp})">')
            bw = max(1.8, min(6.5, dx * 0.55))
            for i in range(n):
                wx = sp_map.x_of(i)
                wy = sp_map.y_of(float(vis_wv[i]))
                bh = max(1.0, sp_rect.bottom - wy)
                fill = theme.ink_primary if vis_dirs[i] > 0 else theme.volume_bar_muted
                svg.append(f'<rect x="{wx - bw * 0.5:.1f}" y="{wy:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" />')
            if sp.annotations:
                svg.extend(
                    render_foreground_annotations(
                        sp.annotations,
                        sp_map,
                        series.dates,
                        ds,
                        vis_wv,
                        np.zeros_like(vis_wv),
                        theme,
                        marker_id,
                        marker_sec_id,
                    )
                )
            svg.append("</g>")

        svg.append(
            f'<rect x="{sp_rect.x:.1f}" y="{sp_rect.y:.1f}" width="{sp_rect.width:.1f}" '
            f'height="{sp_rect.height:.1f}" fill="none" stroke="{theme.frame_stroke}" stroke-width="1.1" />'
        )
        for t_val, lbl in sp_ticks:
            ty = sp_map.y_of(t_val) + 3.0
            if sp_rect.y + 6.0 <= ty <= sp_rect.bottom + 2.0:
                svg.append(
                    f'<text x="{tick_x:.1f}" y="{ty:.1f}" font-family="{escape(theme.font_mono)}" '
                    f'font-size="10" font-weight="600" fill="{theme.ink_primary}">{escape(lbl)}</text>'
                )
        spx_lbl = sp_rect.right + 56.0
        spy_lbl = sp_rect.y + sp_rect.height * 0.5
        svg.append(
            f'<text x="{spx_lbl:.1f}" y="{spy_lbl:.1f}" text-anchor="middle" '
            f'transform="rotate(-90 {spx_lbl:.1f} {spy_lbl:.1f})" font-family="{escape(theme.font_sans)}" '
            f'font-size="10" font-weight="500" fill="{theme.ink_secondary}">{escape(sp_axis_lbl)}</text>'
        )
        y_cursor += sp_rect.height + 3.0
        bottom_map = sp_map
        bottom_rect = sp_rect

    # 5. X-axis month/year labels
    if show_x_axis:
        for b_idx, lbl in time_ticks:
            tx = bottom_map.x_of(b_idx)
            svg.append(
                f'<text x="{tx:.1f}" y="{bottom_rect.bottom + 14.0:.1f}" text-anchor="middle" '
                f'font-family="{escape(theme.font_mono)}" font-size="10.5" font-weight="600" '
                f'fill="{theme.ink_primary}">{escape(lbl)}</text>'
            )
        y_cursor += 20.0

    return svg, y_cursor


def _collect_clip_rects(
    spec: ChartSpec,
    x_left: float,
    plot_width: float,
) -> list[tuple[str, Rect]]:
    """Precompute exact clipPath rectangles matching `_render_panel_stack` vertical cursor."""
    clips: list[tuple[str, Rect]] = []
    y = 14.0
    if spec.title or spec.stat_badge:
        y += 30.0

    for p_idx, panel in enumerate(spec.panels):
        y += 22.0  # panel header
        clips.append((f"clip-price-{p_idx}", Rect(x_left, y, plot_width, float(panel.price_height))))
        y += float(panel.price_height) + 3.0

        if panel.volume and panel.volume.enabled:
            y += 19.0
            clips.append((f"clip-vol-{p_idx}", Rect(x_left, y, plot_width, float(panel.volume.height))))
            y += float(panel.volume.height) + 3.0

        for sp_idx, sp in enumerate(panel.subpanes):
            y += 19.0
            clips.append((f"clip-sp-{p_idx}-{sp_idx}", Rect(x_left, y, plot_width, float(sp.height))))
            y += float(sp.height) + 3.0

        y += 20.0  # X-axis
        if spec.layout == "dual_stack" and p_idx == 0:
            y += 8.0
    return clips


def render_chart_svg(
    spec: ChartSpec,
    theme: Theme,
    repo_root: Path,
    series_list: list[OHLCVSeries] | None = None,
) -> str:
    """Render a `ChartSpec` in the given `Theme` into a complete standalone SVG string."""
    width = float(spec.width)
    margin_left = 18.0
    margin_right = 72.0
    plot_width = width - margin_left - margin_right

    if series_list is None:
        series_list = [load_series_from_spec(p.data, repo_root) for p in spec.panels]

    marker_id = f"arrow-{spec.id}"
    marker_sec_id = f"arrow-sec-{spec.id}"
    clips = _collect_clip_rects(spec, margin_left, plot_width)

    body: list[str] = []
    y_cursor = 14.0

    # Super-header banner (Meridian Bioscience Inc. (VIVO) - Jan 2007   +118% in 15 Months)
    if spec.title or spec.stat_badge:
        if spec.title:
            body.append(
                f'<text x="{margin_left:.1f}" y="{y_cursor + 17.0:.1f}" '
                f'font-family="{escape(theme.font_sans)}" font-size="15" font-weight="700" '
                f'fill="{theme.ink_primary}">{escape(spec.title)}</text>'
            )
        if spec.stat_badge:
            body.append(
                f'<text x="{margin_left + plot_width:.1f}" y="{y_cursor + 17.0:.1f}" text-anchor="end" '
                f'font-family="{escape(theme.font_sans)}" font-size="12.5" font-weight="600" '
                f'fill="{theme.ink_secondary}">{escape(spec.stat_badge)}</text>'
            )
        y_cursor += 30.0

    for p_idx, (panel, series) in enumerate(zip(spec.panels, series_list)):
        panel_svg, y_cursor = _render_panel_stack(
            panel=panel,
            series=series,
            repo_root=repo_root,
            theme=theme,
            x_left=margin_left,
            plot_width=plot_width,
            y_cursor=y_cursor,
            panel_idx=p_idx,
            show_x_axis=True,
            marker_id=marker_id,
            marker_sec_id=marker_sec_id,
        )
        body.extend(panel_svg)

        if spec.layout == "dual_stack" and p_idx == 0:
            # Crisp 2px stack separator matching AMGN/NASDAQ plate
            sep_y = y_cursor + 1.0
            body.append(
                f'<line x1="{margin_left:.1f}" y1="{sep_y:.1f}" x2="{margin_left + plot_width:.1f}" '
                f'y2="{sep_y:.1f}" stroke="{theme.ink_primary}" stroke-width="2.0" />'
            )
            y_cursor += 8.0

    total_height = int(math.ceil(y_cursor + 8.0))
    aria_title = spec.title or f"{spec.panels[0].symbol} {spec.panels[0].timeframe} Chart"

    defs = [
        "<defs>",
        f'  <marker id="{marker_id}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        f'    <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{theme.annotation_primary}" />',
        "  </marker>",
        f'  <marker id="{marker_sec_id}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">',
        f'    <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{theme.annotation_secondary}" />',
        "  </marker>",
    ]
    for cid, rect in clips:
        defs.append(
            f'  <clipPath id="{cid}"><rect x="{rect.x:.1f}" y="{rect.y:.1f}" '
            f'width="{rect.width:.1f}" height="{rect.height:.1f}" /></clipPath>'
        )
    defs.append("</defs>")

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(width)} {total_height}" '
        f'width="{int(width)}" height="{total_height}" role="img" aria-label="{escape(aria_title)}">',
        f"<title>{escape(aria_title)}</title>",
        *defs,
        f'<rect x="0" y="0" width="{int(width)}" height="{total_height}" fill="{theme.canvas_bg}" />',
        *body,
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def render_chart_file(
    spec: ChartSpec,
    out_dir: Path,
    repo_root: Path,
) -> Path:
    """Render the canonical Light SVG `<id>.svg` for a ChartSpec."""
    out_dir.mkdir(parents=True, exist_ok=True)
    theme = get_theme()
    series_list = [load_series_from_spec(p.data, repo_root) for p in spec.panels]

    svg_path = out_dir / f"{spec.id}.svg"
    svg_path.write_text(render_chart_svg(spec, theme, repo_root, series_list), encoding="utf-8")
    return svg_path
