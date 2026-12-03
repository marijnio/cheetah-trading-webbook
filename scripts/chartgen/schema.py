"""Typed YAML specification schema and strict validation for chartgen."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

import yaml

VALID_LAYOUTS = {"single", "dual_stack"}
VALID_TIMEFRAMES = {"Daily", "Weekly"}
VALID_BAR_STYLES = {"hlc", "ohlc", "candle", "line"}
VALID_SCALES = {"log", "linear"}
VALID_DATA_SOURCES = {"real", "synthetic"}
VALID_OVERLAY_TYPES = {"sma", "ema", "avwap", "volume_profile"}
VALID_SUBPANE_TYPES = {"rs", "weis_wave"}
VALID_ANNOTATION_TYPES = {
    "vcp_arc",
    "vcp_bracket",
    "ellipse",
    "trend_arrow",
    "callout",
    "hline",
    "zone",
    "event_tag",
    "pane_label",
}


@dataclass(frozen=True)
class DataSpec:
    source: Literal["real", "synthetic"]
    # Real CSV fields
    path: str | None = None
    start: str | None = None
    end: str | None = None
    resample: str | None = None
    # Synthetic generator fields
    seed: int = 42
    start_date: str = "2024-01-02"
    freq: Literal["daily", "weekly"] = "daily"
    warmup_bars: int = 60
    start_price: float = 20.0
    segments: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class OverlaySpec:
    type: Literal["sma", "ema", "avwap", "volume_profile"]
    period: int | None = None
    anchor: int | str | None = None
    label: str | None = None
    style: Literal["solid", "dashed", "dotted"] = "solid"
    tone: Literal["primary", "secondary", "tertiary"] = "secondary"
    width: float = 1.4
    # Volume profile options
    start_bar: int | str | None = None
    end_bar: int | str | None = None
    bins: int = 28
    dock: Literal["left", "right"] = "left"
    max_width_pct: float = 0.20
    show_levels: bool = True


@dataclass(frozen=True)
class VolumeSpec:
    enabled: bool = True
    height: int = 110
    unit: Literal["millions", "thousands", "raw", "auto"] = "auto"
    y_axis_label: str | None = None
    adv_period: int | None = None
    bar_highlights: list[dict[str, Any]] = field(default_factory=list)
    annotations: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class SubpaneSpec:
    type: Literal["rs", "weis_wave"]
    height: int = 95
    label: str | None = None
    benchmark_data: DataSpec | None = None
    mode: Literal["ratio", "mansfield"] = "mansfield"
    ma_period: int = 52
    reversal_pct: float = 0.04
    annotations: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class PanelSpec:
    symbol: str
    data: DataSpec
    timeframe: Literal["Daily", "Weekly"] = "Daily"
    as_of: str | None = None
    bar_style: Literal["hlc", "ohlc", "candle", "line"] = "hlc"
    scale: Literal["log", "linear"] = "log"
    y_axis_label: str | None = None
    y_min: float | None = None
    y_max: float | None = None
    price_height: int = 330
    overlays: list[OverlaySpec] = field(default_factory=list)
    volume: VolumeSpec | None = field(default_factory=VolumeSpec)
    subpanes: list[SubpaneSpec] = field(default_factory=list)
    bar_highlights: list[dict[str, Any]] = field(default_factory=list)
    annotations: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class ChartSpec:
    id: str
    panels: list[PanelSpec]
    title: str | None = None
    stat_badge: str | None = None
    caption: str | None = None
    layout: Literal["single", "dual_stack"] = "single"
    width: int = 920


def _require_str(mapping: dict[str, Any], key: str, ctx: str) -> str:
    val = mapping.get(key)
    if not isinstance(val, str) or not val.strip():
        raise ValueError(f"{ctx}: '{key}' must be a non-empty string.")
    return val.strip()


def _parse_data_spec(raw: Any, ctx: str) -> DataSpec:
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: 'data' must be a mapping.")
    source = raw.get("source")
    if source not in VALID_DATA_SOURCES:
        raise ValueError(f"{ctx}.data: 'source' must be one of {sorted(VALID_DATA_SOURCES)}.")

    if source == "real":
        path = _require_str(raw, "path", f"{ctx}.data")
        return DataSpec(
            source="real",
            path=path,
            start=raw.get("start"),
            end=raw.get("end"),
            resample=raw.get("resample"),
            warmup_bars=int(raw.get("warmup_bars", 60)),
        )

    segments = raw.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError(f"{ctx}.data: synthetic source requires a non-empty 'segments' list.")
    freq = raw.get("freq", "daily")
    if freq not in {"daily", "weekly"}:
        raise ValueError(f"{ctx}.data: 'freq' must be 'daily' or 'weekly'.")
    start_price = float(raw.get("start_price", 20.0))
    if start_price <= 0:
        raise ValueError(f"{ctx}.data: 'start_price' must be positive.")

    return DataSpec(
        source="synthetic",
        seed=int(raw.get("seed", 42)),
        start_date=str(raw.get("start_date", "2024-01-02")),
        freq=freq,
        warmup_bars=int(raw.get("warmup_bars", 60)),
        start_price=start_price,
        segments=segments,
    )


def _parse_overlay(raw: Any, ctx: str) -> OverlaySpec:
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: overlay entry must be a mapping.")
    otype = raw.get("type")
    if otype not in VALID_OVERLAY_TYPES:
        raise ValueError(f"{ctx}: unsupported overlay type '{otype}'.")
    if otype in {"sma", "ema"}:
        period = raw.get("period")
        if not isinstance(period, int) or period <= 0:
            raise ValueError(f"{ctx}: '{otype}' overlay requires positive integer 'period'.")
    if otype == "avwap" and raw.get("anchor") is None:
        raise ValueError(f"{ctx}: 'avwap' overlay requires 'anchor' (bar index or YYYY-MM-DD).")

    style = raw.get("style", "solid")
    if style not in {"solid", "dashed", "dotted"}:
        raise ValueError(f"{ctx}: overlay style '{style}' invalid.")
    tone = raw.get("tone", "secondary")
    if tone not in {"primary", "secondary", "tertiary"}:
        raise ValueError(f"{ctx}: overlay tone '{tone}' invalid.")

    return OverlaySpec(
        type=otype,
        period=raw.get("period"),
        anchor=raw.get("anchor"),
        label=raw.get("label"),
        style=style,
        tone=tone,
        width=float(raw.get("width", 1.4)),
        start_bar=raw.get("start_bar"),
        end_bar=raw.get("end_bar"),
        bins=int(raw.get("bins", 28)),
        dock=raw.get("dock", "left"),
        max_width_pct=float(raw.get("max_width_pct", 0.20)),
        show_levels=bool(raw.get("show_levels", True)),
    )


def _parse_volume(raw: Any, ctx: str) -> VolumeSpec | None:
    if raw is None:
        return VolumeSpec(enabled=True)
    if raw is False:
        return None
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: 'volume' must be a mapping or false.")
    if not raw.get("enabled", True):
        return None
    unit = raw.get("unit", "auto")
    if unit not in {"millions", "thousands", "raw", "auto"}:
        raise ValueError(f"{ctx}.volume: invalid unit '{unit}'.")
    return VolumeSpec(
        enabled=True,
        height=int(raw.get("height", 110)),
        unit=unit,
        y_axis_label=raw.get("y_axis_label"),
        adv_period=raw.get("adv_period"),
        bar_highlights=list(raw.get("bar_highlights", [])),
        annotations=list(raw.get("annotations", [])),
    )


def _parse_subpane(raw: Any, ctx: str) -> SubpaneSpec:
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: subpane must be a mapping.")
    stype = raw.get("type")
    if stype not in VALID_SUBPANE_TYPES:
        raise ValueError(f"{ctx}: unsupported subpane type '{stype}'.")
    bench = _parse_data_spec(raw["benchmark_data"], f"{ctx}.benchmark_data") if "benchmark_data" in raw else None
    if stype == "rs" and bench is None:
        raise ValueError(f"{ctx}: 'rs' subpane requires 'benchmark_data'.")
    return SubpaneSpec(
        type=stype,
        height=int(raw.get("height", 95)),
        label=raw.get("label"),
        benchmark_data=bench,
        mode=raw.get("mode", "mansfield"),
        ma_period=int(raw.get("ma_period", 52)),
        reversal_pct=float(raw.get("reversal_pct", 0.04)),
        annotations=_validate_annotations(raw.get("annotations", []), f"{ctx}.annotations"),
    )


def _validate_annotations(anns: list[Any], ctx: str) -> list[dict[str, Any]]:
    if not isinstance(anns, list):
        raise ValueError(f"{ctx}: annotations must be a list.")
    validated: list[dict[str, Any]] = []
    for idx, ann in enumerate(anns):
        if not isinstance(ann, dict):
            raise ValueError(f"{ctx}[{idx}]: annotation must be a mapping.")
        atype = ann.get("type")
        if atype not in VALID_ANNOTATION_TYPES:
            raise ValueError(f"{ctx}[{idx}]: unsupported annotation type '{atype}'.")
        validated.append(ann)
    return validated


def _parse_panel(raw: Any, ctx: str, default_height: int) -> PanelSpec:
    if not isinstance(raw, dict):
        raise ValueError(f"{ctx}: panel must be a mapping.")
    symbol = _require_str(raw, "symbol", ctx)
    timeframe = raw.get("timeframe", "Daily")
    if timeframe not in VALID_TIMEFRAMES:
        raise ValueError(f"{ctx}: invalid timeframe '{timeframe}'.")
    bar_style = raw.get("bar_style", "hlc")
    if bar_style not in VALID_BAR_STYLES:
        raise ValueError(f"{ctx}: invalid bar_style '{bar_style}'.")
    scale = raw.get("scale", "log")
    if scale not in VALID_SCALES:
        raise ValueError(f"{ctx}: invalid scale '{scale}'.")

    data = _parse_data_spec(raw.get("data"), ctx)
    overlays = [_parse_overlay(o, f"{ctx}.overlays[{i}]") for i, o in enumerate(raw.get("overlays", []))]
    volume = _parse_volume(raw.get("volume"), ctx)
    subpanes = [_parse_subpane(s, f"{ctx}.subpanes[{i}]") for i, s in enumerate(raw.get("subpanes", []))]
    annotations = _validate_annotations(raw.get("annotations", []), f"{ctx}.annotations")

    y_min = float(raw["y_min"]) if raw.get("y_min") is not None else None
    y_max = float(raw["y_max"]) if raw.get("y_max") is not None else None
    if y_min is not None and y_max is not None and y_min >= y_max:
        raise ValueError(f"{ctx}: 'y_min' ({y_min}) must be less than 'y_max' ({y_max}).")

    return PanelSpec(
        symbol=symbol,
        data=data,
        timeframe=timeframe,
        as_of=raw.get("as_of"),
        bar_style=bar_style,
        scale=scale,
        y_axis_label=raw.get("y_axis_label"),
        y_min=y_min,
        y_max=y_max,
        price_height=int(raw.get("price_height", default_height)),
        overlays=overlays,
        volume=volume,
        subpanes=subpanes,
        bar_highlights=list(raw.get("bar_highlights", [])),
        annotations=annotations,
    )


def parse_spec_dict(raw: dict[str, Any], source_name: str = "<dict>") -> ChartSpec:
    """Validate and convert a raw dictionary into a `ChartSpec`."""
    if not isinstance(raw, dict):
        raise ValueError(f"{source_name}: spec root must be a YAML mapping.")
    chart_id = _require_str(raw, "id", source_name)
    layout = raw.get("layout", "single")
    if layout not in VALID_LAYOUTS:
        raise ValueError(f"{source_name}: invalid layout '{layout}'.")

    raw_panels = raw.get("panels")
    if not isinstance(raw_panels, list) or not raw_panels:
        raise ValueError(f"{source_name}: 'panels' must be a non-empty list.")
    if layout == "single" and len(raw_panels) != 1:
        raise ValueError(f"{source_name}: 'single' layout requires exactly 1 panel.")
    if layout == "dual_stack" and len(raw_panels) != 2:
        raise ValueError(f"{source_name}: 'dual_stack' layout requires exactly 2 panels.")

    default_height = 240 if layout == "dual_stack" else 330
    panels = [_parse_panel(p, f"{source_name}.panels[{i}]", default_height) for i, p in enumerate(raw_panels)]

    width = int(raw.get("width", 920))
    if width < 480:
        raise ValueError(f"{source_name}: 'width' must be >= 480.")

    return ChartSpec(
        id=chart_id,
        panels=panels,
        title=raw.get("title"),
        stat_badge=raw.get("stat_badge"),
        caption=raw.get("caption"),
        layout=layout,
        width=width,
    )


def load_spec(path: str | Path) -> ChartSpec:
    """Load and validate a YAML chart specification file."""
    spec_path = Path(path)
    if not spec_path.exists():
        raise FileNotFoundError(f"Spec file not found: {spec_path}")
    raw = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    return parse_spec_dict(raw, source_name=spec_path.name)
