#!/usr/bin/env python3
"""Fetch building footprints from an ArcGIS REST FeatureServer layer into site_layout.json.

Compatible with archaeological and municipal GIS services, including the Pompeii
Bibliography and Mapping Project (PBMP_NavMap2_BLD/FeatureServer/0).
 Preserves inner courtyard holes (atria, peristyles) and doorway attributes.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import urllib.parse
import urllib.request
from typing import Any

WGS84_RADIUS_M = 6378137.0


def signed_ring_area(ring: list[list[float]]) -> float:
    area = 0.0
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][0], ring[i][1]
        x2, y2 = ring[(i + 1) % n][0], ring[(i + 1) % n][1]
        area += x1 * y2 - x2 * y1
    return 0.5 * area


def simplify_collinear(pts: list[list[float]], tol_m: float = 0.15) -> list[list[float]]:
    if len(pts) > 1 and pts[0] == pts[-1]:
        pts = pts[:-1]
    if len(pts) <= 3:
        return [[round(p[0], 3), round(p[1], 3)] for p in pts]
    out: list[list[float]] = []
    n = len(pts)
    for i in range(n):
        prev_p = out[-1] if out else pts[i - 1]
        curr_p = pts[i]
        next_p = pts[(i + 1) % n]
        dx, dy = next_p[0] - prev_p[0], next_p[1] - prev_p[1]
        seg_len = math.hypot(dx, dy)
        if seg_len < 1e-6:
            continue
        cross_dist = abs(dx * (prev_p[1] - curr_p[1]) - (prev_p[0] - curr_p[0]) * dy) / seg_len
        if cross_dist >= tol_m or len(out) < 3:
            out.append([round(curr_p[0], 3), round(curr_p[1], 3)])
    return out if len(out) >= 3 else [[round(p[0], 3), round(p[1], 3)] for p in pts]


def project_lonlat(lon: float, lat: float, origin_lon: float, origin_lat: float) -> list[float]:
    cos_lat = math.cos(math.radians(origin_lat))
    x = math.radians(lon - origin_lon) * WGS84_RADIUS_M * cos_lat
    y = math.radians(lat - origin_lat) * WGS84_RADIUS_M
    return [x, y]


def query_arcgis_geojson(
    service_url: str,
    bbox: str | None,
    where: str,
    limit: int,
    page_size: int = 500,
) -> list[dict[str, Any]]:
    base_query_url = service_url.rstrip("/") + "/query"
    features: list[dict[str, Any]] = []
    offset = 0

    while len(features) < limit:
        batch = min(page_size, limit - len(features))
        params: dict[str, Any] = {
            "where": where,
            "outFields": "*",
            "outSR": "4326",
            "f": "geojson",
            "resultOffset": offset,
            "resultRecordCount": batch,
        }
        if bbox:
            params["geometry"] = bbox
            params["geometryType"] = "esriGeometryEnvelope"
            params["inSR"] = "4326"
            params["spatialRel"] = "esriSpatialRelIntersects"

        url = f"{base_query_url}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url, headers={"User-Agent": "3D-rebuild-gis-ingestor/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))

        page = payload.get("features") or []
        if not page:
            break
        features.extend(page)
        if len(page) < batch:
            break
        offset += len(page)

    return features[:limit]


def estimate_height_from_props(props: dict[str, Any], default_height: float) -> tuple[float, str, str]:
    for key in ("HEIGHT", "height", "HEIGHT_M", "BLDG_HEIGHT"):
        if props.get(key) not in (None, "", 0):
            try:
                return float(props[key]), "standard", "flat"
            except (TypeError, ValueError):
                pass

    func = str(
        props.get("FUNCTION_ESCHEBACH")
        or props.get("FCLASS_NAME")
        or props.get("FCLASS_ALIAS")
        or ""
    ).lower()
    name = str(props.get("NAME") or "").lower()
    combined = f"{func} {name}"

    if any(
        k in combined
        for k in (
            "temple",
            "religious",
            "basilica",
            "amphitheat",
            "theat",
            "entertainment",
            "bath",
            "thermae",
            "macellum",
            "public building",
            "forum",
        )
    ):
        return 10.5, "hero", "gable"
    if any(k in combined for k in ("house", "domus", "casa", "villa", "dwelling")):
        return 6.4, "standard", "atrium_pitched"
    if any(k in combined for k in ("shop", "taberna", "thermopolium", "bakery", "commercial")):
        return 5.2, "standard", "gable"
    return default_height, "standard", "gable"


def convert_features_to_layout(
    features: list[dict[str, Any]],
    site_name: str,
    attribution: str,
    default_height: float,
    min_area_m2: float = 4.0,
) -> dict[str, Any]:
    all_lons: list[float] = []
    all_lats: list[float] = []

    for feat in features:
        geom = feat.get("geometry") or {}
        gtype = geom.get("type")
        coords = geom.get("coordinates") or []
        if gtype == "Polygon":
            for pt in coords[0]:
                all_lons.append(pt[0])
                all_lats.append(pt[1])
        elif gtype == "MultiPolygon":
            for poly in coords:
                if poly and poly[0]:
                    for pt in poly[0]:
                        all_lons.append(pt[0])
                        all_lats.append(pt[1])

    if not all_lons:
        raise SystemExit("No polygon coordinates returned by ArcGIS service.")

    origin_lon = round(0.5 * (min(all_lons) + max(all_lons)), 7)
    origin_lat = round(0.5 * (min(all_lats) + max(all_lats)), 7)

    buildings: list[dict[str, Any]] = []
    xs: list[float] = []
    ys: list[float] = []

    for idx, feat in enumerate(features, start=1):
        geom = feat.get("geometry") or {}
        props = feat.get("properties") or {}
        gtype = geom.get("type")
        polys = [geom["coordinates"]] if gtype == "Polygon" else (geom.get("coordinates") if gtype == "MultiPolygon" else [])
        if not polys:
            continue

        raw_id = str(
            props.get("GIS_ID")
            or props.get("LOCATION_ID")
            or props.get("OBJECTID")
            or f"bldg_{idx:04d}"
        ).strip()
        b_name = str(props.get("NAME") or props.get("LOCATION_ID") or raw_id).strip()
        height_m, tier, roof_type = estimate_height_from_props(props, default_height)

        img_links = [
            str(props[k]).strip()
            for k in sorted(props.keys())
            if k.lower().startswith("img_link") and props.get(k) and str(props[k]).strip().startswith("http")
        ]

        for part_idx, rings in enumerate(polys):
            if not rings or len(rings[0]) < 3:
                continue
            outer_m = simplify_collinear(
                [project_lonlat(pt[0], pt[1], origin_lon, origin_lat) for pt in rings[0]]
            )
            area_m2 = abs(signed_ring_area(outer_m))
            if area_m2 < min_area_m2:
                continue

            if signed_ring_area(outer_m) < 0:
                outer_m.reverse()

            holes_m: list[list[list[float]]] = []
            for h_ring in rings[1:]:
                h_proj = simplify_collinear(
                    [project_lonlat(pt[0], pt[1], origin_lon, origin_lat) for pt in h_ring]
                )
                if len(h_proj) >= 3 and abs(signed_ring_area(h_proj)) >= 2.0:
                    if signed_ring_area(h_proj) > 0:
                        h_proj.reverse()
                    holes_m.append(h_proj)

            for px, py in outer_m:
                xs.append(px)
                ys.append(py)

            part_id = raw_id if len(polys) == 1 else f"{raw_id}_p{part_idx + 1}"
            portals = []
            p_door = str(props.get("PRIMARY_DOOR") or "").strip()
            s_door = str(props.get("SECONDARY_DOOR") or "").strip()
            if p_door:
                portals.append({"label": p_door, "kind": "primary"})
            if s_door:
                portals.append({"label": s_door, "kind": "secondary"})

            buildings.append(
                {
                    "id": part_id,
                    "name": b_name,
                    "tier": tier,
                    "archetype": str(props.get("FCLASS_NAME") or "building"),
                    "function": str(props.get("FUNCTION_ESCHEBACH") or ""),
                    "ground_z": 0.0,
                    "height_m": height_m,
                    "roof_type": roof_type,
                    "outer_ring": outer_m,
                    "holes": holes_m,
                    "portals": portals,
                    "reference_urls": img_links,
                    "source_tags": {
                        k: v
                        for k, v in props.items()
                        if v not in (None, "") and k in ("OBJECTID", "LOCATION_ID", "GIS_ID", "FCLASS_NAME", "FUNCTION_ESCHEBACH")
                    },
                }
            )

    return {
        "schema_version": "1.0.0",
        "site_name": site_name,
        "source_attribution": attribution,
        "origin": {"lon": origin_lon, "lat": origin_lat, "elevation_m": 0.0},
        "coordinate_system": {"unit": "meters", "x_axis": "east", "y_axis": "north"},
        "bounds_m": {
            "min_x": round(min(xs), 3),
            "min_y": round(min(ys), 3),
            "max_x": round(max(xs), 3),
            "max_y": round(max(ys), 3),
        },
        "buildings": buildings,
        "roads": [],
        "water": [],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--service-url", required=True, help="ArcGIS FeatureServer layer URL (ending with /0 etc.)")
    parser.add_argument("--bbox", default=None, help="Optional WGS84 envelope: minLon,minLat,maxLon,maxLat")
    parser.add_argument("--where", default="1=1", help="ArcGIS SQL filter clause")
    parser.add_argument("--limit", type=int, default=1500, help="Maximum features to fetch")
    parser.add_argument("--default-height", type=float, default=6.0, help="Fallback height in meters")
    parser.add_argument("--name", default="ArcGIS Reconstructed District", help="Site display name")
    parser.add_argument("--attribution", default="ArcGIS FeatureServer Source (verify license before commercial use)")
    parser.add_argument("--out", required=True, help="Output site_layout.json path")
    args = parser.parse_args()

    features = query_arcgis_geojson(args.service_url, args.bbox, args.where, args.limit)
    layout = convert_features_to_layout(features, args.name, args.attribution, args.default_height)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    hole_count = sum(len(b.get("holes", [])) for b in layout["buildings"])
    print(f"Wrote {len(layout['buildings'])} buildings ({hole_count} courtyard holes) to {out_path}")


if __name__ == "__main__":
    main()
