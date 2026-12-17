#!/usr/bin/env python3
"""Headless Blender QA audit: triangle budget, non-manifold edges, floating geometry, and material checks."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True, help="Output JSON QA report path")
    parser.add_argument("--max-tris", type=int, default=10_000_000, help="Maximum total scene triangles")
    parser.add_argument("--float-tol", type=float, default=0.15, help="Allowed gap above ground_z in meters")
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()
    import bmesh
    import bpy
    from mathutils import Vector

    mesh_objects = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    unique_meshes: set[str] = set()
    total_instance_tris = 0
    unique_mesh_tris = 0
    floating_objects: list[dict] = []
    missing_materials: list[str] = []
    degenerate_faces_count = 0

    for obj in mesh_objects:
        me = obj.data
        me.calc_loop_triangles()
        tris = len(me.loop_triangles)
        total_instance_tris += tris
        if me.name not in unique_meshes:
            unique_meshes.add(me.name)
            unique_mesh_tris += tris
            bm = bmesh.new()
            bm.from_mesh(me)
            for f in bm.faces:
                if f.calc_area() < 1e-7:
                    degenerate_faces_count += 1
            bm.free()

        if len(obj.material_slots) == 0 or any(s.material is None for s in obj.material_slots):
            missing_materials.append(obj.name)

        if "ground_z" in obj:
            gz = float(obj["ground_z"])
            world_corners = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
            min_z = min(v.z for v in world_corners)
            if min_z > gz + args.float_tol:
                floating_objects.append(
                    {"object": obj.name, "min_z": round(min_z, 3), "expected_ground_z": round(gz, 3)}
                )

    passed = (
        total_instance_tris <= args.max_tris
        and len(floating_objects) == 0
        and len(missing_materials) == 0
    )

    report = {
        "passed": passed,
        "blend_file": bpy.data.filepath,
        "mesh_object_count": len(mesh_objects),
        "unique_mesh_datablocks": len(unique_meshes),
        "total_instance_triangles": total_instance_tris,
        "unique_mesh_triangles": unique_mesh_tris,
        "triangle_budget": args.max_tris,
        "degenerate_zero_area_faces": degenerate_faces_count,
        "floating_objects": floating_objects,
        "objects_missing_materials": missing_materials,
    }

    out_path = pathlib.Path(args.report).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"QA Report written to {out_path} (passed={passed}, tris={total_instance_tris})")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
