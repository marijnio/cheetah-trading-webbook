"""Color palette and typography tokens synced to the Cheetah Trading Playbook."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    """Visual styling tokens for light-mode chart plates with vermilion annotations."""

    name: str
    canvas_bg: str
    plot_bg: str
    header_bg: str
    frame_stroke: str
    grid_stroke: str
    ink_primary: str
    ink_secondary: str
    ink_tertiary: str
    volume_bar: str
    volume_bar_muted: str
    volume_bar_hollow_fill: str
    zone_fill: str
    zone_opacity: float
    vp_bar_fill: str
    vp_bar_opacity: float
    vp_vpoc_opacity: float
    annotation_primary: str
    annotation_secondary: str
    font_sans: str = (
        "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    )
    font_mono: str = (
        "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    )


LIGHT_THEME = Theme(
    name="light_vermilion_markup",
    canvas_bg="#FCFBF8",
    plot_bg="#FFFFFF",
    header_bg="#EFEAE1",
    frame_stroke="#B9B0A2",
    grid_stroke="#E6E0D5",
    ink_primary="#141210",
    ink_secondary="#5E574E",
    ink_tertiary="#938B80",
    volume_bar="#1C1917",
    volume_bar_muted="#ABA397",
    volume_bar_hollow_fill="#FFFFFF",
    zone_fill="#1C1917",
    zone_opacity=0.065,
    vp_bar_fill="#1C1917",
    vp_bar_opacity=0.14,
    vp_vpoc_opacity=0.30,
    annotation_primary="#E03E1A",
    annotation_secondary="#C93514",
)


def get_theme() -> Theme:
    """Return the canonical Light chart theme."""
    return LIGHT_THEME
