"""OHLCV data loading, weekly resampling, and historical market CSV fetching."""

from __future__ import annotations

import csv
import datetime as dt
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import requests

from .schema import DataSpec


@dataclass(frozen=True)
class OHLCVSeries:
    """Canonical OHLCV bar arrays with explicit warm-up boundary index."""

    dates: list[dt.date]
    open: np.ndarray
    high: np.ndarray
    low: np.ndarray
    close: np.ndarray
    volume: np.ndarray
    display_start: int = 0

    def __post_init__(self) -> None:
        n = len(self.dates)
        if not (
            len(self.open) == n
            and len(self.high) == n
            and len(self.low) == n
            and len(self.close) == n
            and len(self.volume) == n
        ):
            raise ValueError("OHLCVSeries arrays must all share the same length.")
        if n == 0:
            raise ValueError("OHLCVSeries cannot be empty.")
        if not (0 <= self.display_start < n):
            raise ValueError(f"display_start ({self.display_start}) out of bounds for length {n}.")

    @property
    def visible_count(self) -> int:
        return len(self.dates) - self.display_start

    @property
    def visible_dates(self) -> list[dt.date]:
        return self.dates[self.display_start :]

    @property
    def visible_open(self) -> np.ndarray:
        return self.open[self.display_start :]

    @property
    def visible_high(self) -> np.ndarray:
        return self.high[self.display_start :]

    @property
    def visible_low(self) -> np.ndarray:
        return self.low[self.display_start :]

    @property
    def visible_close(self) -> np.ndarray:
        return self.close[self.display_start :]

    @property
    def visible_volume(self) -> np.ndarray:
        return self.volume[self.display_start :]


def _parse_date(value: str) -> dt.date:
    text = value.strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format '{value}'; expected YYYY-MM-DD.")


def resample_weekly(rows: list[tuple[dt.date, float, float, float, float, float]]) -> list[
    tuple[dt.date, float, float, float, float, float]
]:
    """Aggregate daily OHLCV rows into ISO weekly bars labeled by the week's last trading date."""
    if not rows:
        return []
    buckets: dict[tuple[int, int], list[tuple[dt.date, float, float, float, float, float]]] = {}
    for row in rows:
        iso_year, iso_week, _ = row[0].isocalendar()
        buckets.setdefault((iso_year, iso_week), []).append(row)

    weekly: list[tuple[dt.date, float, float, float, float, float]] = []
    for key in sorted(buckets.keys()):
        group = sorted(buckets[key], key=lambda r: r[0])
        bar_date = group[-1][0]
        bar_open = group[0][1]
        bar_high = max(r[2] for r in group)
        bar_low = min(r[3] for r in group)
        bar_close = group[-1][4]
        bar_vol = sum(r[5] for r in group)
        weekly.append((bar_date, bar_open, bar_high, bar_low, bar_close, bar_vol))
    return weekly


def load_csv(
    path: str | Path,
    start: str | None = None,
    end: str | None = None,
    warmup_bars: int = 60,
    resample: str | None = None,
) -> OHLCVSeries:
    """Load an OHLCV CSV file, optionally resample to weekly, and slice with warm-up bars."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"OHLCV CSV not found: {csv_path}")

    rows: list[tuple[dt.date, float, float, float, float, float]] = []
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError(f"Empty CSV file: {csv_path}")
        norm = {name.strip().lower(): name for name in reader.fieldnames}
        required = {"date", "open", "high", "low", "close", "volume"}
        missing = required - set(norm.keys())
        if missing:
            raise ValueError(f"CSV {csv_path} missing required columns: {sorted(missing)}")

        for raw_row in reader:
            try:
                d = _parse_date(raw_row[norm["date"]])
                o = float(raw_row[norm["open"]])
                h = float(raw_row[norm["high"]])
                l = float(raw_row[norm["low"]])
                c = float(raw_row[norm["close"]])
                v = float(raw_row[norm["volume"]])
            except (TypeError, ValueError):
                continue
            if h <= 0 or l <= 0 or c <= 0:
                continue
            rows.append((d, o, h, l, c, max(v, 0.0)))

    if not rows:
        raise ValueError(f"No valid OHLCV rows parsed from {csv_path}")

    rows.sort(key=lambda r: r[0])
    if resample == "weekly":
        rows = resample_weekly(rows)
    elif resample not in (None, "daily"):
        raise ValueError(f"Unsupported resample mode '{resample}'; expected None, 'daily', or 'weekly'.")

    dates_all = [r[0] for r in rows]
    start_idx = 0
    if start:
        start_d = _parse_date(start)
        start_idx = next((i for i, d in enumerate(dates_all) if d >= start_d), len(dates_all) - 1)
    end_idx = len(dates_all)
    if end:
        end_d = _parse_date(end)
        end_idx = next((i for i, d in enumerate(dates_all) if d > end_d), len(dates_all))

    if end_idx <= start_idx:
        raise ValueError(f"Empty date slice [{start}, {end}] in {csv_path}")

    slice_begin = max(0, start_idx - max(0, warmup_bars))
    sliced = rows[slice_begin:end_idx]
    display_start = start_idx - slice_begin

    return OHLCVSeries(
        dates=[r[0] for r in sliced],
        open=np.array([r[1] for r in sliced], dtype=float),
        high=np.array([r[2] for r in sliced], dtype=float),
        low=np.array([r[3] for r in sliced], dtype=float),
        close=np.array([r[4] for r in sliced], dtype=float),
        volume=np.array([r[5] for r in sliced], dtype=float),
        display_start=display_start,
    )


def _fetch_stooq(ticker: str, start_d: dt.date, end_d: dt.date, interval: str) -> list[
    tuple[dt.date, float, float, float, float, float]
]:
    sym = ticker.lower()
    if "." not in sym and not sym.startswith("^"):
        sym = f"{sym}.us"
    stooq_i = "w" if interval == "1wk" else "d"
    url = (
        f"https://stooq.com/q/d/l/?s={sym}"
        f"&d1={start_d:%Y%m%d}&d2={end_d:%Y%m%d}&i={stooq_i}"
    )
    resp = requests.get(url, timeout=20, headers={"User-Agent": "cheetah-chartgen/0.1"})
    resp.raise_for_status()
    lines = resp.text.strip().splitlines()
    if len(lines) < 2 or not lines[0].lower().startswith("date,"):
        return []
    rows: list[tuple[dt.date, float, float, float, float, float]] = []
    reader = csv.DictReader(lines)
    for r in reader:
        try:
            d = _parse_date(r["Date"])
            o, h, l, c = float(r["Open"]), float(r["High"]), float(r["Low"]), float(r["Close"])
            v = float(r.get("Volume") or 0.0)
            rows.append((d, o, h, l, c, max(v, 0.0)))
        except (KeyError, TypeError, ValueError):
            continue
    return rows


def _fetch_yahoo(ticker: str, start_d: dt.date, end_d: dt.date, interval: str) -> list[
    tuple[dt.date, float, float, float, float, float]
]:
    p1 = int(dt.datetime.combine(start_d, dt.time.min, tzinfo=dt.timezone.utc).timestamp())
    p2 = int(dt.datetime.combine(end_d + dt.timedelta(days=1), dt.time.min, tzinfo=dt.timezone.utc).timestamp())
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1={p1}&period2={p2}&interval={interval}"
    resp = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    payload = resp.json()
    result = payload.get("chart", {}).get("result")
    if not result:
        return []
    block = result[0]
    timestamps: Iterable[int] = block.get("timestamp") or []
    quote = block.get("indicators", {}).get("quote", [{}])[0]
    opens = quote.get("open", [])
    highs = quote.get("high", [])
    lows = quote.get("low", [])
    closes = quote.get("close", [])
    vols = quote.get("volume", [])
    rows: list[tuple[dt.date, float, float, float, float, float]] = []
    for ts, o, h, l, c, v in zip(timestamps, opens, highs, lows, closes, vols):
        if None in (o, h, l, c):
            continue
        d = dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).date()
        rows.append((d, float(o), float(h), float(l), float(c), float(v or 0.0)))
    return rows


def fetch_ticker(
    ticker: str,
    start: str,
    end: str,
    out_path: str | Path,
    interval: str = "1d",
) -> Path:
    """Download historical OHLCV from Stooq (with Yahoo fallback) and save as CSV."""
    start_d = _parse_date(start)
    end_d = _parse_date(end)
    rows = _fetch_stooq(ticker, start_d, end_d, interval)
    if not rows:
        rows = _fetch_yahoo(ticker, start_d, end_d, interval)
    if not rows:
        raise RuntimeError(f"Failed to download OHLCV data for '{ticker}' ({start}..{end}).")

    rows.sort(key=lambda r: r[0])
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["Date", "Open", "High", "Low", "Close", "Volume"])
        for d, o, h, l, c, v in rows:
            writer.writerow([d.isoformat(), f"{o:.4f}", f"{h:.4f}", f"{l:.4f}", f"{c:.4f}", f"{int(round(v))}"])
    return target


def load_series_from_spec(data_spec: DataSpec, repo_root: Path) -> OHLCVSeries:
    """Load either real CSV or deterministic synthetic series from a DataSpec."""
    if data_spec.source == "real":
        assert data_spec.path is not None
        csv_path = Path(data_spec.path)
        if not csv_path.is_absolute():
            csv_path = repo_root / csv_path
        return load_csv(
            csv_path,
            start=data_spec.start,
            end=data_spec.end,
            warmup_bars=data_spec.warmup_bars,
            resample=data_spec.resample,
        )

    from .synthetic import generate_synthetic

    return generate_synthetic(data_spec)
