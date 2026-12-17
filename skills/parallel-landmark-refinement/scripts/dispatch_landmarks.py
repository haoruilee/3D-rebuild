#!/usr/bin/env python3
"""Generate conflict-free parallel subagent briefs for hero landmarks from site_layout.json."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
from typing import Any


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_]+", "_", text.strip().lower()).strip("_")
    return s or "landmark"


def generate_brief(bldg: dict[str, Any], target: str, port: int, site_name: str) -> tuple[str, str]:
    bid = slugify(str(bldg["id"]))
    ext = "py" if target == "blender" else "js"
    subdir = "buildings" if target == "blender" else "landmarks"
    owned_file = f"src/{subdir}/{bid}.{ext}"

    ring = bldg["outer_ring"]
    cx = round(sum(p[0] for p in ring) / len(ring), 3)
    cy = round(sum(p[1] for p in ring) / len(ring), 3)
    min_x = round(min(p[0] for p in ring), 3)
    max_x = round(max(p[0] for p in ring), 3)
    min_y = round(min(p[1] for p in ring), 3)
    max_y = round(max(p[1] for p in ring), 3)

    budget_line = (
        "<= 180,000 triangles (instanced repeats), <= 10 Principled BSDF materials, script <= 250 lines"
        if target == "blender"
        else "<= 20,000 triangles, <= 3 draw calls (merged geometry per material), 60 FPS budget"
    )

    refs = bldg.get("reference_urls") or []
    refs_md = "\n".join(f"- {u}" for u in refs) if refs else "- Search public ground-level references / archaeological plans before modeling."

    md = f"""# Subagent Landmark Brief: {bldg.get('name', bid)} (`{bldg['id']}`)

- **Site**: {site_name}
- **Target Runtime**: `{target}`
- **Exclusive Owned File**: `{owned_file}` (DO NOT edit shared index/assembly files or run `git commit`)
- **Assigned Preview Port**: `{port}`
- **Snapshot Output Dir**: `build/snapshots/{bid}/`

## Spatial Contract (Local Meters)

- **Centroid (`x_east`, `y_north`)**: `({cx}, {cy})`
- **Ground Elevation (`ground_z`)**: `{bldg.get('ground_z', 0.0)} m`
- **Footprint Span**: `{round(max_x - min_x, 2)} m (E-W) x {round(max_y - min_y, 2)} m (N-S)`
- **Baseline Height**: `{bldg.get('height_m', 8.0)} m` (`roof_type`: `{bldg.get('roof_type', 'gable')}`)
- **Courtyard Holes Count**: `{len(bldg.get('holes', []))}`
- **Portals / Doors**: `{json.dumps(bldg.get('portals', []), ensure_ascii=False)}`

## Budget & Quality Gates

- **Geometry Budget**: {budget_line}
- **Z-Fighting Rule**: Offset wall trims, plaques, fresco panels, and frames by `0.02 - 0.04 m` proud of primary walls.
- **Anti-Hallucination Rule**: Report ONLY reference images that returned HTTP 200 and were visually inspected. Label inferred features explicitly.

## Initial Reference Leads

{refs_md}

## Outer Ring Coordinates (x_east, y_north)

```json
{json.dumps(ring)}
```
"""
    return owned_file, md


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout", required=True, help="Path to site_layout.json")
    parser.add_argument("--target", choices=["blender", "threejs"], default="threejs")
    parser.add_argument("--base-port", type=int, default=8410)
    parser.add_argument("--out-dir", required=True, help="Directory to write brief markdown files and manifest.json")
    args = parser.parse_args()

    layout = json.loads(pathlib.Path(args.layout).read_text(encoding="utf-8"))
    heroes = [b for b in layout.get("buildings", []) if b.get("tier") == "hero"]
    if not heroes:
        heroes = layout.get("buildings", [])[:5]

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    manifest = []
    for idx, bldg in enumerate(heroes, start=1):
        port = args.base_port + idx
        owned_file, md = generate_brief(bldg, args.target, port, layout.get("site_name", "Site"))
        slug = slugify(str(bldg["id"]))
        brief_path = out_dir / f"{idx:02d}_{slug}.md"
        brief_path.write_text(md, encoding="utf-8")
        manifest.append(
            {
                "order": idx,
                "building_id": bldg["id"],
                "name": bldg.get("name", slug),
                "owned_file": owned_file,
                "brief_file": str(brief_path),
                "preview_port": port,
            }
        )

    manifest_path = out_dir / "dispatch_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Dispatched {len(manifest)} isolated landmark briefs to {out_dir}")


if __name__ == "__main__":
    main()
