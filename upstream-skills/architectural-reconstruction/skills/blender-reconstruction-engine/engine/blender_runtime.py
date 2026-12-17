"""Blender-only geometry generation for the minimal engine."""

from __future__ import annotations

from typing import Any

try:  # Supports both package imports and Blender's direct-script execution.
    from .contracts import ENGINE_VERSION, EngineInputError
except ImportError:  # pragma: no cover - exercised by Blender, not CPython tests
    from contracts import ENGINE_VERSION, EngineInputError


def _bpy():
    try:
        import bpy  # type: ignore
    except ImportError as exc:
        raise RuntimeError("This module must run inside Blender's Python runtime.") from exc
    return bpy


def _box(bpy: Any, name: str, location: list[float], size: tuple[float, float, float], collection: Any) -> Any:
    # Input dimensions are mm; Blender scene coordinates are also kept in mm.
    x, y, z = size
    vertices = [(sx * x / 2, sy * y / 2, sz * z / 2) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    mesh = bpy.data.meshes.new(f"{name}__MESH")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    obj.location = location
    return obj


def _roof(bpy: Any, name: str, location: list[float], span: float, depth: float, rise: float, thickness: float, collection: Any) -> Any:
    # A deterministic gabled roof with a visible lower thickness.
    half_span, half_depth = span / 2, depth / 2
    bottom = -thickness / 2
    top = bottom + thickness
    vertices = [(-half_span, -half_depth, bottom), (half_span, -half_depth, bottom), (half_span, half_depth, bottom), (-half_span, half_depth, bottom),
                (-half_span, -half_depth, top), (half_span, -half_depth, top), (half_span, half_depth, top), (-half_span, half_depth, top),
                (0, -half_depth, rise), (0, half_depth, rise)]
    faces = [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 8, 9, 7), (5, 6, 9, 8), (4, 5, 8), (7, 9, 6)]
    mesh = bpy.data.meshes.new(f"{name}__MESH")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    obj.location = location
    return obj


def _value(component: dict[str, Any], parameters: dict[str, Any], suffix: str) -> float:
    matching = [parameter_id for parameter_id in component["parameter_ids"] if parameter_id.endswith(suffix)]
    if len(matching) != 1:
        raise EngineInputError(f"{component['component_id']}: needs exactly one '*{suffix}' parameter")
    return float(parameters[matching[0]]["value"])


def _generate_component(bpy: Any, component: dict[str, Any], parameters: dict[str, Any], collection: Any) -> list[Any]:
    cid, generator, location = component["component_id"], component["generator"], component["location"]
    if generator == "column":
        return [_box(bpy, f"STR__{component['module_id']}__COLUMN__001", location,
                     (_value(component, parameters, "WIDTH"), _value(component, parameters, "DEPTH"), _value(component, parameters, "HEIGHT")), collection)]
    if generator == "beam":
        return [_box(bpy, f"STR__{component['module_id']}__BEAM__001", location,
                     (_value(component, parameters, "SPAN"), _value(component, parameters, "WIDTH"), _value(component, parameters, "DEPTH")), collection)]
    if generator == "facade":
        width, depth, height = (_value(component, parameters, "WIDTH"), _value(component, parameters, "DEPTH"), _value(component, parameters, "HEIGHT"))
        return [_box(bpy, f"FACADE__{component['module_id']}__PANEL__001", location, (width, depth, height), collection)]
    if generator == "roof":
        return [_roof(bpy, f"ROOF__{component['module_id']}__PRIMARY__001", location,
                      _value(component, parameters, "SPAN"), _value(component, parameters, "DEPTH"), _value(component, parameters, "RISE"), _value(component, parameters, "THICKNESS"), collection)]
    raise EngineInputError(f"{cid}: unsupported generator '{generator}'")


def _bounds(objects: list[Any]) -> dict[str, list[float]]:
    from mathutils import Vector  # Available only in Blender's Python runtime.
    _bpy().context.view_layer.update()
    coordinates = [obj.matrix_world @ Vector(corner[:]) for obj in objects for corner in obj.bound_box]
    return {"minimum": [min(point[i] for point in coordinates) for i in range(3)],
            "maximum": [max(point[i] for point in coordinates) for i in range(3)]}


def _material(bpy: Any, material_id: str) -> Any:
    """Create a traceable neutral material; geometry never depends on its look."""
    material = bpy.data.materials.get(material_id) or bpy.data.materials.new(material_id)
    material.diffuse_color = (0.5, 0.5, 0.5, 1.0)
    return material


def execute(prepared: dict[str, Any]) -> dict[str, Any]:
    """Generate the validated components and return contract-compliant metadata."""
    bpy = _bpy()
    spec, root_name = prepared["spec"], "ARCH_ENGINE__ROOT"
    existing_root = bpy.data.collections.get(root_name)
    if existing_root:
        # Replace only this engine's prior output, so names and manifests stay deterministic.
        for obj in list(existing_root.all_objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.collections.remove(existing_root)
    root = bpy.data.collections.new(root_name)
    if bpy.context.scene.collection.children.get(root_name) is None:
        bpy.context.scene.collection.children.link(root)
    all_objects: list[Any] = []
    entries = []
    for component in prepared["ordered_components"]:
        collection_name = f"ARCH_ENGINE__{component['component_id']}"
        collection = bpy.data.collections.new(collection_name)
        root.children.link(collection)
        objects = _generate_component(bpy, component, spec["parameters"], collection)
        material = _material(bpy, component["material_id"])
        for obj in objects:
            obj.data.materials.append(material)
            obj["component_id"] = component["component_id"]
            obj["module_id"] = component["module_id"]
            obj["generator"] = component["generator"]
            obj["material_id"] = component["material_id"]
        all_objects.extend(objects)
        entries.append({"component_id": component["component_id"], "module_id": component["module_id"], "generator": component["generator"],
                        "object_names": [obj.name for obj in objects], "parent": component.get("parent_id"), "dependencies": component.get("dependencies", []),
                        "representation": component["representation_type"], "material_ids": [component["material_id"]], "bounds": _bounds(objects), "count": len(objects),
                        "parameters": component["parameter_ids"], "evidence": component.get("confidence_source", {}), "status": "generated"})
    validation = {"expected_building_bounds": spec.get("expected_building_bounds"), "measured_building_bounds": _bounds(all_objects),
                  "module_count": len(entries), "object_count": len(all_objects), "missing_component_count": 0, "held_component_count": 0,
                  "failed_component_count": 0, "dependency_check": "pass", "locked_parameter_violations": [], "status": "generated_not_validated"}
    return {"engine_version": ENGINE_VERSION, "project_id": spec["project_id"], "coordinate_system": spec["coordinate_system"], "units": spec["units"],
            "input_manifest_hash": prepared["input_manifest_hash"], "component_manifest": entries, "parameter_manifest": prepared["parameter_manifest"],
            "validation_metadata": validation}


def save_blend(blend_path: str) -> None:
    """Save the active scene from Blender, after successful generation only."""
    bpy = _bpy()
    save_versions = bpy.context.preferences.filepaths.save_version
    try:
        # The runner's explicit output path is the sole requested artifact;
        # do not create numbered backup files on deterministic reruns.
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=blend_path, check_existing=False)
    finally:
        bpy.context.preferences.filepaths.save_version = save_versions
