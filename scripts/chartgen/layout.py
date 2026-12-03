"""Coordinate transforms, tick generation, and multi-pane layout math."""

from __future__ import annotations

import datetime as dt
import math
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Rect:
    x: float
    y: float
    width: float
    height: float

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height


@dataclass(frozen=True)
class AxisMapping:
    """Maps bar index and price/value to SVG pixel coordinates."""

    rect: Rect
    bar_count: int
    y_min: float
    y_max: float
    scale: Literal["log", "linear"] = "log"
    pad_x: float = 10.0

    def __post_init__(self) -> None:
        if self.bar_count <= 0:
            raise ValueError("AxisMapping requires bar_count > 0.")
        if self.y_min >= self.y_max:
            raise ValueError(f"AxisMapping requires y_min < y_max ({self.y_min} >= {self.y_max}).")
        if self.scale == "log" and self.y_min <= 0:
            raise ValueError(f"Log scale requires y_min > 0 (got {self.y_min}).")

    @property
    def dx(self) -> float:
        usable = max(1.0, self.rect.width - 2.0 * self.pad_x)
        if self.bar_count == 1:
            return usable
        return usable / (self.bar_count - 1)

    def x_of(self, bar_idx: float) -> float:
        if self.bar_count == 1:
            return self.rect.x + self.rect.width * 0.5
        return self.rect.x + self.pad_x + float(bar_idx) * self.dx

    def y_of(self, value: float) -> float:
        if self.scale == "log":
            if value <= 0:
                raise ValueError(f"Log scale cannot transform non-positive value {value}.")
            lo = math.log10(self.y_min)
            hi = math.log10(self.y_max)
            t = (math.log10(value) - lo) / (hi - lo)
        else:
            t = (float(value) - self.y_min) / (self.y_max - self.y_min)
        return self.rect.bottom - t * self.rect.height


def format_price_tick(value: float, step_hint: float | None = None) -> str:
    """Format a price tick cleanly without trailing noise."""
    if value >= 100:
        if abs(value - round(value)) < 1e-6:
            return f"{int(round(value))}"
        return f"{value:.1f}"
    if value >= 10:
        if abs(value - round(value)) < 1e-6:
            return f"{int(round(value))}"
        return f"{value:.2f}".rstrip("0").rstrip(".")
    if step_hint is not None and step_hint >= 0.24:
        return f"{value:.2f}"
    if abs(value - round(value)) < 1e-6:
        return f"{value:.2f}"
    return f"{value:.2f}"


def compute_price_ticks(
    ymin: float,
    ymax: float,
    scale: Literal["log", "linear"],
    plot_height: float,
    min_px_gap: float = 24.0,
) -> list[tuple[float, str]]:
    """Generate human-friendly non-overlapping price ticks for log or linear Y-axes."""
    if ymin >= ymax:
        return [(ymin, format_price_tick(ymin))]

    max_ticks = max(3, int(plot_height // min_px_gap))
    span = ymax - ymin

    if scale == "linear":
        raw_step = span / max_ticks
        mag = 10 ** math.floor(math.log10(max(raw_step, 1e-9)))
        chosen_step = mag
        for mult in (1.0, 2.0, 2.5, 5.0, 10.0):
            cand = mult * mag
            if span / cand <= max_ticks:
                chosen_step = cand
                break
        start_val = math.ceil(ymin / chosen_step) * chosen_step
        ticks: list[tuple[float, str]] = []
        cur = start_val
        while cur <= ymax + chosen_step * 1e-6:
            if ymin <= cur <= ymax:
                ticks.append((cur, format_price_tick(cur, chosen_step)))
            cur += chosen_step
        return ticks

    # Log scale: clean multi-decade candidate ladders
    log_span = math.log10(ymax) - math.log10(ymin)
    base_steps = [1.0, 1.1, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6, 1.75, 1.8, 2.0, 2.25, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 9.0]
    fine_steps = [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]
    coarse_steps = [1.0, 1.5, 2.0, 3.0, 5.0, 7.0]

    def _build_candidates(steps: list[float]) -> list[float]:
        min_exp = math.floor(math.log10(ymin)) - 1
        max_exp = math.ceil(math.log10(ymax)) + 1
        out: list[float] = []
        for exp in range(min_exp, max_exp + 1):
            mult = 10.0**exp
            for s in steps:
                val = s * mult
                if ymin * 0.999 <= val <= ymax * 1.001:
                    out.append(val)
        return sorted(set(round(v, 8) for v in out))

    # If the log span is narrow (e.g. $35-$55 or $4-$18), linear-style nice steps work best on a log axis too
    candidates: list[float] = []
    if ymax / ymin <= 3.8:
        raw_step = span / max_ticks
        mag = 10 ** math.floor(math.log10(max(raw_step, 1e-9)))
        for mult in (0.25, 0.5, 1.0, 2.0, 2.5, 5.0, 10.0):
            cand_step = mult * mag
            if span / cand_step <= max_ticks * 1.15:
                v = math.ceil(ymin / cand_step) * cand_step
                while v <= ymax + 1e-9:
                    candidates.append(round(v, 8))
                    v += cand_step
                break
    if not candidates:
        candidates = _build_candidates(base_steps if log_span < 0.6 else fine_steps)
        if len(candidates) > max_ticks * 1.6:
            candidates = _build_candidates(coarse_steps)

    # Filter greedily in pixel space so no two labels ever collide
    lo_l = math.log10(ymin)
    hi_l = math.log10(ymax)
    kept: list[float] = []
    last_y: float | None = None
    for val in candidates:
        t = (math.log10(max(val, ymin)) - lo_l) / (hi_l - lo_l)
        y_px = (1.0 - t) * plot_height
        if last_y is None or abs(last_y - y_px) >= min_px_gap:
            kept.append(val)
            last_y = y_px

    step_hint = (kept[1] - kept[0]) if len(kept) >= 2 else None
    return [(v, format_price_tick(v, step_hint)) for v in kept]


def compute_time_ticks(
    dates: list[dt.date],
    x_of_fn,
    min_px_gap: float = 34.0,
) -> list[tuple[int, str]]:
    """Pick clean month/year boundary tick positions aligned to the first bar of each month."""
    if not dates:
        return []
    raw: list[tuple[int, str]] = []
    seen_ym: set[tuple[int, int]] = set()
    prev_year: int | None = None

    for idx, d in enumerate(dates):
        ym = (d.year, d.month)
        if ym not in seen_ym:
            seen_ym.add(ym)
            if prev_year is not None and d.year != prev_year:
                label = f"{d.year % 100:02d}"
            else:
                label = d.strftime("%b")
            raw.append((idx, label))
            prev_year = d.year

    # Avoid crowding at index 0 or dense monthly labels
    filtered: list[tuple[int, str]] = []
    last_x: float | None = None
    for idx, label in raw:
        x = x_of_fn(idx)
        if idx == 0 and len(raw) > 2:
            # Skip tick right on left border if next month is close
            next_x = x_of_fn(raw[1][0])
            if next_x - x < min_px_gap * 0.85:
                continue
        if last_x is None or (x - last_x) >= min_px_gap:
            filtered.append((idx, label))
            last_x = x
    return filtered


def compute_volume_ticks(
    vmax: float,
    unit: str = "auto",
    plot_height: float = 110.0,
) -> tuple[list[tuple[float, str]], str, float]:
    """Compute clean volume Y-ticks and return `(ticks, axis_unit_label, axis_top_value)`."""
    if vmax <= 0:
        vmax = 1.0

    resolved_unit = unit
    if resolved_unit == "auto":
        if vmax >= 1_200_000:
            resolved_unit = "millions"
        elif vmax >= 2_500:
            resolved_unit = "thousands"
        else:
            resolved_unit = "raw"

    divisor = 1_000_000.0 if resolved_unit == "millions" else (1_000.0 if resolved_unit == "thousands" else 1.0)
    unit_label = "Millions" if resolved_unit == "millions" else ("Thousands" if resolved_unit == "thousands" else "Shares")

    scaled_max = vmax / divisor
    max_ticks = max(2, min(5, int(plot_height // 24.0)))
    raw_step = scaled_max / max_ticks
    mag = 10 ** math.floor(math.log10(max(raw_step, 1e-9)))
    step = mag
    for mult in (1.0, 2.0, 2.5, 5.0, 10.0):
        cand = mult * mag
        if scaled_max / cand <= max_ticks:
            step = cand
            break

    top_scaled = math.ceil(scaled_max / step) * step
    if top_scaled <= 0:
        top_scaled = step

    ticks: list[tuple[float, str]] = []
    cur = 0.0
    while cur <= top_scaled + step * 1e-6:
        lbl = f"{int(round(cur))}" if abs(cur - round(cur)) < 1e-6 else f"{cur:.1f}"
        ticks.append((cur * divisor, lbl))
        cur += step

    return ticks, unit_label, top_scaled * divisor
