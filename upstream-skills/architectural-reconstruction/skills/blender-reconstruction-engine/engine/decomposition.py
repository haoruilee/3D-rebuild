"""Deterministic building-module decomposition between planning and Blender."""
from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

DECOMPOSITION_VERSION = "0.1.0"
MODULE_TYPES = {"CENTRAL_STRUCTURE", "SIDE_WING", "ROOF_SYSTEM", "TERMINAL_MODULE", "PRINTABLE_MODULE"}
VISUAL_TYPES = MODULE_TYPES - {"PRINTABLE_MODULE"}


class DecompositionError(ValueError):
    pass


def _require(item: dict[str, Any], key: str, label: str) -> Any:
    value = item.get(key)
    if value is None or value == "":
        raise DecompositionError(f"{label}: missing '{key}'")
    return value


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def load_plan(path: str | Path) -> dict[str, Any]:
    try:
        return validate_plan(json.loads(Path(path).read_text(encoding="utf-8")))
    except json.JSONDecodeError as exc:
        raise DecompositionError(f"invalid JSON in {path}: {exc.msg}") from exc


def validate_plan(plan: dict[str, Any]) -> dict[str, Any]:
    """Reject unowned components, invalid module types, and unsafe print derivations."""
    if not isinstance(plan, dict):
        raise DecompositionError("input must be an object")
    plan = deepcopy(plan)
    _require(plan, "project_id", "input")
    _require(plan, "source_plan_id", "input")
    modules, components = _require(plan, "modules", "input"), _require(plan, "components", "input")
    if not isinstance(modules, list) or not isinstance(components, list):
        raise DecompositionError("modules and components must be lists")
    component_ids: set[str] = set()
    for component in components:
        cid = _require(component, "component_id", "component")
        _require(component, "generator", f"component '{cid}'")
        if cid in component_ids:
            raise DecompositionError(f"duplicate component '{cid}'")
        component_ids.add(cid)
    by_id: dict[str, dict[str, Any]] = {}
    for module in modules:
        mid = _require(module, "module_id", "module")
        if mid in by_id:
            raise DecompositionError(f"duplicate module '{mid}'")
        if _require(module, "module_type", f"module '{mid}'") not in MODULE_TYPES:
            raise DecompositionError(f"module '{mid}': unsupported module_type")
        _require(module, "name", f"module '{mid}'")
        if not isinstance(module.get("assembly_order"), int) or module["assembly_order"] < 1:
            raise DecompositionError(f"module '{mid}': assembly_order must be positive")
        by_id[mid] = module
    claimed: set[str] = set()
    for mid, module in by_id.items():
        parent = module.get("parent_id", "BUILDING")
        if parent != "BUILDING" and parent not in by_id:
            raise DecompositionError(f"module '{mid}': unknown parent '{parent}'")
        dependencies = module.get("dependencies", [])
        if not isinstance(dependencies, list) or any(dep not in by_id for dep in dependencies):
            raise DecompositionError(f"module '{mid}': unknown dependency")
        ids = module.get("component_ids", [])
        if not isinstance(ids, list):
            raise DecompositionError(f"module '{mid}': component_ids must be a list")
        if module["module_type"] in VISUAL_TYPES and not ids:
            raise DecompositionError(f"module '{mid}': visual modules require components")
        if module["module_type"] == "PRINTABLE_MODULE":
            sources = module.get("source_module_ids", [])
            if ids or not isinstance(sources, list) or not sources or any(source not in by_id or by_id[source]["module_type"] == "PRINTABLE_MODULE" for source in sources):
                raise DecompositionError(f"module '{mid}': printable modules require visual source_module_ids only")
        for cid in ids:
            if cid not in component_ids:
                raise DecompositionError(f"module '{mid}': unknown component '{cid}'")
            if cid in claimed:
                raise DecompositionError(f"component '{cid}' belongs to more than one visual module")
            claimed.add(cid)
    if component_ids != claimed:
        raise DecompositionError(f"unowned components: {', '.join(sorted(component_ids - claimed))}")
    return plan


def decompose(plan: dict[str, Any]) -> dict[str, Any]:
    """Compile plan modules to stable component groups and assembly instructions."""
    plan = validate_plan(plan)
    by_id = {m["module_id"]: m for m in plan["modules"]}
    pending, resolved, ordered = dict(by_id), set(), []
    while pending:
        ready = sorted((m for m in pending.values() if set(m.get("dependencies", [])) <= resolved), key=lambda m: (m["assembly_order"], m["module_id"]))
        if not ready:
            raise DecompositionError("module dependency graph contains a cycle")
        for module in ready:
            if any(by_id[dep]["assembly_order"] >= module["assembly_order"] for dep in module.get("dependencies", [])):
                raise DecompositionError(f"module '{module['module_id']}': dependencies must have lower assembly_order")
            ordered.append(module)
            resolved.add(module["module_id"])
            del pending[module["module_id"]]
    components = {component["component_id"]: component for component in plan["components"]}
    groups, assembly = [], []
    for module in ordered:
        ids = sorted(module.get("component_ids", []))
        entries = [components[cid] for cid in ids]
        groups.append({"module_id": module["module_id"], "module_type": module["module_type"], "component_ids": ids, "components": entries, "generator_types": sorted({entry["generator"] for entry in entries})})
        assembly.append({"module_id": module["module_id"], "module_type": module["module_type"], "parent_id": module.get("parent_id", "BUILDING"), "dependencies": sorted(module.get("dependencies", [])), "assembly_order": module["assembly_order"], "attachment_interfaces": module.get("attachment_interfaces", []), "source_module_ids": sorted(module.get("source_module_ids", [])), "printable": module["module_type"] == "PRINTABLE_MODULE"})
    return {"decomposition_version": DECOMPOSITION_VERSION, "project_id": plan["project_id"], "source_plan_id": plan["source_plan_id"], "input_manifest_hash": hashlib.sha256(_canonical(plan).encode()).hexdigest(), "module_groups": groups, "assembly_metadata": assembly, "blender_handoff": {"component_groups": groups, "assembly_order": [item["module_id"] for item in assembly]}}
