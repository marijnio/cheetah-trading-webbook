"""Command-line interface for `python -m scripts.chartgen`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .data import fetch_ticker
from .gallery import build_gallery_html
from .renderer import render_chart_file
from .schema import ChartSpec, load_spec


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def build_spec(spec_path: Path, out_dir: Path, repo_root: Path) -> ChartSpec:
    spec = load_spec(spec_path)
    render_chart_file(spec, out_dir=out_dir, repo_root=repo_root)
    return spec


def build_all(
    specs_dir: Path | None = None,
    out_dir: Path | None = None,
    gallery_path: Path | None = None,
    spec_filter: str | None = None,
) -> list[ChartSpec]:
    root = _repo_root()
    s_dir = specs_dir or (root / "charts" / "specs")
    o_dir = out_dir or (root / "docs" / "assets" / "charts")
    g_path = gallery_path or (root / "charts" / "gallery.html")

    yaml_files = sorted(list(s_dir.glob("*.yaml")) + list(s_dir.glob("*.yml")))
    if spec_filter:
        yaml_files = [p for p in yaml_files if spec_filter in p.stem]
    if not yaml_files:
        raise FileNotFoundError(f"No matching YAML specs found in {s_dir}")

    built: list[ChartSpec] = []
    for path in yaml_files:
        spec = build_spec(path, o_dir, root)
        built.append(spec)
        print(f"Built {spec.id} -> {o_dir / (spec.id + '.svg')}")

    build_gallery_html(built, o_dir, g_path)
    print(f"Updated visual gallery -> {g_path}")
    return built


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="chartgen", description="Cheetah stock chart generator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_build = sub.add_parser("build", help="Render YAML chart specs to Light/Dark SVGs + gallery.html")
    p_build.add_argument("--spec", default=None, help="Optional substring filter for spec filename")

    p_val = sub.add_parser("validate", help="Validate all YAML specs without writing files")
    p_val.add_argument("--spec", default=None, help="Optional substring filter for spec filename")

    p_fetch = sub.add_parser("fetch", help="Download historical OHLCV CSV into charts/data/real/")
    p_fetch.add_argument("ticker", help="Stock or ETF ticker symbol (e.g., AMGN, NVDA, QQQ)")
    p_fetch.add_argument("--start", required=True, help="Start date YYYY-MM-DD")
    p_fetch.add_argument("--end", required=True, help="End date YYYY-MM-DD")
    p_fetch.add_argument("--interval", choices=("1d", "1wk"), default="1d")
    p_fetch.add_argument("--out", default=None, help="Output CSV path")

    args = parser.parse_args(argv)
    root = _repo_root()

    if args.cmd == "build":
        build_all(spec_filter=args.spec)
        return 0

    if args.cmd == "validate":
        s_dir = root / "charts" / "specs"
        yaml_files = sorted(list(s_dir.glob("*.yaml")) + list(s_dir.glob("*.yml")))
        if args.spec:
            yaml_files = [p for p in yaml_files if args.spec in p.stem]
        for path in yaml_files:
            spec = load_spec(path)
            print(f"OK: {path.name} ({spec.id}, {spec.layout})")
        return 0

    if args.cmd == "fetch":
        out = Path(args.out) if args.out else (root / "charts" / "data" / "real" / f"{args.ticker.lower()}_{args.interval}.csv")
        saved = fetch_ticker(args.ticker, args.start, args.end, out, interval=args.interval)
        print(f"Saved {args.ticker} OHLCV -> {saved}")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
