"""Pure-NumPy technical indicator computations over authentic OHLCV bars."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def compute_sma(closes: np.ndarray, period: int) -> np.ndarray:
    """Compute Simple Moving Average, returning NaN where fewer than `period` bars exist."""
    if period <= 0:
        raise ValueError("SMA period must be positive.")
    n = len(closes)
    out = np.full(n, np.nan, dtype=float)
    if n < period:
        return out
    csum = np.cumsum(closes, dtype=float)
    csum[period:] = csum[period:] - csum[:-period]
    out[period - 1 :] = csum[period - 1 :] / period
    return out


def compute_ema(closes: np.ndarray, period: int) -> np.ndarray:
    """Compute Exponential Moving Average seeded with SMA over the initial `period` bars."""
    if period <= 0:
        raise ValueError("EMA period must be positive.")
    n = len(closes)
    out = np.full(n, np.nan, dtype=float)
    if n < period:
        return out
    alpha = 2.0 / (period + 1.0)
    out[period - 1] = float(np.mean(closes[:period]))
    for i in range(period, n):
        out[i] = alpha * closes[i] + (1.0 - alpha) * out[i - 1]
    return out


def compute_avwap(
    highs: np.ndarray,
    lows: np.ndarray,
    closes: np.ndarray,
    volumes: np.ndarray,
    anchor_idx: int,
) -> np.ndarray:
    """Compute Anchored VWAP from `anchor_idx` onward using typical price (H+L+C)/3."""
    n = len(closes)
    if not (0 <= anchor_idx < n):
        raise ValueError(f"AVWAP anchor_idx ({anchor_idx}) out of bounds for length {n}.")
    out = np.full(n, np.nan, dtype=float)
    typical = (highs[anchor_idx:] + lows[anchor_idx:] + closes[anchor_idx:]) / 3.0
    vols = np.maximum(volumes[anchor_idx:], 0.0)
    cum_pv = np.cumsum(typical * vols)
    cum_v = np.cumsum(vols)
    with np.errstate(divide="ignore", invalid="ignore"):
        vals = np.where(cum_v > 0, cum_pv / cum_v, typical)
    out[anchor_idx:] = vals
    return out


@dataclass(frozen=True)
class VolumeProfileResult:
    bin_lows: np.ndarray
    bin_highs: np.ndarray
    bin_volumes: np.ndarray
    vpoc_price: float
    vpoc_bin: int
    val_price: float
    vah_price: float
    lvn_price: float | None


def compute_volume_profile(
    highs: np.ndarray,
    lows: np.ndarray,
    volumes: np.ndarray,
    start_idx: int = 0,
    end_idx: int | None = None,
    bins: int = 28,
    value_area_pct: float = 0.70,
) -> VolumeProfileResult:
    """Compute horizontal Volume Profile, VPOC, 70% Value Area (VAL/VAH), and prominent LVN."""
    n = len(highs)
    end_i = n if end_idx is None else min(n, end_idx + 1)
    start_i = max(0, start_idx)
    if end_i <= start_i:
        raise ValueError("Volume profile slice is empty.")

    seg_h = highs[start_i:end_i]
    seg_l = lows[start_i:end_i]
    seg_v = np.maximum(volumes[start_i:end_i], 0.0)

    p_min = float(np.min(seg_l))
    p_max = float(np.max(seg_h))
    if p_max <= p_min:
        p_max = p_min * 1.01

    edges = np.linspace(p_min, p_max, bins + 1)
    bin_lows = edges[:-1]
    bin_highs = edges[1:]
    bin_vols = np.zeros(bins, dtype=float)

    for h, l, v in zip(seg_h, seg_l, seg_v):
        if v <= 0:
            continue
        span = max(h - l, 1e-9)
        overlaps = np.maximum(0.0, np.minimum(h, bin_highs) - np.maximum(l, bin_lows))
        total_ov = float(np.sum(overlaps))
        if total_ov > 0:
            bin_vols += v * (overlaps / total_ov)
        else:
            mid_bin = int(np.clip(np.searchsorted(bin_highs, 0.5 * (h + l)), 0, bins - 1))
            bin_vols[mid_bin] += v

    vpoc_bin = int(np.argmax(bin_vols))
    vpoc_price = float(0.5 * (bin_lows[vpoc_bin] + bin_highs[vpoc_bin]))

    # Standard 70% Value Area expansion outward from VPOC
    total_vol = float(np.sum(bin_vols))
    target_vol = total_vol * value_area_pct
    acc_vol = float(bin_vols[vpoc_bin])
    lo_b = vpoc_bin
    hi_b = vpoc_bin
    while acc_vol < target_vol and (lo_b > 0 or hi_b < bins - 1):
        left_v = bin_vols[lo_b - 1] if lo_b > 0 else -1.0
        right_v = bin_vols[hi_b + 1] if hi_b < bins - 1 else -1.0
        if right_v >= left_v and hi_b < bins - 1:
            hi_b += 1
            acc_vol += float(bin_vols[hi_b])
        elif lo_b > 0:
            lo_b -= 1
            acc_vol += float(bin_vols[lo_b])
        else:
            break

    val_price = float(bin_lows[lo_b])
    vah_price = float(bin_highs[hi_b])

    # Identify most prominent interior Low Volume Node (LVN) away from outer tails
    lvn_price: float | None = None
    if bins >= 6:
        inner = bin_vols[1:-1]
        # Prefer local minima strictly below VAL or between extremes with non-zero surrounding trade
        min_idx = int(np.argmin(inner)) + 1
        if bin_vols[min_idx] < bin_vols[vpoc_bin] * 0.55:
            lvn_price = float(0.5 * (bin_lows[min_idx] + bin_highs[min_idx]))

    return VolumeProfileResult(
        bin_lows=bin_lows,
        bin_highs=bin_highs,
        bin_volumes=bin_vols,
        vpoc_price=vpoc_price,
        vpoc_bin=vpoc_bin,
        val_price=val_price,
        vah_price=vah_price,
        lvn_price=lvn_price,
    )


def compute_rs_line(
    stock_closes: np.ndarray,
    bench_closes: np.ndarray,
    mode: str = "mansfield",
    ma_period: int = 52,
) -> np.ndarray:
    """Compute Relative Strength line (`ratio` or Stan Weinstein `mansfield` zero-line)."""
    if len(stock_closes) != len(bench_closes):
        raise ValueError("Stock and benchmark series must match in length for RS calculation.")
    ratio = stock_closes / np.maximum(bench_closes, 1e-9)
    if mode == "ratio":
        return ratio
    if mode == "mansfield":
        sma = compute_sma(ratio, ma_period)
        with np.errstate(divide="ignore", invalid="ignore"):
            return ((ratio / sma) - 1.0) * 100.0
    raise ValueError(f"Unsupported RS mode '{mode}'; expected 'ratio' or 'mansfield'.")


def compute_weis_wave(
    closes: np.ndarray,
    volumes: np.ndarray,
    reversal_pct: float = 0.04,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute cumulative swing wave direction (+1/-1) and cumulative swing volume."""
    n = len(closes)
    dirs = np.ones(n, dtype=int)
    wave_vols = np.zeros(n, dtype=float)
    if n == 0:
        return dirs, wave_vols

    direction = 1 if (n == 1 or closes[min(1, n - 1)] >= closes[0]) else -1
    extreme = float(closes[0])
    cum_vol = float(volumes[0])
    dirs[0] = direction
    wave_vols[0] = cum_vol

    for i in range(1, n):
        c = float(closes[i])
        v = float(volumes[i])
        if direction == 1:
            if c >= extreme:
                extreme = c
                cum_vol += v
            elif c <= extreme * (1.0 - reversal_pct):
                direction = -1
                extreme = c
                cum_vol = v
            else:
                cum_vol += v
        else:
            if c <= extreme:
                extreme = c
                cum_vol += v
            elif c >= extreme * (1.0 + reversal_pct):
                direction = 1
                extreme = c
                cum_vol = v
            else:
                cum_vol += v
        dirs[i] = direction
        wave_vols[i] = cum_vol

    return dirs, wave_vols
