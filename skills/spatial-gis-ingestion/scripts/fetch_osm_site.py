#!/usr/bin/env python3
"""Fetch buildings, roads, and water from OpenStreetMap Overpass API into site_layout.json."""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import urllib.parse
import urllib.request
from typing import Any

WGS84_RADIUS_M = 6378137.0
OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]

ROAD_WIDTHS = {
    "motorway": 14.0,
    "trunk": 12.0,
    "primary": 10.0,
    "secondary": 8.5,
    "tertiary": 7.0,
    "residential": 6.0,
    "service": 4.2,
    "pedestrian": 5.0,
    "footway": 2.4,
    "path": 2.0,
    "cycleway": 2.5,
}


def project_lonlat(lon: float, lat: float, origin_lon: float, origin_lat: float) -> list[float]:
    cos_lat = math.cos(math.radians(origin_lat))
    x = round(math.radians(lon - origin_lon) * WGS84_RADIUS_M * cos_lat, 3)
    y = round(math.radians(lat - origin_lat) * WGS84_RADIUS_M, 3)
    return [x, y]


def signed_ring_area(ring: list[list[float]]) -> float:
    area = 0.0
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return 0.5 * area


def parse_height(tags: dict[str, str], default_level_m: float = 3.7) -> tuple[float, int]:
    raw_h = tags.get("height", "")
    m = re.search(r"([0-9]+(?:\.[0-9]+)?)", raw_h)
    levels_raw = tags.get("building:levels", "")
    lm = re.search(r"([0-9]+)", levels_raw)
    levels = int(lm.group(1)) if lm else 2
    if m:
        return round(max(2.5, float(m.group(1))), 2), max(1, levels)
    if lm:
        return round(levels * default_level_m + 1.2, 2), max(1, levels)
    btype = tags.get("building", "")
    if btype in ("university", "library", "civic", "hospital", "hotel"):
        return 16.0, 4
    if btype in ("dormitory", "apartments"):
        return 21.0, 6
    return 9.0, 2


def fetch_overpass(south: float, west: float, north: float, east: float) -> dict[str, Any]:
    query = f"""
    [out:json][timeout:45];
    (
      way["building"]({south},{west},{north},{east});
      relation["building"]({south},{west},{north},{east});
      way["highway"]({south},{west},{north},{east});
      way["natural"="water"]({south},{west},{north},{east});
    );
    out body;
    >;
    out skel qt;
    """
    data = urllib.parse.urlencode({"data": query}).encode("utf-8")
    last_err: Exception | None = None
    for endpoint in OVERPASS_ENDPOINTS:
        try:
            req = urllib.request.Request(
                endpoint,
                data=data,
                headers={"User-Agent": "3D-rebuild-osm-ingestor/1.0"},
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Overpass query failed across endpoints: {last_err}")


def build_layout(osm: dict[str, Any], bbox: tuple[float, float, float, float], site_name: str) -> dict[str, Any]:
    south, west, north, east = bbox
    origin_lat = round(0.5 * (south + north), 7)
    origin_lon = round(0.5 * (west + east), 7)

    nodes: dict[int, tuple[float, float]] = {}
    ways: dict[int, dict[str, Any]] = {}
    relations: list[dict[str, Any]] = []

    for el in osm.get("elements", []):
        etype = el.get("type")
        if etype == "node":
            nodes[el["id"]] = (el["lon"], el["lat"])
        elif etype == "way":
            ways[el["id"]] = el
        elif etype == "relation":
            relations.append(el)

    def way_coords(way_id: int) -> list[list[float]]:
        w = ways.get(way_id)
        if not w:
            return []
        pts = [project_lonlat(*nodes[nid], origin_lon, origin_lat) for nid in w.get("nodes", []) if nid in nodes]
        if len(pts) > 1 and pts[0] == pts[-1]:
            pts = pts[:-1]
        return pts

    member_ways_in_relations: set[int] = set()
    buildings: list[dict[str, Any]] = []
    roads: list[dict[str, Any]] = []
    water: list[dict[str, Any]] = []
    xs: list[float] = [0.0]
    ys: list[float] = [0.0]

    for rel in relations:
        tags = rel.get("tags") or {}
        if "building" not in tags:
            continue
        outers: list[list[list[float]]] = []
        inners: list[list[list[float]]] = []
        for mem in rel.get("members", []):
            if mem.get("type") == "way":
                wid = mem["ref"]
                member_ways_in_relations.add(wid)
                ring = way_coords(wid)
                if len(ring) >= 3:
                    if mem.get("role") == "inner":
                        inners.append(ring)
                    else:
                        outers.append(ring)
        if not outers:
            continue
        height_m, levels = parse_height(tags)
        for idx, outer in enumerate(outers):
            if abs(signed_ring_area(outer)) < 8.0:
                continue
            if signed_ring_area(outer) < 0:
                outer.reverse()
            for px, py in outer:
                xs.append(px)
                ys.append(py)
            buildings.append(
                {
                    "id": f"osm_rel_{rel['id']}" if idx == 0 else f"osm_rel_{rel['id']}_{idx+1}",
                    "name": tags.get("name", f"Building {rel['id']}"),
                    "tier": "standard",
                    "archetype": tags.get("building", "yes"),
                    "ground_z": 0.0,
                    "height_m": height_m,
                    "levels": levels,
                    "roof_type": "gable" if tags.get("roof:shape") in ("gabled", "hipped") else "flat",
                    "outer_ring": outer,
                    "holes": inners if idx == 0 else [],
                    "source_tags": {k: tags[k] for k in ("name", "building", "building:levels", "height") if k in tags},
                }
            )

    for wid, w in ways.items():
        tags = w.get("tags") or {}
        if "building" in tags and wid not in member_ways_in_relations:
            ring = way_coords(wid)
            if len(ring) >= 3 and abs(signed_ring_area(ring)) >= 8.0:
                if signed_ring_area(ring) < 0:
                    ring.reverse()
                height_m, levels = parse_height(tags)
                for px, py in ring:
                    xs.append(px)
                    ys.append(py)
                buildings.append(
                    {
                        "id": f"osm_way_{wid}",
                        "name": tags.get("name", f"Building {wid}"),
                        "tier": "standard",
                        "archetype": tags.get("building", "yes"),
                        "ground_z": 0.0,
                        "height_m": height_m,
                        "levels": levels,
                        "roof_type": "gable" if tags.get("roof:shape") in ("gabled", "hipped") else "flat",
                        "outer_ring": ring,
                        "holes": [],
                        "source_tags": {k: tags[k] for k in ("name", "building", "building:levels", "height") if k in tags},
                    }
                )
        elif "highway" in tags:
            pts = [project_lonlat(*nodes[nid], origin_lon, origin_lat) for nid in w.get("nodes", []) if nid in nodes]
            if len(pts) >= 2:
                for px, py in pts:
                    xs.append(px)
                    ys.append(py)
                hw = tags["highway"]
                roads.append(
                    {
                        "id": f"road_{wid}",
                        "name": tags.get("name", ""),
                        "kind": hw,
                        "width_m": ROAD_WIDTHS.get(hw, 4.0),
                        "centerline": pts,
                    }
                )
        elif tags.get("natural") == "water":
            ring = way_coords(wid)
            if len(ring) >= 3:
                water.append({"id": f"water_{wid}", "name": tags.get("name", ""), "elevation_m": -0.3, "outer_ring": ring})

    return {
        "schema_version": "1.0.0",
        "site_name": site_name,
        "source_attribution": "© OpenStreetMap contributors (ODbL 1.0)",
        "origin": {"lon": origin_lon, "lat": origin_lat, "elevation_m": 0.0},
        "coordinate_system": {"unit": "meters", "x_axis": "east", "y_axis": "north"},
        "bounds_m": {
            "min_x": round(min(xs), 3),
            "min_y": round(min(ys), 3),
            "max_x": round(max(xs), 3),
            "max_y": round(max(ys), 3),
        },
        "buildings": buildings,
        "roads": roads,
        "water": water,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bbox", required=True, help="south,west,north,east in WGS84 degrees")
    parser.add_argument("--name", default="OSM Site Layout", help="Site display name")
    parser.add_argument("--out", required=True, help="Output site_layout.json path")
    args = parser.parse_args()

    parts = [float(x.strip()) for x in args.bbox.split(",")]
    if len(parts) != 4:
        raise SystemExit("--bbox must have 4 comma-separated floats: south,west,north,east")
    bbox = (parts[0], parts[1], parts[2], parts[3])

    osm = fetch_overpass(*bbox)
    layout = build_layout(osm, bbox, args.name)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(layout['buildings'])} buildings, {len(layout['roads'])} roads to {out_path}")


if __name__ == "__main__":
    main()
