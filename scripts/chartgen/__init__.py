"""Cheetah Stock Chart Generation System (`chartgen`).

Generates Minervini-inspired, publication-grade Light and Dark SVG stock charts
from declarative YAML specifications using real cached or deterministic synthetic
OHLCV data.
"""

from .cli import build_all, build_spec

__all__ = ["build_all", "build_spec"]
__version__ = "0.1.0"
