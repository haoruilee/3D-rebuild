#!/usr/bin/env python3
"""Headless Blender script: build district massing with courtyard holes from site_layout.json.

Usage:
  blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
    -P build_site_massing.py -- --layout site_layout.json --out Master_Massing.blend
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout", required=True, help="Path to site_layout.json")
    parser.add_argument("--out", required=True, help="Output .blend file path")
    parser.add_argument("--render-ortho", default=None, help="Optional output PNG for orthographic top view")
    parser.add_argument("--plinth-depth", type=float, default=0.8, help="Sub-grade foundation skirt depth in meters")
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()
    import bpy  # Imported inside main so syntax validation works outside Blender

    layout = json.loads(pathlib.Path(args.layout).read_text(encoding="utf-8"))

    # Clean factory scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0

    # Canonical 6 collections
    col_names = [
        "01_Terrain_Roads",
        "02_Water_Hydrology",
        "03_Hero_Landmarks",
        "04_District_Buildings",
        "05_Courtyards_Walls",
        "06_Foliage_Props",
    ]
    cols = {}
    for cname in col_names:
        c = bpy.data.collections.new(cname)
        scene.collection.children.link(c)
        cols[cname] = c

    def make_mat(name: str, rgba: tuple[float, float, float, float], rough: float = 0.78):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = rgba
            bsdf.inputs["Roughness"].default_value = rough
        return mat

    mats = {
        "ground": make_mat("Mat_Ground", (0.22, 0.24, 0.20, 1.0), 0.92),
        "road": make_mat("Mat_Road", (0.16, 0.16, 0.17, 1.0), 0.85),
        "water": make_mat("Mat_Water", (0.06, 0.22, 0.30, 1.0), 0.08),
        "hero": make_mat("Mat_Hero_Clay", (0.82, 0.62, 0.38, 1.0), 0.68),
        "standard": make_mat("Mat_Standard_Clay", (0.72, 0.70, 0.66, 1.0), 0.78),
        "ruin": make_mat("Mat_Ruin_Stone", (0.52, 0.48, 0.43, 1.0), 0.88),
    }

    # Ground base plane
    b = layout["bounds_m"]
    margin = 40.0
    cx = 0.5 * (b["min_x"] + b["max_x"])
    cy = 0.5 * (b["min_y"] + b["max_y"])
    sx = max(50.0, (b["max_x"] - b["min_x"]) + 2 * margin)
    sy = max(50.0, (b["max_y"] - b["min_y"]) + 2 * margin)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(cx, cy, 0.0))
    ground_obj = bpy.context.active_object
    ground_obj.name = "Terrain_Base"
    ground_obj.scale = (sx, sy, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    ground_obj.data.materials.append(mats["ground"])
    for uc in list(ground_obj.users_collection):
        uc.objects.unlink(ground_obj)
    cols["01_Terrain_Roads"].objects.link(ground_obj)

    # Roads as 3D polyline ribbons raised +0.04m to prevent Z-fighting
    for road in layout.get("roads", []):
        pts = road.get("centerline") or []
        if len(pts) < 2:
            continue
        crv = bpy.data.curves.new(name=f"Crv_{road['id']}", type="CURVE")
        crv.dimensions = "3D"
        spl = crv.splines.new("POLY")
        spl.points.add(len(pts) - 1)
        for i, (px, py) in enumerate(pts):
            spl.points[i].co = (px, py, 0.04, 1.0)
        crv.bevel_mode = "ROUND"
        crv.bevel_depth = 0.5 * float(road.get("width_m", 4.0))
        crv.bevel_resolution = 0
        robj = bpy.data.objects.new(road["id"], crv)
        robj.scale = (1.0, 1.0, 0.02)
        robj.data.materials.append(mats["road"])
        cols["01_Terrain_Roads"].objects.link(robj)

    # Buildings via 2D filled Curves -> Mesh (cleanly cuts arbitrary courtyard holes!)
    for bldg in layout.get("buildings", []):
        bid = bldg["id"]
        tier = bldg.get("tier", "standard")
        gz = float(bldg.get("ground_z", 0.0))
        h = float(bldg.get("height_m", 6.0))
        total_extrude = h + args.plinth_depth

        crv = bpy.data.curves.new(name=f"Shape_{bid}", type="CURVE")
        crv.dimensions = "2D"
        crv.fill_mode = "BOTH"
        crv.extrude = 0.5 * total_extrude

        rings = [bldg["outer_ring"]] + list(bldg.get("holes", []))
        for ring in rings:
            if len(ring) < 3:
                continue
            spl = crv.splines.new("POLY")
            spl.use_cyclic_u = True
            spl.points.add(len(ring) - 1)
            for i, (px, py) in enumerate(ring):
                spl.points[i].co = (px, py, 0.0, 1.0)

        cobj = bpy.data.objects.new(f"Bldg_{bid}", crv)
        cobj.location = (0.0, 0.0, gz - args.plinth_depth + 0.5 * total_extrude)
        scene.collection.objects.link(cobj)

        bpy.ops.object.select_all(action="DESELECT")
        cobj.select_set(True)
        bpy.context.view_layer.objects.active = cobj
        bpy.ops.object.convert(target="MESH")
        mobj = bpy.context.active_object
        mobj.data.materials.append(mats.get(tier, mats["standard"]))
        mobj["building_id"] = bid
        mobj["tier"] = tier
        mobj["ground_z"] = gz

        scene.collection.objects.unlink(mobj)
        target_col = (
            "03_Hero_Landmarks"
            if tier == "hero"
            else ("05_Courtyards_Walls" if tier == "ruin" else "04_District_Buildings")
        )
        cols[target_col].objects.link(mobj)

    # Lighting & AgX View Transform
    try:
        scene.view_settings.view_transform = "AgX"
    except Exception:
        pass

    sun_data = bpy.data.lights.new(name="Sun_Key", type="SUN")
    sun_data.energy = 3.5
    sun_data.angle = math.radians(0.53)
    sun_obj = bpy.data.objects.new(name="Sun_Key", object_data=sun_data)
    sun_obj.rotation_euler = (math.radians(54.0), 0.0, math.radians(35.0))
    scene.collection.objects.link(sun_obj)

    # Orthographic verification camera
    cam_data = bpy.data.cameras.new(name="Cam_Ortho_Verify")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = max(sx, sy) * 0.94
    cam_data.clip_end = 5000.0
    cam_obj = bpy.data.objects.new("Cam_Ortho_Verify", cam_data)
    cam_obj.location = (cx, cy, 450.0)
    cam_obj.rotation_euler = (0.0, 0.0, 0.0)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    out_path = pathlib.Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out_path))
    print(f"Saved district massing blend to {out_path}")

    if args.render_ortho:
        render_path = pathlib.Path(args.render_ortho).resolve()
        render_path.parent.mkdir(parents=True, exist_ok=True)
        scene.render.resolution_x = 1920
        scene.render.resolution_y = max(1080, int(1920 * (sy / sx)))
        scene.render.filepath = str(render_path)
        bpy.ops.render.render(write_still=True)
        print(f"Rendered orthographic check to {render_path}")


if __name__ == "__main__":
    main()
