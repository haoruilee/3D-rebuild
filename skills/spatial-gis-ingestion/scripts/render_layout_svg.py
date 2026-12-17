#!/usr/bin/env python3
"""Render site_layout.json as a crisp 2D orthographic SVG blueprint verification map.

Zero external dependencies: outputs an inspectable SVG showing north arrow,
metric scale bar, roads, water, tier-colored buildings, courtyard holes
(via fill-rule='evenodd'), portals, and hero/named building labels.
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib
from typing import Any

TIER_STYLES = {
    "hero": ("#d97706", "#78350f"),
    "standard": ("#64748b", "#334155"),
    "ruin": ("#a8a29e", "#57534e"),
    "prop": ("#22c55e", "#166534"),
}


def ring_to_svg_path(ring: list[list[float]], tx, ty) -> str:
    if not ring:
        return ""
    cmds = [f"M {tx(ring[0][0]):.2f} {ty(ring[0][1]):.2f}"]
    for pt in ring[1:]:
        cmds.append(f"L {tx(pt[0]):.2f} {ty(pt[1]):.2f}")
    cmds.append("Z")
    return " ".join(cmds)


def render_svg(layout: dict[str, Any], width_px: int = 1400) -> str:
    b = layout["bounds_m"]
    pad_m = max(12.0, 0.05 * max(b["max_x"] - b["min_x"], b["max_y"] - b["min_y"], 10.0))
    min_x, max_x = b["min_x"] - pad_m, b["max_x"] + pad_m
    min_y, max_y = b["min_y"] - pad_m, b["max_y"] + pad_m
    span_x = max(1.0, max_x - min_x)
    span_y = max(1.0, max_y - min_y)

    height_px = max(600, int(round(width_px * (span_y / span_x))))
    scale = min(width_px / span_x, height_px / span_y)

    def tx(x: float) -> float:
        return (x - min_x) * scale

    def ty(y: float) -> float:
        return height_px - (y - min_y) * scale

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width_px} {height_px}" width="{width_px}" height="{height_px}">',
        '<rect width="100%" height="100%" fill="#0f172a"/>',
    ]

    # Metric 50m grid
    grid_step = 50.0 if max(span_x, span_y) < 1200 else 100.0
    gx = int(min_x // grid_step) * grid_step
    while gx <= max_x:
        px = tx(gx)
        lines.append(f'<line x1="{px:.1f}" y1="0" x2="{px:.1f}" y2="{height_px}" stroke="#1e293b" stroke-width="1"/>')
        gx += grid_step
    gy = int(min_y // grid_step) * grid_step
    while gy <= max_y:
        py = ty(gy)
        lines.append(f'<line x1="0" y1="{py:.1f}" x2="{width_px}" y2="{py:.1f}" stroke="#1e293b" stroke-width="1"/>')
        gy += grid_step

    # Water bodies
    for w in layout.get("water", []):
        d = ring_to_svg_path(w["outer_ring"], tx, ty)
        lines.append(f'<path d="{d}" fill="#0284c7" fill-opacity="0.45" stroke="#38bdf8" stroke-width="1.2"/>')

    # Roads
    for r in layout.get("roads", []):
        pts = " ".join(f"{tx(p[0]):.2f},{ty(p[1]):.2f}" for p in r["centerline"])
        rw = max(1.5, r.get("width_m", 4.0) * scale)
        lines.append(
            f'<polyline points="{pts}" fill="none" stroke="#334155" stroke-width="{rw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    # Buildings with courtyard holes
    labels: list[str] = []
    for bldg in layout.get("buildings", []):
        tier = bldg.get("tier", "standard")
        fill, stroke = TIER_STYLES.get(tier, TIER_STYLES["standard"])
        d_parts = [ring_to_svg_path(bldg["outer_ring"], tx, ty)]
        for hole in bldg.get("holes", []):
            d_parts.append(ring_to_svg_path(hole, tx, ty))
        d_all = " ".join(d_parts)
        opacity = "0.88" if tier == "hero" else "0.72"
        lines.append(
            f'<path d="{d_all}" fill="{fill}" fill-opacity="{opacity}" fill-rule="evenodd" stroke="{stroke}" stroke-width="1.2"/>'
        )

        # Portals / doorways
        for portal in bldg.get("portals", []):
            if "xy" in portal and len(portal["xy"]) == 2:
                px, py = tx(portal["xy"][0]), ty(portal["xy"][1])
                lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="#fde047" stroke="#0f172a" stroke-width="0.8"/>')

        name = bldg.get("name") or ""
        if name and (tier == "hero" or len(layout.get("buildings", [])) <= 80):
            cx = sum(p[0] for p in bldg["outer_ring"]) / len(bldg["outer_ring"])
            cy = sum(p[1] for p in bldg["outer_ring"]) / len(bldg["outer_ring"])
            esc = html.escape(name[:26])
            weight = "bold" if tier == "hero" else "normal"
            color = "#fef3c7" if tier == "hero" else "#cbd5e1"
            labels.append(
                f'<text x="{tx(cx):.1f}" y="{ty(cy):.1f}" fill="{color}" font-family="sans-serif" font-size="11" font-weight="{weight}" text-anchor="middle">{esc}</text>'
            )

    lines.extend(labels)

    # Origin crosshair
    ox, oy = tx(0.0), ty(0.0)
    lines.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="5" fill="none" stroke="#f43f5e" stroke-width="1.8"/>')
    lines.append(f'<line x1="{ox-9:.1f}" y1="{oy:.1f}" x2="{ox+9:.1f}" y2="{oy:.1f}" stroke="#f43f5e" stroke-width="1.5"/>')
    lines.append(f'<line x1="{ox:.1f}" y1="{oy-9:.1f}" x2="{ox:.1f}" y2="{oy+9:.1f}" stroke="#f43f5e" stroke-width="1.5"/>')

    # HUD header, North arrow & Scale bar
    title = html.escape(layout.get("site_name", "Site Layout"))
    hole_total = sum(len(x.get("holes", [])) for x in layout.get("buildings", []))
    meta = f"Buildings: {len(layout.get('buildings', []))} | Courtyard holes: {hole_total} | Grid: {int(grid_step)}m"
    bar_px = grid_step * scale

    lines.extend(
        [
            '<rect x="18" y="18" width="460" height="64" rx="8" fill="#020617" fill-opacity="0.84" stroke="#334155"/>',
            f'<text x="32" y="44" fill="#f8fafc" font-family="sans-serif" font-size="16" font-weight="bold">{title}</text>',
            f'<text x="32" y="66" fill="#94a3b8" font-family="monospace" font-size="12">{html.escape(meta)}</text>',
            # Scale bar
            f'<line x1="32" y1="{height_px - 28}" x2="{32 + bar_px:.1f}" y2="{height_px - 28}" stroke="#f8fafc" stroke-width="3"/>',
            f'<text x="32" y="{height_px - 36}" fill="#f8fafc" font-family="monospace" font-size="12">{int(grid_step)} m</text>',
            # North arrow
            f'<polygon points="{width_px - 44},30 {width_px - 54},58 {width_px - 44},50 {width_px - 34},58" fill="#f8fafc"/>',
            f'<text x="{width_px - 44}" y="76" fill="#f8fafc" font-family="sans-serif" font-size="12" font-weight="bold" text-anchor="middle">N</text>',
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Input site_layout.json")
    parser.add_argument("--out", required=True, help="Output .svg path")
    parser.add_argument("--width", type=int, default=1400, help="SVG width in pixels")
    args = parser.parse_args()

    layout = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))
    svg = render_svg(layout, args.width)
    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    print(f"Rendered 2D verification map to {out_path}")


if __name__ == "__main__":
    main()
