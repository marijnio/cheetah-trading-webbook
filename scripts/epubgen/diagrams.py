"""Render the book's Mermaid flowcharts / state diagrams as e-ink friendly PNGs.

Mermaid needs a browser at render time, which e-readers do not have. The book only uses
simple ``flowchart`` and ``stateDiagram-v2`` blocks, so a small layered top-to-bottom
layout (always vertical: it suits a portrait screen) is enough.
"""

from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field
from html import escape

CANVAS_W = 1000
FONT = "Liberation Sans, Arial, DejaVu Sans, sans-serif"
NODE_FS = 25
EDGE_FS = 21
LINE_H = 1.25
NODE_PAD_X, NODE_PAD_Y = 22, 16
LAYER_GAP = 100
NODE_GAP = 26
MAX_NODE_W = 440


@dataclass
class Node:
    id: str
    label: str
    shape: str = "rect"  # rect | decision | terminal
    layer: int = 0
    x: float = 0.0
    y: float = 0.0
    w: float = 0.0
    h: float = 0.0
    lines: list[str] = field(default_factory=list)


@dataclass
class Edge:
    src: str
    dst: str
    label: str = ""
    dotted: bool = False



def _parse_node_ref(text: str, nodes: dict[str, Node]) -> str:
    text = text.strip()
    if text == "[*]":
        return "[*]"
    m = re.match(r'^([A-Za-z0-9_]+)\s*(\[|\{|\()\s*"?(.*?)"?\s*(\]|\}|\))\s*$', text)
    if m:
        nid, opener, label = m.group(1), m.group(2), m.group(3)
        shape = "decision" if opener == "{" else "rect"
        nodes[nid] = Node(nid, label.replace("<br/>", " ").replace("&amp;", "&"), shape)
        return nid
    nid = re.match(r"^[A-Za-z0-9_]+", text).group(0)  # type: ignore[union-attr]
    nodes.setdefault(nid, Node(nid, nid))
    return nid


def parse(src: str) -> tuple[list[Node], list[Edge]]:
    nodes: dict[str, Node] = {}
    edges: list[Edge] = []
    for raw in src.splitlines():
        line = raw.strip()
        if not line or line.startswith(("flowchart", "graph", "stateDiagram", "classDef", "class ", "%%")):
            continue
        sm = re.match(r'^state\s+"(.*?)"\s+as\s+(\w+)$', line)
        if sm:
            nodes[sm.group(2)] = Node(sm.group(2), sm.group(1))
            continue
        # state diagrams use "A --> B : label"
        state_label = ""
        stm = re.match(r"^(.*?-->.*?)\s*:\s*(.+)$", line)
        if stm and "|" not in line:
            line, state_label = stm.group(1), stm.group(2).strip().strip('"')
        # Split a chain on arrows left-to-right.
        parts = re.split(r"\s*(-\.->|-->|==>|---)\s*(?:\|\s*\"?(.*?)\"?\s*\|\s*)?", line)
        # parts = [n0, arrow, label, n1, arrow, label, n2, ...]
        if len(parts) < 4:
            continue
        refs = [parts[0]] + parts[3::3]
        arrows = parts[1::3]
        labels = parts[2::3]
        ids = [_parse_node_ref(r, nodes) for r in refs]
        for k, (a, b) in enumerate(zip(ids, ids[1:], strict=False)):
            lbl = (labels[k] or state_label or "").replace("&amp;", "&")
            edges.append(Edge(a, b, lbl, dotted=arrows[k] == "-.->"))
    # State pseudo-nodes
    for e in edges:
        for nid in (e.src, e.dst):
            if nid == "[*]" and nid not in nodes:
                nodes[nid] = Node(nid, "", "terminal")
    return list(nodes.values()), edges


def _assign_layers(nodes: list[Node], edges: list[Edge]) -> list[Edge]:
    """Longest-path layering; edges that would close a cycle are returned as back-edges."""
    by_id = {n.id: n for n in nodes}
    adj: dict[str, list[str]] = {n.id: [] for n in nodes}
    for e in edges:
        adj[e.src].append(e.dst)
    back: set[tuple[str, str]] = set()
    state: dict[str, int] = {}

    def dfs(u: str) -> None:
        state[u] = 1
        for v in adj[u]:
            if state.get(v) == 1:
                back.add((u, v))
            elif v not in state:
                dfs(v)
        state[u] = 2

    # Start from nodes with no incoming edge first (e.g. [*] / first node).
    indeg = {n.id: 0 for n in nodes}
    for e in edges:
        indeg[e.dst] += 1
    for n in nodes:
        if indeg[n.id] == 0 and n.id not in state:
            dfs(n.id)
    for n in nodes:
        if n.id not in state:
            dfs(n.id)

    fwd = [e for e in edges if (e.src, e.dst) not in back]
    changed = True
    while changed:
        changed = False
        for e in fwd:
            if by_id[e.dst].layer < by_id[e.src].layer + 1:
                by_id[e.dst].layer = by_id[e.src].layer + 1
                changed = True
    return [e for e in edges if (e.src, e.dst) in back]


def _measure(n: Node) -> None:
    if n.shape == "terminal":
        n.w = n.h = 34
        return
    wrap = 20 if n.shape == "decision" else 24
    n.lines = textwrap.wrap(n.label, width=wrap) or [""]
    longest = max(len(line) for line in n.lines)
    n.w = min(MAX_NODE_W, longest * NODE_FS * 0.56 + 2 * NODE_PAD_X)
    n.h = len(n.lines) * NODE_FS * LINE_H + 2 * NODE_PAD_Y
    if n.shape == "decision":
        n.w += 30


def render_svg(src: str) -> str:
    nodes, edges = parse(src)
    by_id = {n.id: n for n in nodes}
    back = _assign_layers(nodes, edges)
    for n in nodes:
        _measure(n)

    layers: dict[int, list[Node]] = {}
    for n in nodes:
        layers.setdefault(n.layer, []).append(n)

    # Order nodes inside layers by the mean x of their parents to limit crossings.
    parents: dict[str, list[str]] = {}
    for e in edges:
        if (e.src, e.dst) not in {(b.src, b.dst) for b in back}:
            parents.setdefault(e.dst, []).append(e.src)

    margin = 60  # room on the right for back-edge loops
    y = 30.0
    for li in sorted(layers):
        row = layers[li]
        if li > 0:
            row.sort(key=lambda n: sum(by_id[p].x for p in parents.get(n.id, [])) / max(1, len(parents.get(n.id, []))))
        # Shrink boxes if the row would overflow the canvas.
        avail = CANVAS_W - margin * 2
        total = sum(n.w for n in row) + NODE_GAP * (len(row) - 1)
        if total > avail:
            k = (avail - NODE_GAP * (len(row) - 1)) / sum(n.w for n in row)
            for n in row:
                n.w *= k
                n.lines = textwrap.wrap(n.label, width=max(8, int(len(max(n.lines, key=len)) * k)))
                n.h = len(n.lines) * NODE_FS * LINE_H + 2 * NODE_PAD_Y
        total = sum(n.w for n in row) + NODE_GAP * (len(row) - 1)
        x = (CANVAS_W - total) / 2 - margin / 4
        row_h = max(n.h for n in row)
        for n in row:
            n.x = x + n.w / 2
            n.y = y + row_h / 2
            x += n.w + NODE_GAP
        y += row_h + LAYER_GAP
    height = y - LAYER_GAP + 40

    out: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_W}" height="{height:.0f}" '
        f'viewBox="0 0 {CANVAS_W} {height:.0f}" font-family="{FONT}">',
        '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>',
        f'<rect width="{CANVAS_W}" height="{height:.0f}" fill="#fff"/>',
    ]

    labels: list[str] = []
    back_set = {(b.src, b.dst) for b in back}
    right_x = max(n.x + n.w / 2 for n in nodes) + 45
    left_x = min(n.x - n.w / 2 for n in nodes) - 45
    loops = 0

    def add_label(text: str, x: float, y: float, anchor: str, wrap: int = 24) -> None:
        ls = textwrap.wrap(text, width=wrap)
        lh = EDGE_FS * 1.2
        bw = max(len(s) for s in ls) * EDGE_FS * 0.5 + 12
        bh = len(ls) * lh + 6
        bx = {"start": x, "end": x - bw, "middle": x - bw / 2}[anchor]
        labels.append(f'<rect x="{bx:.1f}" y="{y - bh / 2:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#fff"/>')
        for j, line in enumerate(ls):
            ty = y - bh / 2 + 3 + lh * (j + 0.8)
            labels.append(
                f'<text x="{bx + bw / 2:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="{EDGE_FS}" '
                f'font-style="italic" fill="#000">{escape(line)}</text>'
            )

    for e in edges:
        a, b = by_id[e.src], by_id[e.dst]
        dash = ' stroke-dasharray="9 7"' if e.dotted else ""
        is_back = (e.src, e.dst) in back_set
        is_skip = (not is_back) and (b.layer - a.layer > 1)
        if is_back or is_skip:
            # Route long / cyclic edges around the outside so they never cross other boxes.
            off = (loops % 2) * 40
            loops += 1
            if is_back:
                side = right_x + off
                x1, x2 = a.x + a.w / 2, b.x + b.w / 2
                tip = x2 + 2
            else:
                side = left_x - off
                x1, x2 = a.x - a.w / 2, b.x - b.w / 2
                tip = x2 - 2
            y1, y2 = a.y, b.y
            out.append(
                f'<path d="M{x1:.1f},{y1:.1f} C{side:.1f},{y1:.1f} {side:.1f},{y2:.1f} {tip:.1f},{y2:.1f}" '
                f'fill="none" stroke="#000" stroke-width="2.5"{dash} marker-end="url(#ah)"/>'
            )
            if e.label:
                add_label(e.label, side + (10 if is_back else -10), (y1 + y2) / 2, "start" if is_back else "end", wrap=16)
            continue
        x1, y1 = a.x, a.y + a.h / 2
        x2, y2 = b.x, b.y - b.h / 2
        sibs = [s for s in edges if s.src == e.src and (s.src, s.dst) not in back_set and by_id[s.dst].layer - a.layer == 1]
        side_pref = "start"
        if len(sibs) > 1:
            idx = sibs.index(e)
            x1 = a.x + (idx - (len(sibs) - 1) / 2) * min(a.w / len(sibs), 150)
            order = sorted(sibs, key=lambda s: by_id[s.dst].x)
            rank = order.index(e)
            side_pref = "end" if rank < len(order) / 2 - 0.01 and rank == 0 else "start"
        midy = y1 + (y2 - y1) * 0.4
        out.append(
            f'<path d="M{x1:.1f},{y1:.1f} L{x1:.1f},{midy:.1f} L{x2:.1f},{midy:.1f} L{x2:.1f},{y2:.1f}" '
            f'fill="none" stroke="#000" stroke-width="2.5"{dash} marker-end="url(#ah)"/>'
        )
        if e.label:
            add_label(e.label, x2 + (-10 if side_pref == "end" else 10), midy + (y2 - midy) * 0.5, side_pref, wrap=22)

    for n in nodes:
        if n.shape == "terminal":
            out.append(f'<circle cx="{n.x:.1f}" cy="{n.y:.1f}" r="{n.w / 2:.1f}" fill="#000"/>')
            continue
        x0, y0 = n.x - n.w / 2, n.y - n.h / 2
        if n.shape == "decision":
            c = 24
            pts = (
                f"{x0 + c:.1f},{y0:.1f} {x0 + n.w - c:.1f},{y0:.1f} {x0 + n.w:.1f},{n.y:.1f} "
                f"{x0 + n.w - c:.1f},{y0 + n.h:.1f} {x0 + c:.1f},{y0 + n.h:.1f} {x0:.1f},{n.y:.1f}"
            )
            out.append(f'<polygon points="{pts}" fill="#e6e6e6" stroke="#000" stroke-width="3"/>')
        else:
            out.append(
                f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{n.w:.1f}" height="{n.h:.1f}" rx="10" '
                f'fill="#fff" stroke="#000" stroke-width="3"/>'
            )
        top = n.y - len(n.lines) * NODE_FS * LINE_H / 2
        for j, s in enumerate(n.lines):
            ty = top + NODE_FS * LINE_H * (j + 0.78)
            out.append(
                f'<text x="{n.x:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="{NODE_FS}" '
                f'font-weight="600" fill="#000">{escape(s)}</text>'
            )
    out.extend(labels)
    out.append("</svg>")
    return "\n".join(out)


def diagram_png(src: str, width: int = 1264) -> bytes:
    from .eink import rasterize

    return rasterize(render_svg(src), width)
