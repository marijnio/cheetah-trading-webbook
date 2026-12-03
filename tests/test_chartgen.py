"""Unit and integration tests for `scripts.chartgen`."""

from __future__ import annotations

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

from scripts.chartgen.cli import build_all
from scripts.chartgen.data import load_csv
from scripts.chartgen.indicators import (
    compute_avwap,
    compute_ema,
    compute_rs_line,
    compute_sma,
    compute_volume_profile,
    compute_weis_wave,
)
from scripts.chartgen.layout import AxisMapping, Rect, compute_price_ticks
from scripts.chartgen.schema import DataSpec, load_spec, parse_spec_dict
from scripts.chartgen.synthetic import generate_synthetic

REPO_ROOT = Path(__file__).resolve().parents[1]


class IndicatorTests(unittest.TestCase):
    def test_sma_and_ema(self) -> None:
        closes = np.array([10.0, 11.0, 12.0, 13.0, 14.0])
        sma = compute_sma(closes, 3)
        self.assertTrue(np.isnan(sma[0]))
        self.assertTrue(np.isnan(sma[1]))
        np.testing.assert_allclose(sma[2:], [11.0, 12.0, 13.0])

        ema = compute_ema(closes, 3)
        self.assertTrue(np.isnan(ema[1]))
        self.assertAlmostEqual(ema[2], 11.0)
        # alpha = 0.5: next = 0.5*13 + 0.5*11 = 12.0, then 0.5*14 + 0.5*12 = 13.0
        np.testing.assert_allclose(ema[2:], [11.0, 12.0, 13.0])

    def test_avwap_exact(self) -> None:
        h = np.array([11.0, 12.0, 15.0, 16.0])
        l = np.array([9.0, 10.0, 12.0, 13.0])
        c = np.array([10.0, 11.0, 15.0, 13.0])
        v = np.array([100.0, 200.0, 300.0, 100.0])
        # Anchor at idx 1: typical[1]=11, vol=200; typical[2]=14, vol=300; typical[3]=14, vol=100
        avwap = compute_avwap(h, l, c, v, anchor_idx=1)
        self.assertTrue(np.isnan(avwap[0]))
        self.assertAlmostEqual(avwap[1], 11.0)
        self.assertAlmostEqual(avwap[2], (11 * 200 + 14 * 300) / 500.0)
        self.assertAlmostEqual(avwap[3], (11 * 200 + 14 * 300 + 14 * 100) / 600.0)

    def test_volume_profile_bounds(self) -> None:
        h = np.array([10.5, 11.0, 11.2, 11.5, 10.8])
        l = np.array([10.0, 10.4, 10.7, 10.8, 10.3])
        v = np.array([100, 300, 600, 500, 200], dtype=float)
        vp = compute_volume_profile(h, l, v, bins=10)
        self.assertGreaterEqual(vp.vah_price, vp.vpoc_price)
        self.assertLessEqual(vp.val_price, vp.vpoc_price)
        self.assertAlmostEqual(float(np.sum(vp.bin_volumes)), float(np.sum(v)), places=4)

    def test_rs_and_weis_wave(self) -> None:
        stock = np.linspace(10.0, 20.0, 60)
        bench = np.full(60, 100.0)
        rs = compute_rs_line(stock, bench, mode="mansfield", ma_period=20)
        self.assertTrue(np.isnan(rs[18]))
        self.assertGreater(rs[-1], 0.0)

        closes = np.array([10.0, 10.5, 11.0, 10.2, 9.8, 10.4])
        vols = np.array([100.0, 150.0, 200.0, 120.0, 180.0, 250.0])
        dirs, wvols = compute_weis_wave(closes, vols, reversal_pct=0.05)
        self.assertEqual(dirs[2], 1)
        self.assertAlmostEqual(wvols[2], 450.0)
        self.assertEqual(dirs[3], -1)
        self.assertAlmostEqual(wvols[3], 120.0)
        self.assertEqual(dirs[5], 1)
        self.assertAlmostEqual(wvols[5], 250.0)


class LayoutAndDataTests(unittest.TestCase):
    def test_axis_mapping_log_and_linear(self) -> None:
        rect = Rect(20.0, 10.0, 400.0, 200.0)
        m_log = AxisMapping(rect, bar_count=10, y_min=10.0, y_max=100.0, scale="log")
        self.assertAlmostEqual(m_log.y_of(10.0), rect.bottom)
        self.assertAlmostEqual(m_log.y_of(100.0), rect.y)
        self.assertAlmostEqual(m_log.y_of(31.6227766), rect.y + 100.0, places=3)

        with self.assertRaises(ValueError):
            AxisMapping(rect, bar_count=10, y_min=0.0, y_max=100.0, scale="log")

        ticks = compute_price_ticks(17.5, 60.0, "log", 340.0)
        self.assertGreaterEqual(len(ticks), 4)
        ys = [m_log.y_of(v) for v, _ in ticks if 10.0 <= v <= 100.0]
        self.assertEqual(ys, sorted(ys, reverse=True))

    def test_csv_loader_and_weekly_resample(self) -> None:
        csv_text = "\n".join(
            [
                "Date,Open,High,Low,Close,Volume",
                "2024-01-02,10.0,11.0,9.5,10.5,1000",
                "2024-01-03,10.5,11.5,10.2,11.2,1200",
                "2024-01-04,11.2,12.0,11.0,11.8,1400",
                "2024-01-08,11.8,12.5,11.5,12.1,900",
                "2024-01-09,12.1,12.8,11.9,12.6,1100",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.csv"
            p.write_text(csv_text, encoding="utf-8")
            weekly = load_csv(p, resample="weekly", warmup_bars=0)
            self.assertEqual(weekly.visible_count, 2)
            self.assertAlmostEqual(weekly.open[0], 10.0)
            self.assertAlmostEqual(weekly.high[0], 12.0)
            self.assertAlmostEqual(weekly.low[0], 9.5)
            self.assertAlmostEqual(weekly.close[0], 11.8)
            self.assertAlmostEqual(weekly.volume[0], 3600.0)

    def test_synthetic_determinism_and_invariants(self) -> None:
        spec = DataSpec(
            source="synthetic",
            seed=99,
            start_date="2024-02-01",
            freq="daily",
            warmup_bars=20,
            start_price=50.0,
            segments=[
                {"type": "trend", "bars": 15, "target_price": 62.0},
                {"type": "contraction", "bars": 10, "low_price": 54.0, "end_price": 61.0},
            ],
        )
        s1 = generate_synthetic(spec)
        s2 = generate_synthetic(spec)
        np.testing.assert_array_equal(s1.close, s2.close)
        np.testing.assert_array_equal(s1.volume, s2.volume)
        self.assertTrue(np.all(s1.low <= np.minimum(s1.open, s1.close) + 1e-9))
        self.assertTrue(np.all(s1.high >= np.maximum(s1.open, s1.close) - 1e-9))
        self.assertTrue(np.all(s1.volume > 0))


class SchemaAndPilotBuildTests(unittest.TestCase):
    def test_invalid_spec_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_spec_dict({"id": "bad", "layout": "dual_stack", "panels": []})

    def test_chapter_specs_build_valid_svgs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            out_dir = tmp_path / "charts"
            gallery = tmp_path / "gallery.html"
            built = build_all(
                specs_dir=REPO_ROOT / "charts" / "specs",
                out_dir=out_dir,
                gallery_path=gallery,
            )
            self.assertEqual(len(built), 22)
            self.assertTrue(gallery.exists())
            for spec in built:
                svg_file = out_dir / f"{spec.id}.svg"
                self.assertTrue(svg_file.exists(), f"Missing {svg_file}")
                self.assertFalse((out_dir / f"{spec.id}.light.svg").exists())
                self.assertFalse((out_dir / f"{spec.id}.dark.svg").exists())
                svg_text = svg_file.read_text(encoding="utf-8")
                self.assertIn("#E03E1A", svg_text)
                self.assertIn("#141210", svg_text)
                root = ET.fromstring(svg_text)
                self.assertTrue(root.tag.endswith("svg"))

    def test_all_22_charts_embedded_in_chapters(self) -> None:
        chapter_text = "\n".join(
            p.read_text(encoding="utf-8")
            for p in sorted((REPO_ROOT / "docs" / "chapters").glob("*.md"))
        )
        charts = sorted((REPO_ROOT / "docs" / "assets" / "charts").glob("ch*.svg"))
        self.assertEqual(len(charts), 22)
        for chart_path in charts:
            self.assertIn(f"assets/charts/{chart_path.name}", chapter_text)


if __name__ == "__main__":
    unittest.main()
