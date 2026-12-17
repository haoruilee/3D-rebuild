"""Open a generated Blender file and verify manifest-owned objects."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy  # type: ignore


def main() -> int:
    arguments = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(arguments) != 2:
        print("Usage: blender --background prototype.blend --python verify_generated_blend.py -- manifest.json inspection.json", file=sys.stderr)
        return 2
    manifest = json.loads(Path(arguments[0]).read_text(encoding="utf-8"))
    expected = {name: item for item in manifest["component_manifest"] for name in item["object_names"]}
    bpy.context.view_layer.update()
    checks = []
    for object_name, component in sorted(expected.items()):
        obj = bpy.data.objects.get(object_name)
        present = obj is not None
        component_match = present and obj.get("component_id") == component["component_id"]
        name_match = present and obj.get("module_id") == component["module_id"]
        values = list(obj.matrix_world) if present else []
        transform_valid = present and all(math.isfinite(value) for row in values for value in row) and abs(obj.matrix_world.determinant()) > 1e-9
        checks.append({"object_name": object_name, "present": present, "component_id_match": component_match,
                       "module_id_match": name_match, "transform_valid": transform_valid,
                       "location": list(obj.location) if present else None})
    report = {"blend_file": bpy.data.filepath, "blender_version": bpy.app.version_string, "blender_build_hash": bpy.app.build_hash.decode("ascii"),
              "expected_object_count": len(expected), "checked_object_count": len(checks),
              "checks": checks, "status": "pass" if all(all(check[key] for key in ("present", "component_id_match", "module_id_match", "transform_valid")) for check in checks) else "fail"}
    Path(arguments[1]).write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({"status": report["status"], "checked_object_count": report["checked_object_count"]}))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
