"""Deterministic synthetic OHLCV generator for textbook stock chart scenarios."""

from __future__ import annotations

import datetime as dt
from typing import Any

import numpy as np

from .data import OHLCVSeries
from .schema import DataSpec


def _parse_start_date(text: str) -> dt.date:
    return dt.datetime.strptime(text.strip(), "%Y-%m-%d").date()


def _generate_trading_dates(start_date: dt.date, total_bars: int, warmup_bars: int, freq: str) -> list[dt.date]:
    """Build trading dates such that index `warmup_bars` starts on/after `start_date`."""
    if freq == "weekly":
        # Anchor weekly bars on Fridays
        days_until_fri = (4 - start_date.weekday()) % 7
        first_visible = start_date + dt.timedelta(days=days_until_fri)
        first_all = first_visible - dt.timedelta(weeks=warmup_bars)
        return [first_all + dt.timedelta(weeks=i) for i in range(total_bars)]

    # Daily: weekdays only (Mon..Fri)
    vis_start = start_date
    while vis_start.weekday() >= 5:
        vis_start += dt.timedelta(days=1)

    pre_dates: list[dt.date] = []
    cur = vis_start
    while len(pre_dates) < warmup_bars:
        cur -= dt.timedelta(days=1)
        if cur.weekday() < 5:
            pre_dates.append(cur)
    pre_dates.reverse()

    vis_count = total_bars - warmup_bars
    vis_dates: list[dt.date] = []
    cur = vis_start
    while len(vis_dates) < vis_count:
        if cur.weekday() < 5:
            vis_dates.append(cur)
        cur += dt.timedelta(days=1)
    return pre_dates + vis_dates


def _make_bar(
    rng: np.random.Generator,
    prev_close: float,
    target_close: float,
    spread_pct: float,
    volume: float,
    gap_pct: float = 0.0,
) -> tuple[float, float, float, float, float]:
    """Construct a single realistic OHLCV bar obeying L <= O,C <= H."""
    target_close = max(0.25, float(target_close))
    o = max(0.25, prev_close * (1.0 + gap_pct + rng.normal(0.0, spread_pct * 0.15)))
    c = target_close
    body_hi = max(o, c)
    body_lo = min(o, c)
    wick_up = abs(rng.normal(0.35, 0.25)) * spread_pct * c
    wick_dn = abs(rng.normal(0.35, 0.25)) * spread_pct * c
    h = max(body_hi + wick_up, body_hi * 1.001)
    l = max(0.20, min(body_lo - wick_dn, body_lo * 0.999))
    return (o, h, l, c, max(1000.0, float(volume)))


def _segment_bar_count(seg: dict[str, Any]) -> int:
    stype = seg.get("type")
    if stype == "bar":
        return 1
    bars = int(seg.get("bars", 0))
    if bars <= 0:
        raise ValueError(f"Synthetic segment '{stype}' requires positive 'bars'.")
    return bars


def generate_synthetic(data_spec: DataSpec) -> OHLCVSeries:
    """Generate a seeded, realistic OHLCVSeries from declarative segments."""
    rng = np.random.default_rng(data_spec.seed)
    warmup = max(0, data_spec.warmup_bars)

    opens: list[float] = []
    highs: list[float] = []
    lows: list[float] = []
    closes: list[float] = []
    vols: list[float] = []

    # Warm-up bars: smooth gentle pre-history lead-in arriving near start_price
    cur_price = float(data_spec.start_price)
    first_seg = data_spec.segments[0]
    first_vol = float(first_seg.get("vol_base", first_seg.get("vol_start", 1_000_000)))
    warmup_start_price = max(0.5, cur_price * (0.82 if data_spec.freq == "weekly" else 0.90))
    if warmup > 0:
        path = np.linspace(warmup_start_price, cur_price, warmup)
        prev = warmup_start_price
        for p in path:
            noisy = p * (1.0 + rng.normal(0.0, 0.012))
            v = first_vol * rng.uniform(0.75, 1.25)
            o, h, l, c, vol = _make_bar(rng, prev, noisy, 0.018, v)
            opens.append(o)
            highs.append(h)
            lows.append(l)
            closes.append(c)
            vols.append(vol)
            prev = c
        # Snap final warmup close cleanly close to start_price
        closes[-1] = cur_price
        highs[-1] = max(highs[-1], cur_price)
        lows[-1] = min(lows[-1], cur_price)

    prev_close = cur_price

    for idx, seg in enumerate(data_spec.segments):
        stype = seg.get("type")
        if stype == "trend":
            n = _segment_bar_count(seg)
            target = float(seg["target_price"])
            vol_base = float(seg.get("vol_base", 1_000_000))
            vol_end = float(seg.get("vol_end", vol_base))
            volatility = float(seg.get("volatility", 0.025))
            wave_amp = float(seg.get("wave_amp", volatility * 0.7))
            wave_cycles = float(seg.get("wave_cycles", max(1.0, n / 7.0)))

            # Log-interpolated spine with subtle organic waves + micro pullbacks
            t = np.linspace(0.0, 1.0, n + 1)[1:]
            log_spine = np.exp(np.log(prev_close) + t * (np.log(target) - np.log(prev_close)))
            wave = np.sin(2.0 * np.pi * wave_cycles * t) * wave_amp * (1.0 - 0.6 * t**2)
            vol_curve = np.linspace(vol_base, vol_end, n)

            for i in range(n):
                bar_target = target if i == n - 1 else log_spine[i] * (1.0 + wave[i] + rng.normal(0.0, volatility * 0.35))
                vol_mult = rng.uniform(0.70, 1.35)
                if bar_target > prev_close * 1.01:
                    vol_mult *= 1.15
                o, h, l, c, v = _make_bar(rng, prev_close, bar_target, volatility, vol_curve[i] * vol_mult)
                opens.append(o)
                highs.append(h)
                lows.append(l)
                closes.append(c)
                vols.append(v)
                prev_close = c

        elif stype == "contraction":
            n = _segment_bar_count(seg)
            hi = float(seg.get("high_price", prev_close))
            lo = float(seg["low_price"])
            end_p = float(seg.get("end_price", hi * 0.985))
            vol_start = float(seg.get("vol_start", 1_400_000))
            vol_end = float(seg.get("vol_end", 450_000))
            trough_frac = float(seg.get("trough_at", 0.50))
            trough_idx = max(1, min(n - 2, int(round((n - 1) * trough_frac))))

            down_pts = np.linspace(prev_close, lo, trough_idx + 1)[1:]
            up_pts = np.linspace(lo, end_p, n - trough_idx)
            spine = np.concatenate([down_pts, up_pts])
            vol_curve = np.linspace(vol_start, vol_end, n)
            spread_curve = np.linspace(0.028, 0.011, n)

            for i in range(n):
                if i == trough_idx:
                    bar_target = lo * 1.004
                elif i == n - 1:
                    bar_target = end_p
                else:
                    bar_target = spine[i] * (1.0 + rng.normal(0.0, spread_curve[i] * 0.35))
                o, h, l, c, v = _make_bar(
                    rng,
                    prev_close,
                    bar_target,
                    float(spread_curve[i]),
                    float(vol_curve[i] * rng.uniform(0.78, 1.22)),
                )
                if i == trough_idx:
                    l = min(l, lo)
                    h = min(h, hi)
                else:
                    h = min(h, hi * 1.004)
                l = min(l, min(o, c))
                h = max(h, max(o, c))
                opens.append(o)
                highs.append(h)
                lows.append(l)
                closes.append(c)
                vols.append(v)
                prev_close = c

        elif stype == "range_box":
            n = _segment_bar_count(seg)
            lo = float(seg["low_price"])
            hi = float(seg["high_price"])
            end_p = float(seg.get("end_price", (lo + hi) * 0.5))
            vol_base = float(seg.get("vol_base", 900_000))
            vol_end = float(seg.get("vol_end", vol_base))
            volatility = float(seg.get("volatility", 0.022))
            cycles = float(seg.get("cycles", max(1.5, n / 8.0)))
            mid = 0.5 * (lo + hi)
            amp = 0.42 * (hi - lo)
            t = np.linspace(0.0, 1.0, n)
            vol_curve = np.linspace(vol_base, vol_end, n)

            for i in range(n):
                if i == n - 1:
                    bar_target = end_p
                else:
                    raw_p = mid + amp * np.sin(2.0 * np.pi * cycles * t[i] + 0.4) + rng.normal(0.0, amp * 0.16)
                    bar_target = float(np.clip(raw_p, lo * 1.005, hi * 0.995))
                o, h, l, c, v = _make_bar(rng, prev_close, bar_target, volatility, float(vol_curve[i] * rng.uniform(0.75, 1.28)))
                h = min(max(h, max(o, c)), hi * 1.004)
                l = max(min(l, min(o, c)), lo * 0.996)
                opens.append(o)
                highs.append(h)
                lows.append(l)
                closes.append(c)
                vols.append(v)
                prev_close = c

        elif stype == "pullback_rally":
            n = _segment_bar_count(seg)
            lo = float(seg["low_price"])
            end_p = float(seg["end_price"])
            vol_pullback = float(seg.get("vol_pullback", 500_000))
            vol_rally = float(seg.get("vol_rally", 1_500_000))
            split = max(1, min(n - 1, int(round(n * float(seg.get("turn_at", 0.45))))))
            down_pts = np.linspace(prev_close, lo, split + 1)[1:]
            up_pts = np.linspace(lo, end_p, n - split)
            spine = np.concatenate([down_pts, up_pts])

            for i in range(n):
                is_pullback = i < split
                v_base = vol_pullback if is_pullback else vol_rally
                spread = 0.014 if is_pullback else 0.024
                bar_target = lo if i == split - 1 else (end_p if i == n - 1 else spine[i] * (1.0 + rng.normal(0.0, spread * 0.25)))
                o, h, l, c, v = _make_bar(rng, prev_close, bar_target, spread, v_base * rng.uniform(0.82, 1.22))
                if i == split - 1:
                    l = min(l, lo)
                opens.append(o)
                highs.append(h)
                lows.append(l)
                closes.append(c)
                vols.append(v)
                prev_close = c

        elif stype == "bar":
            o = float(seg.get("open", prev_close))
            c = float(seg["close"])
            h = float(seg.get("high", max(o, c) * 1.005))
            l = float(seg.get("low", min(o, c) * 0.995))
            v = float(seg.get("volume", 1_500_000))
            l = min(l, o, c)
            h = max(h, o, c)
            opens.append(o)
            highs.append(h)
            lows.append(l)
            closes.append(c)
            vols.append(max(1000.0, v))
            prev_close = c

        else:
            raise ValueError(f"Synthetic segment[{idx}]: unknown type '{stype}'.")

    total_bars = len(closes)
    start_d = _parse_start_date(data_spec.start_date)
    dates = _generate_trading_dates(start_d, total_bars, warmup, data_spec.freq)

    return OHLCVSeries(
        dates=dates,
        open=np.array(opens, dtype=float),
        high=np.array(highs, dtype=float),
        low=np.array(lows, dtype=float),
        close=np.array(closes, dtype=float),
        volume=np.array(vols, dtype=float),
        display_start=warmup,
    )
